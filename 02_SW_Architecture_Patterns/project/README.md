# Real-Time Financial Fraud Detection — Solution Design

This report designs the replacement for the bank's batch fraud detector: durable transaction capture, asynchronous ML (Machine Learning) scoring, and a live fraud-analyst workflow. It targets the brief's peak of **1,000 transactions per second**, with independent scaling and an auditable replay path.

The implementation here is the **architecture report and diagram artifacts** requested by the [project brief](../README.md#project-real-time-financial-fraud-detection----solution-design). Service code, infrastructure deployment, load testing, and model validation remain implementation work. Proposed targets below are design assumptions, not measured production results or assertions of legal compliance.

- [PDF report](report.pdf).
- [Editable Excalidraw diagrams and Mermaid sources](diagrams/README.md).
- [Source and diagram verification](#verification-and-delivery).

## 1. Requirements, scope, and assumptions

| Requirement from the brief | Architectural response | Acceptance evidence to collect |
|---|---|---|
| Real-time classification | Partitioned consumers run a pinned model after durable capture. | End-to-end latency histogram at 1,000 transactions/s. |
| Capture and replay transactions | Transaction receipt and outbox commit atomically; events, decisions, and model evidence are archived. | Reconcile receipt IDs against verified archive manifests; reproduce selected historical decisions. |
| Peak 1,000 transactions/s | Partitioned event log, multiple scoring workers, independently scalable services. | Sustained peak and burst tests with one worker or zone unavailable. |
| Elastic capacity | Scale request services by demand and workers by lag; maintain warm minimum capacity. | Scale-up time, lag recovery, and cost measurements. |
| Real-time analyst alerts | Persist cases before emitting alerts; a BFF (Backend for Frontend) serves queries and live notifications. | Browser receipt acknowledgments and reconnection tests. |
| Operational readiness | Correlated telemetry, measurable SLOs (Service Level Objectives), and recovery runbooks. | Dashboards, fault exercises, and alert delivery tests. |

Design assumptions requiring agreement before production:

- This system detects fraud on transactions the bank processes. It does **not** synchronously authorize or block payments. Adding a blocking decision changes the latency, availability, and failure policy and requires a separate integration design.
- A transaction is accepted only when its receipt and outbound event are committed to durable storage. An HTTP (Hypertext Transfer Protocol) `202 Accepted` response confirms capture, not a completed fraud verdict.
- The bank supplies a stable transaction ID, source identity, and transaction version. Account references are tokenized before entering the detector.
- A high-risk result means the approved score threshold has been met. A score is not assumed to be a calibrated probability or proof of fraud. Analysts review cases.
- One primary region spans three availability zones. A second region provides recovery capability; it is not an active writer. Data residency and recovery permissions need bank approval.
- The proposed one-second scoring target, seven-day hot event retention, model policy, archive retention, and recovery targets are engineering starting points. The brief names no law or retention period, so the bank's legal and model-risk teams must supply those requirements.

### Approach and major decisions

| Approach | Benefit | Cost or limitation | Decision |
|---|---|---|---|
| Extend the batch processor | Lowest migration effort. | Does not deliver continuous low-latency findings. | Keep temporarily for shadow comparison only. |
| Synchronous chain from ingestion to model to alert | Simple immediate response semantics. | Model or downstream failures affect acceptance; replay and burst absorption are harder. | Reserve for any future payment-authorization use case. |
| Durable ingestion plus event-driven services | Decouples capture, scoring, cases, archiving, and replay. | Eventual consistency, duplicate handling, and more operational components. | Selected for this report. |

These are architectural choices made for the exercise. Existing bank platforms should be reused where they provide equivalent guarantees.

## 2. Solution architecture

The live path has four main business functions: ingestion, scoring, case management, and analyst presentation. Evidence archiving and replay are separate operational functions. Each service owns its data and exposes contracts rather than sharing tables.

<!-- diagram:01-architecture -->
```mermaid
%% Translated from 01-architecture.excalidraw; preserve semantic IDs and relationships.
flowchart TB
    BANK["Bank transaction<br/>producers"]:::external
    ING["Ingress gateway +<br/>Ingestion service"]:::service
    IDB["Ingestion PostgreSQL<br/>receipts + outbox"]:::store
    RELAY["Per-service<br/>outbox relays"]:::service
    BUS["Kafka live topics<br/>replicated event log"]:::event
    SCORE["Scoring workers<br/>features + inference"]:::service
    SDB["Scoring PostgreSQL<br/>decisions + outbox"]:::store
    MODEL["Signed model artifacts<br/>versioned registry"]:::store
    CASE["Case service<br/>threshold + workflow"]:::service
    CDB["Case PostgreSQL<br/>cases + inbox + outbox"]:::store
    BFF["Analyst BFF<br/>query + live fan-out"]:::service
    UI["Fraud analyst<br/>web application"]:::external
    ARCH["Evidence archiver<br/>checksums + manifests"]:::service
    OBJ["Protected object store<br/>events + decisions"]:::store
    REPLAY["Isolated replay<br/>see view 04"]:::service
    BANK -->|"authenticated submit"| ING
    ING -->|"atomic receipt + outbox"| IDB
    IDB -->|"received event"| RELAY
    RELAY -->|"publish then mark sent"| BUS
    BUS -->|"transaction.received"| SCORE
    SCORE -->|"atomic decision + outbox"| SDB
    SDB -->|"scored event"| RELAY
    MODEL -->|"pinned model"| SCORE
    BUS -->|"transaction.scored"| CASE
    CASE -->|"case + alert outbox"| CDB
    CDB -->|"alert / case events"| RELAY
    BUS -->|"all domain events"| ARCH
    ARCH -->|"verified evidence"| OBJ
    OBJ -->|"approved read-only input"| REPLAY
    BUS -->|"alert / case updates"| BFF
    BFF -->|"SSE + query responses"| UI
    BFF -->|"authorized queries / commands"| CASE
    UI -->|"queries / case commands"| BFF
    classDef service fill:#dbeafe,stroke:#334155,color:#0f172a
    classDef store fill:#dcfce7,stroke:#334155,color:#0f172a
    classDef event fill:#fef3c7,stroke:#334155,color:#0f172a
    classDef external fill:#f1f5f9,stroke:#334155,color:#0f172a
```
<!-- /diagram:01-architecture -->

[Excalidraw source](diagrams/01-architecture.excalidraw) · [Excalidraw preview](diagrams/01-architecture.excalidraw.svg) · [Mermaid source](diagrams/01-architecture.mmd) · [Rendered Mermaid](diagrams/01-architecture.mermaid.svg)

### Service responsibilities and triggers

| Service or worker | Trigger and input | Responsibility | Output and owned state |
|---|---|---|---|
| Ingestion | Authenticated bank transaction submission. | Validate schema and identity; enforce idempotency and admission limits. | Durable receipt, original transaction, and `transaction.received.v1` outbox row in ingestion PostgreSQL. |
| Per-service outbox relay | Poll of committed unsent outbox rows. | Publish to Kafka with retries, then mark the row sent. Preserve ordering within an account's stream. | Kafka records and relay checkpoints; no independent business decisions. |
| Scoring | `transaction.received.v1`; `model.activated.v1` stages an approved model. | Deduplicate; obtain account features; run local inference; preserve the exact feature and model versions. | Decision, processed-event inbox, feature state, and `transaction.scored.v1` outbox row in scoring PostgreSQL. |
| Case management | `transaction.scored.v1`, or an authenticated analyst command. | Apply the pinned risk policy, create a case once, and manage its status. | Case history, processed-event inbox, alert and case-update outbox rows in case PostgreSQL. |
| Analyst BFF | Browser queries, commands, and subscriptions; alert and case-update events. | Authorize and shape responses; fan out live change notifications to authorized sessions. | Query responses and notifications; durable case state remains in the case service. |
| Evidence archiver | All six domain event types in section 3. | Write events and required decision evidence, verify checksums, and reconcile coverage. | Protected evidence objects, manifests, and archive checkpoints. |
| Replay control and workers | Authorized auditor request with purpose, scope, and run ID. | Select verified inputs, run isolated scoring, and record a comparison report. | Replay state and results, with no live alert output. |
| Model control | Approved promotion or rollback command. | Verify artifact signature and evaluation approval; record activation through its own outbox. | Versioned artifacts, activation audit records, and `model.activated.v1`. |
| Operations/quarantine handler | `processing.failed.v1` or an operator investigation. | Track unresolved processing failures and authorize controlled redrive. | Incident status and audited redrive requests; never silently classify errors as legitimate transactions. |

Outbox relays are a repeated worker pattern deployed with each owning service, not one central relay instance. Ingestion, scoring, and cases use separate PostgreSQL databases and credentials; the proposed deployment gives them separate managed clusters to isolate write workloads and failures. Model-control audit data also has a separately owned schema and access policy.

### Coupling and communication

- Business transitions use versioned Kafka events. Producers do not call downstream consumers to complete their own transactions.
- Ingestion uses synchronous request/response because the bank needs a durable receipt. The BFF uses synchronous case queries and commands because analysts need current, authorized results. Replay submission and model promotion are administrative commands.
- The BFF returns an initial paginated case snapshot, then uses SSE (Server-Sent Events) for one-way notifications. Commands remain ordinary authenticated requests. The browser re-fetches the authoritative case after a notification.
- Scoring loads an approved model into worker memory; it does not depend on a remote inference service for every transaction. Feature reads and writes remain a scoring-service concern.
- Consumers tolerate duplicate events. The solution promises **at-least-once transport with idempotent effects**, not a distributed exactly-once transaction spanning Kafka, PostgreSQL, object storage, and a browser.

## 3. Events, schemas, and consistency

The diagram names every domain event type. Archive arrows indicate independent evidence subscriptions, not a prerequisite for live consumers.

<!-- diagram:02-events -->
```mermaid
%% Translated from 02-events.excalidraw; preserve semantic IDs and relationships.
flowchart TB
    ING["Ingestion outbox"]:::service
    E1["transaction.received.v1"]:::event
    SCORE["Scoring workers<br/>+ decision outbox"]:::service
    E2["transaction.scored.v1"]:::event
    CASE["Case service<br/>+ case outbox"]:::service
    E3["fraud.alert.created.v1"]:::event
    BFF["Analyst BFF<br/>live updates"]:::service
    E4["case.updated.v1"]:::event
    E5["processing.failed.v1"]:::event
    OPS["Operations + quarantine<br/>manual redrive"]:::service
    CTRL["Model control<br/>+ activation outbox"]:::service
    E6["model.activated.v1"]:::event
    ARCH["Evidence archiver<br/>all six event types"]:::store
    ING -->|"receipt committed"| E1
    E1 -->|"score once per analysis ID"| SCORE
    SCORE -->|"decision committed"| E2
    E2 -->|"evaluate threshold"| CASE
    CASE -->|"high-risk case created"| E3
    E3 -->|"notify live sessions"| BFF
    CASE -->|"analyst change committed"| E4
    E4 -->|"refresh case view"| BFF
    SCORE -->|"bounded retries exhausted"| E5
    E5 -->|"investigate and redrive"| OPS
    CTRL -->|"approved version active"| E6
    E6 -->|"stage / pin model"| SCORE
    E1 -->|"archive"| ARCH
    E2 -->|"archive"| ARCH
    E3 -->|"archive"| ARCH
    E4 -->|"archive"| ARCH
    E5 -->|"archive"| ARCH
    E6 -->|"archive"| ARCH
    classDef service fill:#dbeafe,stroke:#334155,color:#0f172a
    classDef store fill:#dcfce7,stroke:#334155,color:#0f172a
    classDef event fill:#fef3c7,stroke:#334155,color:#0f172a
    classDef external fill:#f1f5f9,stroke:#334155,color:#0f172a
```
<!-- /diagram:02-events -->

[Excalidraw source](diagrams/02-events.excalidraw) · [Excalidraw preview](diagrams/02-events.excalidraw.svg) · [Mermaid source](diagrams/02-events.mmd) · [Rendered Mermaid](diagrams/02-events.mermaid.svg)

| Event type | When and why it is emitted | Publisher | Consumers | Payload essentials |
|---|---|---|---|---|
| `transaction.received.v1` | A new transaction receipt commits; starts analysis. | Ingestion outbox. | Scoring, evidence archiver. | Receipt ID, transaction ID/version, tokenized account, amount in minor units, currency, source time, acceptance time. |
| `transaction.scored.v1` | A durable decision commits; communicates the result. | Scoring outbox. | Case service, evidence archiver. | Analysis ID, score, outcome, reason codes, model digest, feature schema/version and bounded snapshot, policy version, timing. |
| `fraud.alert.created.v1` | A qualifying high-risk case is committed; requests analyst attention. | Case outbox. | BFF, evidence archiver. | Alert ID, case ID, decision reference, risk band, creation time, authorization scope. |
| `case.updated.v1` | An analyst changes a case; refreshes views and preserves the audit trail. | Case outbox. | BFF, evidence archiver. | Case ID/version, allowed status change, actor reference, change time. |
| `processing.failed.v1` | Bounded retries are exhausted or an unrecoverable record is quarantined. | Scoring failure outbox. | Operations/quarantine handler, evidence archiver. | Original event reference, analysis ID, failure category, attempts, recovery state. |
| `model.activated.v1` | An approved promotion or rollback commits; announces an immutable artifact version. | Model-control outbox. | Scoring workers, evidence archiver. | Model digest and URI, feature schema, policy version, effective time, approval reference. |

The event types are also the logical topic names. Retry attempts preserve the original event type and add attempt metadata; they are not new domain events. Keep bounded scoring retries in the original partition lane to preserve order. After quarantine, record the missing-feature/history gap explicitly before allowing later records to proceed. A later redrive must not silently mutate past live account aggregates. Replay topics use `replay.<run_id>.transactions` and `replay.<run_id>.scores` and retain the same received/scored schemas with an explicit run identifier.

### Illustrative event envelope

This is an architectural example, not a complete implementation schema. Amounts use integer minor units with an explicit currency; the example avoids card numbers and personal details.

```json
{
  "event_id": "evt-bank-a-tx-0042-v1-received",
  "event_type": "transaction.received.v1",
  "schema_version": 1,
  "occurred_at": "2026-12-05T10:00:00.000Z",
  "accepted_at": "2026-12-05T10:00:00.045Z",
  "producer": "transaction-ingestion",
  "correlation_id": "receipt-0042",
  "causation_id": null,
  "replay_run_id": null,
  "data": {
    "bank_id": "bank-a",
    "transaction_id": "tx-0042",
    "transaction_version": 1,
    "account_token": "acct-token-19",
    "amount_minor": 12900,
    "currency": "EUR"
  }
}
```

The Kafka record key is `(bank_id, account_token)` to preserve per-account order within a partition. Carry W3C (World Wide Web Consortium) trace context in message headers. The business correlation ID remains available even if a trace was not sampled. A schema registry enforces compatible evolution; changing business meaning requires a new event version, not just another optional field.

### Durable capture and duplicate handling

1. In one database transaction, ingestion records the receipt and payload hash and inserts its outbox event. The uniqueness key is `(bank_id, transaction_id, transaction_version)`.
2. A retry with the same key and payload returns the existing receipt. A conflicting payload is rejected for investigation. A crash after commit but before the response is safe to retry.
3. The outbox relay publishes, waits for acknowledgment, then records completion. A crash between publishing and completion can produce a duplicate.
4. Scoring first reserves an analysis job with a unique `(receipt_id, analysis_purpose)` key, pinning its model and policy. Model activation between retries cannot create another live analysis for the same receipt. It then atomically commits its inbox key, idempotent feature-state update, decision, and outbox row, with account-level serialization or a checked state version. A retry resumes the reserved job or finds its existing decision instead of incrementing account aggregates again.
5. Case management atomically commits its inbox key, case change, and outbox rows. A uniqueness constraint prevents duplicate alerts for the same live analysis and policy.
6. Consumers commit their Kafka offsets only after the durable effects commit. If an offset commit is lost, the inbox prevents duplicate effects on redelivery.

The analysis ID derives from receipt ID, analysis purpose, and the reserved model/policy versions. Live processing and a named replay run have different purposes, so replay can compare results without overwriting live decisions. Deduplication records must cover the accepted resubmission and recovery windows; older requests require an archive-backed check or explicit rejection, never blind acceptance.

Kafka producer idempotence reduces producer-retry duplicates but does not deduplicate new application submissions or make external database writes atomic. Use `acks=all`, replication factor 3, minimum in-sync replicas 2, and disable unclean leader election for the live evidence-bearing topics. These settings trade availability during replica loss for durability. See [Kafka's producer documentation](https://kafka.apache.org/documentation/#producerconfigs) and [delivery-semantics discussion](https://kafka.apache.org/35/design/design/).

Outbox publishers must preserve per-account order, including across relay replicas. Use ordered batches and stable ownership of a key's publishing lane; do not allow arbitrary parallel publication of rows for the same account. Kafka ordering alone cannot correct upstream reordering.

## 4. End-to-end transaction flow

Acceptance, decision, and alert are distinct milestones. A low-risk result is still stored and archived even though it produces no alert.

<!-- diagram:03-transaction -->
```mermaid
%% Translated from 03-transaction.excalidraw; preserve semantic IDs and relationships.
flowchart TB
    A["1  Authenticate + validate<br/>bank transaction ID"]:::service
    B["2  Commit receipt<br/>and ingestion outbox"]:::store
    C["3  Return accepted<br/>202 + receipt ID"]:::external
    D["4  Relay received event<br/>to replicated Kafka"]:::event
    E["5  Deduplicate; build<br/>versioned feature snapshot"]:::service
    F["6  Run pinned model<br/>commit score + outbox"]:::store
    G["7  Relay scored event<br/>case service consumes"]:::event
    H["8  High risk: commit case<br/>and alert outbox"]:::store
    I["9  Relay alert; BFF pushes<br/>UI fetches authorized case"]:::service
    J["10  Archive events<br/>reconcile receipt coverage"]:::store
    ERR["Failure branch<br/>retry then quarantine"]:::external
    A -->|"valid request"| B
    B -->|"only after commit"| C
    B -->|"independent relay"| D
    D -->|"transaction.received.v1"| E
    E -->|"analysis ID absent"| F
    F -->|"transaction.scored.v1"| G
    G -->|"policy threshold met"| H
    H -->|"fraud.alert.created.v1"| I
    I -->|"evidence copy"| J
    D -->|"raw received evidence"| J
    F -->|"unrecoverable / retry limit"| ERR
    G -->|"all scored outcomes"| J
    classDef service fill:#dbeafe,stroke:#334155,color:#0f172a
    classDef store fill:#dcfce7,stroke:#334155,color:#0f172a
    classDef event fill:#fef3c7,stroke:#334155,color:#0f172a
    classDef external fill:#f1f5f9,stroke:#334155,color:#0f172a
```
<!-- /diagram:03-transaction -->

[Excalidraw source](diagrams/03-transaction.excalidraw) · [Excalidraw preview](diagrams/03-transaction.excalidraw.svg) · [Mermaid source](diagrams/03-transaction.mmd) · [Rendered Mermaid](diagrams/03-transaction.mermaid.svg)

- Validate authentication, schema, amount bounds, source identifiers, and payload size before capture. Invalid submissions get a clear rejection and a redacted security/validation record; they are not reported as successfully accepted transactions.
- Record server acceptance time and return a receipt only after the ingestion transaction commits. The bank retains unacknowledged submissions and retries with the same ID.
- Scoring captures the exact feature values used, their timestamps, missing-data indicators, model digest, policy version, and decision reason codes. Bound the snapshot size and archive it with the score event.
- Process account streams in order. Record late or out-of-order source timestamps and the actual feature snapshot used; do not silently rewrite an already issued historical decision.
- Use a processing-time snapshot policy for the initial design. Any event-time waiting window consumes the latency budget and must be explicitly tested before adoption.
- Persist all scored outcomes. If the threshold is met, create a durable case and alert before publishing the notification. A notification never substitutes for the persisted case.
- On transient scoring failures, retry with bounded exponential backoff and jitter. After a proposed three attempts or five seconds, quarantine the event and mark it pending investigation. These transactions count as scoring-latency failures, even if eventually recovered.
- If a model or required feature is unavailable, emit an explicit unavailable/pending state and operational alert. Use a last-approved model only when its feature contract remains compatible. Never reinterpret a technical failure as a low fraud score.

### Frontend responsiveness and recovery

The BFF requests a cursor-paginated snapshot from the case service and streams small change notifications. Each notification contains only identifiers and safe summary fields. The browser retrieves details with authorization checks, displays connection status, and acknowledges notification receipt for latency measurement.

BFF replicas need a fan-out subscription model: one shared Kafka consumer group would distribute each event to only one replica. Give each active BFF replica its own bounded notification subscription, or use an equivalent managed broadcast layer. In this design, each replica receives the alert stream and filters delivery to its connected, authorized sessions. Clean up obsolete subscription groups and cap their retention.

After disconnection, the client queries cases changed since its last case cursor, then resumes streaming. During the query/subscribe race, buffer notifications and deduplicate by case ID/version. If the cursor expires, reload the snapshot. Case state is durable; the live stream is a notification optimization. Fall back to periodic authorized queries if streaming is unavailable.

## 5. Capture, retention, replay, and recovery

<!-- diagram:04-replay -->
```mermaid
%% Translated from 04-replay.excalidraw; preserve semantic IDs and relationships.
flowchart TB
    AUD["Authorized auditor<br/>approved purpose + scope"]:::external
    CTRL["Replay control<br/>audit run + enforce quota"]:::service
    INPUT["Evidence archive<br/>verify manifest + hashes"]:::store
    ART["Versioned model +<br/>feature snapshot + policy"]:::store
    TOPIC["replay.&lt;run&gt;.transactions<br/>isolated Kafka topics"]:::event
    WORK["Replay scoring workers<br/>separate workload pool"]:::service
    OUT["Replay results + report<br/>separate namespace"]:::store
    REST["Recovery staging<br/>restore + reconcile"]:::service
    LIVE["Live processing<br/>controlled redrive only"]:::external
    AUD -->|"request run"| CTRL
    CTRL -->|"select receipt range"| INPUT
    INPUT -->|"original IDs + run ID"| TOPIC
    ART -->|"pin original or new version"| WORK
    TOPIC -->|"replay consumer group"| WORK
    WORK -->|"never emit live alerts"| OUT
    OUT -->|"auditable comparison"| AUD
    INPUT -->|"disaster recovery input"| REST
    REST -->|"approved reconciliation / fencing"| LIVE
    classDef service fill:#dbeafe,stroke:#334155,color:#0f172a
    classDef store fill:#dcfce7,stroke:#334155,color:#0f172a
    classDef event fill:#fef3c7,stroke:#334155,color:#0f172a
    classDef external fill:#f1f5f9,stroke:#334155,color:#0f172a
```
<!-- /diagram:04-replay -->

[Excalidraw source](diagrams/04-replay.excalidraw) · [Excalidraw preview](diagrams/04-replay.excalidraw.svg) · [Mermaid source](diagrams/04-replay.mmd) · [Rendered Mermaid](diagrams/04-replay.mermaid.svg)

### Evidence and retention

The archive contains original accepted transactions, scored outcomes and feature snapshots, case transitions, model activations, failure records, and the immutable model/policy artifacts needed to interpret them. Store schema versions, original event IDs, source topic/partition/offset, checksums, and a manifest of included records. Preserve ordering metadata rather than relying on object listing order.

- Kafka provides a proposed **seven-day hot replay window**. This is not the compliance retention period.
- Object-storage retention is a bank-approved policy parameter. Apply versioning, encryption, restricted deletion, approved retention protection, and legal holds where required. Object locking cannot compensate for missing events or lost encryption keys.
- The archiver retries incomplete writes and uses stable object keys and checksums to make duplicate delivery safe. Advance the archive checkpoint only after objects and their manifest are verified.
- Reconcile the ingestion receipt ledger, scoring decisions, and archive manifests. Track every accepted receipt as scored, pending, quarantined, or unresolved; compare identities and hashes, not just record counts.
- Do not prune an ingestion payload, outbox row, decision snapshot, or required artifact until archive coverage has been verified and its operational retention window has passed. Stop pruning when archiving falls behind.
- Archive lag approaching hot-log retention threatens evidence completeness. Page operators well before that point; if storage safety limits are reached, reject new submissions explicitly rather than acknowledge data that cannot be preserved.

For the example AWS (Amazon Web Services) deployment, [S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) can protect object versions for an approved retention period. Choosing its mode and duration is a bank governance decision, not a value inferred from this exercise.

### Controlled replay

1. An authorized auditor requests a transaction range, purpose, original-or-new model mode, and resource budget. Record approval and allocate a unique replay run ID.
2. Verify archive manifests and hashes; fail the run on missing or corrupt evidence. Preserve the original transaction IDs and timestamps.
3. Publish to isolated replay topics and use independent consumer groups, feature state, result stores, quotas, and credentials.
4. For historical reproduction, use the original feature snapshot, model digest, policy, and compatible inference environment. Record any numerical tolerance. Do not query today's account features and call the result a historical reproduction.
5. For a new-model comparison, explicitly record changed artifacts and feature derivation. Compare results with the original decisions and produce an audit report.
6. Replay identities have no permission to publish to live alert topics or modify live cases. A required live correction is a separately approved, idempotent redrive operation.

Replay and offline analytics have separate worker pools and rate limits. They initially use a separate broker cluster in the deployment proposal to protect live latency; sharing a cluster later requires proven quotas and isolation. During compliance audits or financial-year-end peaks, pre-stage evidence, reserve capacity, and throttle replay before live processing degrades.

### Recovery objectives and data-loss boundaries

RPO (Recovery Point Objective) and RTO (Recovery Time Objective) are proposed targets to validate in restore drills:

| Failure scope | Target | Data-loss boundary and recovery |
|---|---|---|
| Service or worker process crash | RPO 0 for committed local effects; recover within 5 minutes. | Resume the inbox/outbox and consumer position; deduplicate redeliveries. |
| One availability zone lost | RPO 0 for acknowledged receipts, subject to verified synchronous database durability; restore service within 15 minutes. | Surviving database replica and Kafka in-sync replicas take over; spare compute capacity must already exist. |
| Whole region lost | RPO at most 5 minutes and RTO at most 4 hours, only if demonstrated. | Asynchronous backups and archive copies can leave a gap. Reconcile against the bank's source ledger; the target is unachievable without a recoverable upstream copy or sufficiently fresh replicated evidence. |
| Logical data corruption | Restore to a clean point, then replay validated events. | Keep independent backups and manifests; replication alone also replicates corruption. Recovery time depends on restore volume. |

For database recovery, keep encrypted base backups and archived WAL (Write-Ahead Log) for PITR (Point-in-Time Recovery), and regularly test them. [PostgreSQL documents the backup and WAL requirements](https://www.postgresql.org/docs/current/continuous-archiving.html). Rebuild case read state from trusted decisions and case-change evidence where possible.

Fence the old region before enabling a new writer. Restore in staging, validate keys and artifacts, reconcile receipts and cases, then authorize live traffic. A regional outage can interrupt capture; the bank must retain unacknowledged submissions. This report does not promise zero data loss under every correlated disaster.

## 6. Proposed technology stack and patterns

| Layer | Proposed technology | Why it fits; principal cost |
|---|---|---|
| Transaction ingress and business APIs (Application Programming Interfaces) | Bank-standard Java services with Spring Boot. | Mature request handling and transactional persistence; adds a separate runtime from Python scoring. No framework-specific configuration is prescribed here. |
| Scoring | Python Kafka consumers with an in-process, versioned inference artifact. | Fits the bank's ML workflow and avoids a remote inference hop; requires disciplined packaging, warm-up, and concurrency benchmarks. |
| Messaging | Managed Apache Kafka and a compatible schema registry. | Retained partitioned log, independent subscriptions, and replay; partition planning and operational cost remain necessary. |
| Service-owned data | Managed PostgreSQL for ingestion, scoring, and cases. | Atomic inbox/outbox updates, uniqueness constraints, and case queries; write amplification, connections, backups, and failover require sizing. |
| Evidence and artifacts | Versioned protected object storage, illustrated with Amazon S3. | Economical retained evidence and model objects; asynchronous archive completeness must be reconciled. |
| Analyst application | Browser application plus a dedicated BFF, using request/response and SSE. | Small targeted notifications and authorized case queries; needs reconnection and fan-out handling. |
| Compute and elasticity | Kubernetes, HPA (Horizontal Pod Autoscaler), and KEDA (Kubernetes Event-Driven Autoscaling). | Independent scaling and scheduling; adds cluster operations and warm-capacity costs. |
| Telemetry | OpenTelemetry collectors, Prometheus, Loki, Tempo, Grafana, and Alertmanager. | Separate metrics/log/trace backends with common correlation; telemetry storage and sampling need budgets. |

### Pattern choices

- **Event-driven microservices:** Isolate capture, analysis, and case workflows. The cost is eventual consistency and explicit delivery semantics, addressed by inbox/outbox state and reconciliation.
- **BFF:** Centralize analyst-specific authorization, pagination, and notifications. It introduces another service; it does not own case truth.
- **Caching:** Keep immutable model artifacts in worker memory by digest. A worker can discard and reload this cache. Account feature state remains durable in scoring PostgreSQL; any read cache must be versioned and may not replace an authoritative write. Avoid caching analyst authorization or mutable case detail in shared intermediary caches.
- **Service mesh:** Defer initially. Use authenticated encrypted connections, workload identity, network policies, and application tracing. A mesh can later centralize mTLS (Mutual Transport Layer Security) and traffic policy if the bank already operates one; sidecars and retries add cost and can amplify duplicate work. A mesh does not provide Kafka event idempotency or business authorization.
- **Database ownership:** Separate service databases avoid shared-table coupling. Cross-service queries go through service contracts; evidence is exported through events, accepting eventual consistency.

## 7. Observability, SLOs, and operational response

<!-- diagram:05-observability -->
```mermaid
%% Translated from 05-observability.excalidraw; preserve semantic IDs and relationships.
flowchart LR
    SVC["Gateway + workers<br/>BFF + archiver + replay"]:::service
    COL["OpenTelemetry<br/>collectors"]:::service
    TRACE["Tempo<br/>distributed traces"]:::store
    LOG["Loki<br/>redacted structured logs"]:::store
    MET["Prometheus<br/>service + platform metrics"]:::store
    INF["Kafka + PostgreSQL<br/>platform exporters"]:::service
    DASH["Grafana<br/>SLO / model dashboards"]:::service
    ALERT["Alertmanager<br/>pages + tickets"]:::service
    OPS["Operations + model risk<br/>runbooks and response"]:::external
    EVID["Evidence archive<br/>separate audit record"]:::store
    SVC -->|"trace / span IDs + logs"| COL
    COL -->|"spans"| TRACE
    COL -->|"logs"| LOG
    SVC -->|"application metrics"| MET
    INF -->|"infrastructure metrics"| MET
    TRACE -->|"correlated traces"| DASH
    LOG -->|"trace ID lookup"| DASH
    MET -->|"SLO queries"| DASH
    MET -->|"recording + alert rules"| ALERT
    ALERT -->|"burn rate / lag / gaps"| OPS
    SVC -->|"domain audit events"| EVID
    classDef service fill:#dbeafe,stroke:#334155,color:#0f172a
    classDef store fill:#dcfce7,stroke:#334155,color:#0f172a
    classDef event fill:#fef3c7,stroke:#334155,color:#0f172a
    classDef external fill:#f1f5f9,stroke:#334155,color:#0f172a
```
<!-- /diagram:05-observability -->

[Excalidraw source](diagrams/05-observability.excalidraw) · [Excalidraw preview](diagrams/05-observability.excalidraw.svg) · [Mermaid source](diagrams/05-observability.mmd) · [Rendered Mermaid](diagrams/05-observability.mermaid.svg)

### Signal collection and correlation

- Instrument ingress, database operations, outbox publication, consumer processing, model inference, case creation, and BFF delivery with OpenTelemetry spans. Propagate trace context in synchronous requests and event headers; use span links for delayed processing or replay. [OpenTelemetry describes context propagation across signals](https://opentelemetry.io/docs/concepts/context-propagation/).
- Emit structured logs with timestamp, service/version, environment, event type/ID, receipt correlation ID, trace ID, span ID, model version, and a sanitized error category. Do not log full transaction payloads, feature snapshots, credentials, or personal account data.
- Collect spans and logs through replicated collectors into Tempo and Loki. Scrape application and platform metrics into Prometheus; use Grafana for linked views and Alertmanager for operational routing.
- Correlate logs and spans by trace ID and business records by receipt/analysis ID. Use metric exemplars to point to sampled traces. Never put transaction IDs, account tokens, trace IDs, or replay run IDs into metric labels; they cause unbounded cardinality.
- Retain all durable business/audit evidence separately from sampled traces. Use bounded telemetry queues and drop low-priority telemetry before blocking transaction capture; alert on exporter loss. External synthetic checks detect outages even if the internal telemetry path fails.

### Proposed service-level objectives

All objectives use a rolling **30-day** window. Eligible load is valid authenticated traffic up to the contracted 1,000 transactions/s; failed eligible operations count as bad outcomes. Test bursts separately. Quarantined or missing decisions count as scoring failures rather than disappearing from the denominator.

| Objective | Good outcome / denominator | Target and instrumentation |
|---|---|---|
| Durable acceptance | Eligible submissions that receive a durable receipt within 250 ms / all eligible submissions. | At least 99.9%; record request duration and receipt-commit outcome. |
| Decision timeliness | Unique accepted live receipts with a successful fraud decision committed within 1 second of acceptance / all accepted live receipts old enough to evaluate. | At least 99.9%; join acceptance and decision timestamps and count overdue pending receipts. |
| Analyst notification | Alerts acknowledged by an already connected, authorized browser within 2 seconds of alert commit / alerts destined for such sessions. | At least 99%; record browser acknowledgments, stream disconnects, and missing acknowledgments. Persisted-case recovery covers disconnected analysts separately. |
| Case-query response | Authorized valid case GET requests returning successfully within 200 ms / all such requests. | At least 99%; include server errors and timeouts as failures. |
| Evidence freshness | Unique accepted receipts with verified raw and current processing-status evidence within 5 minutes / accepted receipts old enough to evaluate. | At least 99.99%; reconciliation manifests record pending or quarantined status explicitly, which still fails the decision SLO. |

Evidence completeness is also an invariant: **zero unexplained missing accepted receipts after reconciliation**. Sampling is not acceptable for that check. The freshness SLO does not permit permanent evidence gaps. Source clock skew is recorded; elapsed processing objectives use synchronized server timestamps and detect negative or implausible durations.

### Metrics and alerts

| Metric family | What it reveals | Proposed operational response |
|---|---|---|
| Acceptance latency/errors and request rate | Capture availability and overload. | Page on sustained error-budget burn or receipt-commit failures; inspect database health and admission limits. |
| Decision end-to-end latency, overdue receipts, and consumer lag age | Whether the model pipeline keeps up. | Page if the oldest live unprocessed record exceeds 2 seconds for 2 minutes, or SLO burn is sustained; scale and inspect skew. |
| Outbox oldest-unsent age and unsent count | Broken publication despite successful local commits. | Page if age exceeds 2 seconds for 2 minutes; compare relay and broker health. |
| Archive lag, manifest failures, and receipt gaps | Evidence at risk of loss. | Page for any unexplained reconciliation gap; page when archive age exceeds 5 minutes for 5 minutes. |
| Quarantine count and failure category | Transactions that were never successfully scored. | Ticket every new unresolved item; page when the live failure rate threatens the decision SLO. |
| Alert delivery age, disconnects, and case-query latency | Analyst visibility. | Switch to query fallback; investigate BFF fan-out and session authorization failures. |
| Model score distribution, missing features, and delayed confirmed outcomes | Model degradation and data-quality changes. | Notify model-risk owners for investigation; do not automatically retrain or promote a model solely on drift. |
| Database replication lag, Kafka in-sync replicas, disk, CPU, and connections | Resource exhaustion and reduced redundancy. | Page on loss of required redundancy or forecast storage exhaustion; preserve durable capture guarantees. |

Use multi-window error-budget alerts to distinguish a short spike from sustained impact; initial burn thresholds must be tuned with traffic history. Operational failures go to the platform on-call team; fraud cases go to analysts; model-quality findings go to model-risk owners. Fraud alert volume alone is not proof of infrastructure health.

Dashboards cover live capture-to-decision latency, alert visibility, evidence coverage, replay resource usage, and model quality. Estimate false positives and recall only when reliable delayed labels exist, and report label coverage and delay alongside those estimates.

## 8. Capacity, elasticity, and deployment

<!-- diagram:06-deployment -->
```mermaid
%% Translated from 06-deployment.excalidraw; preserve semantic IDs and relationships.
flowchart LR
    ENTRY["Private bank ingress<br/>analyst identity gateway"]:::external
    LIVE["Kubernetes live pool<br/>replicas across 3 zones"]:::service
    SCALE["HPA + KEDA<br/>requests / CPU / lag"]:::service
    KAFKA["Managed Kafka<br/>3-zone replication"]:::event
    PG["Service-owned PostgreSQL<br/>HA + PITR backups"]:::store
    S3["Protected object store<br/>versioned artifacts / evidence"]:::store
    REPLAY["Replay / analytics pool<br/>separate resource budgets"]:::service
    DR["Second-region recovery<br/>backup + artifact copies"]:::store
    SEC["Identity + keys + secrets<br/>network / topic / data ACLs"]:::service
    OBS["Independent operations<br/>telemetry + external checks"]:::service
    RKAFKA["Replay Kafka cluster<br/>isolated run topics"]:::event
    ENTRY -->|"TLS + identity"| LIVE
    SCALE -->|"keep warm; add capacity"| LIVE
    LIVE -->|"live events"| KAFKA
    LIVE -->|"owned data"| PG
    LIVE -->|"archive / model reads"| S3
    REPLAY -->|"read-only input"| S3
    S3 -->|"asynchronous protected copies"| DR
    PG -->|"backups + transaction logs"| DR
    SEC -->|"workload identity"| LIVE
    LIVE -->|"telemetry"| OBS
    REPLAY -->|"publish / consume replay"| RKAFKA
    classDef service fill:#dbeafe,stroke:#334155,color:#0f172a
    classDef store fill:#dcfce7,stroke:#334155,color:#0f172a
    classDef event fill:#fef3c7,stroke:#334155,color:#0f172a
    classDef external fill:#f1f5f9,stroke:#334155,color:#0f172a
```
<!-- /diagram:06-deployment -->

[Excalidraw source](diagrams/06-deployment.excalidraw) · [Excalidraw preview](diagrams/06-deployment.excalidraw.svg) · [Mermaid source](diagrams/06-deployment.mmd) · [Rendered Mermaid](diagrams/06-deployment.mermaid.svg)

### Capacity starting point

These calculations assume peak load is sustained, to expose an upper planning case rather than claim this is the bank's daily traffic:

- 1,000 transactions/s produces **86.4 million transactions/day**.
- At 2 KiB per received event, raw traffic is about **164.8 GiB/day** before compression. At 4 KiB per scored event including its feature snapshot, scored traffic adds about **329.6 GiB/day**.
- Those two streams alone require about **10.1 TiB** for seven days with three replicas, before indexes, segment overhead, alerts, operational headroom, or replay. Compression and actual average record size must be measured.
- The combined unreplicated received/scored payload rate is about **5.9 MiB/s**. Database writes, model cost, hot accounts, and retention can dominate before network throughput does.
- Begin with **24 partitions** on the received and scored topics. Benchmark the account-key distribution and consumer throughput; one exceptionally hot account remains serial within its partition.
- If a warm scoring replica sustains **250 transactions/s in a benchmark**, provision **8 live replicas** for 2,000 transactions/s of nominal capacity. At roughly 50% average utilization, there is catch-up headroom. The 250 figure is a sizing hypothesis, not a measured result.
- After a one-minute scoring outage at peak, about 60,000 transactions accumulate. At 2,000/s processing and 1,000/s new arrivals, catch-up takes roughly another minute, excluding warm-up and rebalance time. The latency SLO is breached during this event; buffering preserves data, not timeliness.

### Scaling by workload

| Component | Scaling method | Constraint and mitigation |
|---|---|---|
| Ingestion and BFF | Add replicas based on requests, CPU, and active connections. | Bound database pools and drain SSE sessions during rollout; maintain replicas across zones. |
| Scoring | KEDA reacts to lag; keep warm workers and scale node capacity ahead of known peaks. | Useful parallelism is bounded by partitions and per-key order. Load the model before marking a worker ready. |
| Case service | Scale consumers and query replicas independently. | Database contention and case update ordering need load tests; use optimistic case versions. |
| Outbox relays | Add key-owned publishing lanes and tune batch sizes. | Preserve per-account order and avoid polling overload. |
| Kafka | Add broker capacity, rebalance safely, and expand topic partitions when justified. | More partitions change key assignment; migrate with an explicit ordering plan rather than increasing counts during a critical incident. |
| PostgreSQL | Tune indexes, partition large history, bound retention, and size write capacity. | Scale up initially; shard by bank/account only when measured limits justify its complexity. |
| Archiving | Parallel consumers and batched object writes. | Object batching must remain within the evidence-freshness target; bound memory and retry queues. |
| Replay and analytics | Independent jobs, broker capacity, stores, and resource quotas. | Pre-stage audit datasets; throttle or pause these workloads before live detection loses capacity. |

KEDA's [Kafka scaler documentation](https://github.com/kedacore/keda-docs/blob/main/content/docs/2.18/scalers/apache-kafka.md) explains the partition/consumer relationship. Adding workers beyond useful partitions does not solve a hot key. Warm capacity is necessary because reactive scaling, node provisioning, and model loading take time.

### Example cloud realization

Use Amazon EKS (Elastic Kubernetes Service) for application pools, managed Kafka such as Amazon MSK (Managed Streaming for Apache Kafka) for the event log, managed PostgreSQL such as Amazon RDS (Relational Database Service), and S3 for protected evidence and artifacts. These are deployment candidates, not resources created by this project.

- Spread live pods and broker replicas over three availability zones; use readiness checks, disruption budgets, and reserve capacity. [Kubernetes topology-spread constraints](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/) help distribute pods, but do not by themselves guarantee enough capacity after a failure.
- Keep databases and brokers private. Use workload identity, restricted network paths, managed keys, and private service endpoints where supported.
- Validate the managed Kafka version, supported broker settings, partition quotas, and scaling lead times before mapping the design to a service tier.
- Choose database deployment options that provide the required commit durability and tested failover behavior. A generic “Multi-AZ” label is not sufficient evidence for the RPO target.
- Budget cross-zone traffic, evidence copies, model downloads, warm replicas, and observability storage. Managed services reduce operations work but retain platform limits and vendor dependency.
- Keep replay/analytics on a separate workload pool and separate broker cluster. Separate credentials and ACLs (Access Control Lists) prevent a replay identity from publishing live alerts.

## 9. Failure modes, security, and trade-offs

### Failure modes and single points of failure

The deployment and replay diagrams show the redundancy and recovery boundaries. Replication addresses some failures; shared regional infrastructure, identity, keys, and operator mistakes remain common-cause risks.

| Failure or dependency | Behavior and mitigation | Remaining risk |
|---|---|---|
| Ingestion database unavailable | Reject new submissions without a receipt; upstream retries. Use synchronous HA (High Availability), backups, and failover drills. | The logical ingestion store is a capture dependency; a regional outage interrupts acceptance. |
| Kafka unavailable | Retain committed outbox rows; resume publication later. Apply admission limits before database storage exhaustion. | Detection becomes delayed; stop accepting if safe buffering is exhausted. |
| Scoring worker or model fails | Resume from committed inbox state; keep a compatible approved model warm; quarantine irrecoverable records. | Data can remain pending and latency targets can fail. |
| Case database unavailable | Retain scored events in Kafka and retry; no alert before case commit. | Analysts see delayed cases even if scoring succeeds. |
| Object storage or archiver unavailable | Retain inputs and outboxes as needed; stop pruning; reconcile later. | A prolonged outage beyond all source-retention windows risks permanent evidence loss. |
| BFF or browser disconnects | Reconnect and query durable cases with version/cursor reconciliation. | Notifications are delayed; disconnected analysts are not covered by the connected-session latency SLO. |
| Identity provider or key service unavailable | Use only still-valid, approved cached verification material; deny unverified access. | Shared identity/key dependencies can interrupt the whole solution; test their recovery separately. |
| Region loss or operator corruption | Fence writers, restore independent backups, reconcile with upstream, and replay under approval. | Asynchronous copies can lose recent data; RPO/RTO must be proven, not inferred from replication. |

### Security and model governance

- Authenticate bank producers and analysts; apply least-privilege service, topic, and database identities. Authorize every case query and update by bank, role, and case scope.
- Encrypt transport and stored evidence. Separate tokenization keys from the detection platform and audit privileged reads, model promotions, replay requests, and retention-policy changes.
- Protect analyst commands against unauthorized browser requests; validate inputs and redact responses. Do not expose Kafka or databases to the browser.
- Sign model artifacts, retain approval/evaluation records, and pin the digest and feature schema per analysis job. Model activation is a broadcast control stream with a subscription per worker or an equivalent version-registry refresh; a shared work-distribution group would not update every worker. Stage compatible artifacts before activating them, reserve the chosen version once per analysis, and keep it through retries. Roll out in shadow mode, then a limited canary, with an explicit rollback policy.
- Define independent review for model-policy changes and operational replay/redrive. A model change does not retroactively alter the historical record.
- Data-minimization, retention, residency, and legal holds need jurisdiction-specific approval. No particular regulation or legal conclusion is assumed by this report.

### Critical trade-offs

| Choice | Benefit | Cost and mitigation |
|---|---|---|
| Asynchronous detection | Keeps capture independent of model and case availability. | No immediate payment block; downstream delay is visible through separate milestones and SLOs. |
| Transactional inbox/outbox | Durable transitions and duplicate-safe effects without cross-system transactions. | More writes, cleanup, and relay lag; benchmark and reconcile. |
| Account-key partitioning | Ordered per-account feature updates. | Hot-key limits and complicated repartitioning; measure skew and plan migrations. |
| Exact decision evidence | Historical analysis can be reconstructed and explained. | Larger sensitive evidence volume; bound snapshots and tightly restrict access. |
| Isolated replay | Audit workloads cannot flood live alerts or consume all live capacity. | Extra infrastructure cost and duplicated deployment policy. |
| Managed infrastructure and warm capacity | Lower operations burden and predictable response to peaks. | Higher baseline cost; measure against bank-standard alternatives. |
| Service separation | Independent scaling and clear data ownership. | More contracts and operational dependencies; avoid splitting services beyond the responsibilities justified here. |

## 10. Delivery plan, validation, and rubric coverage

### Implementation stages

1. Agree on detection versus authorization scope, source retry guarantees, latency targets, retention, data residency, model approval, and recovery objectives.
2. Implement durable ingestion and outbox publication, schema validation, receipt reconciliation, and duplicate/conflicting-request behavior.
3. Implement scoring in shadow mode with versioned features and approved artifacts; compare against the existing batch system without notifying analysts.
4. Add idempotent case handling, analyst queries and live notifications, evidence archiving, and isolated replay. Verify all six domain event contracts.
5. Deploy telemetry and alert runbooks, then run load, outage, restore, and model-quality validation before enabling live analyst alerts.
6. Roll out gradually, measure SLOs and false-positive workload, and retire batch detection only after reconciliation and operational sign-off.

### Required validation before production

| Exercise | Evidence required |
|---|---|
| 1,000 transactions/s sustained; burst above that limit | Latency/SLO results, rejection behavior, pool sizes, storage and broker headroom. |
| Duplicate, conflicting, late, and out-of-order transactions | Stable receipts, one durable live decision per analysis ID, no double feature updates or alerts. |
| Crash after each commit/publish boundary | Recovery without lost accepted receipts; duplicates safely absorbed. |
| Kill worker, broker, database primary, or an availability zone | Measured lag, failover time, and acknowledged-data reconciliation. |
| Archive outage and corrupt/missing evidence | Pruning stops, gaps page operators, replay fails clearly on incomplete evidence. |
| Historical replay at audit scale | Evidence hashes, pinned inputs/artifacts, comparison results, and proof that live alert publication is denied. |
| Disconnected browser and BFF rollout | Durable case recovery, no authorization leak, version/cursor reconciliation. |
| Whole-region and logical-corruption recovery | Measured RPO/RTO, key availability, old-writer fencing, and source-ledger reconciliation. |
| Model-quality and drift review | Approved evaluation, missing-feature behavior, label coverage, analyst workload, and rollback evidence. |

These exercises are a validation plan. They have not been executed against a running fraud platform in this repository.

### Rubric mapping

| Rubric area | Report evidence |
|---|---|
| At least three service functions with inputs, outputs, and coupling | Sections 2–3: ingestion, scoring, cases, BFF, evidence, replay, and controls. |
| A trigger for every service; event publishers and consumers | Section 2 service table and section 3 event contracts. |
| At least three key metrics, telemetry collection and correlation | Section 7 SLOs, metrics, and signal paths. |
| Single points of failure, data loss, and restoration | Section 5 recovery targets and section 9 failure matrix. |
| Scaling services, analytics, and messaging | Section 8 workload table and capacity assumptions. |
| Component architecture, event flow, and transaction flow | Views 01, 02, and 03, with additional replay, observability, and deployment views. |
| Rationale, financial-service risks, and trade-offs | Sections 1, 6, and 9. |
| Deployment and exceptional audit workloads | Sections 5 and 8. |
| Readable submission | This README, the vector diagram previews, and [the PDF report](report.pdf). |

### Verification and delivery

The Excalidraw scenes were authored and rendered first. Mermaid sources were then translated from their annotated nodes and arrows, preserving labels and directed relationships. The README embeds those same Mermaid sources. Both diagram formats are retained for review; see [diagram maintenance](diagrams/README.md).

Run the dependency-free structural checks from the repository root:

```bash
python3 02_SW_Architecture_Patterns/project/scripts/verify_design.py
```

The check verifies Excalidraw node/edge metadata against visible labels and arrow bindings, exact Mermaid translation and embedded README parity, local file targets, and SVG/PDF presence and freshness. A Mermaid renderer must additionally parse/render the diagrams to validate syntax; source parity alone is not a rendering test. Refresh static previews and the PDF whenever sources change.

Exports were produced with Excalidraw 0.18.1 and Mermaid 12.4.1. The PDF uses larger portrait pages for the four dense flow diagrams and landscape pages for the report and remaining figures, preserving vector graphics for zooming.

### Documentation sources

Technical choices were checked against current documentation during authoring. Provider settings and supported versions still need verification for the bank's chosen deployment tier.

- [Excalidraw element creation](https://docs.excalidraw.com/docs/@excalidraw/excalidraw/api/excalidraw-element-skeleton) and [export utilities](https://docs.excalidraw.com/docs/@excalidraw/excalidraw/api/utils/export).
- [Mermaid flowchart syntax](https://mermaid.js.org/syntax/flowchart.html).
- [Apache Kafka producer configuration](https://kafka.apache.org/documentation/#producerconfigs) and [delivery semantics](https://kafka.apache.org/35/design/design/).
- [PostgreSQL backup and recovery](https://www.postgresql.org/docs/current/continuous-archiving.html).
- [OpenTelemetry context propagation](https://opentelemetry.io/docs/concepts/context-propagation/).
- [KEDA Kafka scaler](https://github.com/kedacore/keda-docs/blob/main/content/docs/2.18/scalers/apache-kafka.md).
- [Kubernetes topology spread](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/).
- [Amazon S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html).
