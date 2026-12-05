# Software Architecture Patterns

This subdirectory contains my notes and resources of the [Udacity Software Architecture Patterns Course](https://www.udacity.com/course/software-architecture-patterns--cd14601).

I drew the diagrams using [Excalidraw](https://excalidraw.com/).

Table of contents:

- [Software Architecture Patterns](#software-architecture-patterns)
  - [Introduction to Software Architecture](#introduction-to-software-architecture)
    - [What is Software Architecture?](#what-is-software-architecture)
      - [Example: Food delivery service architecture, with increasing detail](#example-food-delivery-service-architecture-with-increasing-detail)
    - [Why Design Our Own Software?](#why-design-our-own-software)
      - [Examples of Software Design](#examples-of-software-design)
    - [Architecture Pattern: Monolith](#architecture-pattern-monolith)
    - [Architecture Pattern: MVC = Model-View-Controller](#architecture-pattern-mvc--model-view-controller)
      - [Django's MVC Implementation](#djangos-mvc-implementation)
    - [Architecture Pattern: Layered](#architecture-pattern-layered)
      - [Extra: Domain-Driven Design (DDD) and Onion Architecture](#extra-domain-driven-design-ddd-and-onion-architecture)
    - [Architecture Pattern: Event-Driven](#architecture-pattern-event-driven)
    - [Exercise: Architecture Archetypes](#exercise-architecture-archetypes)
      - [Stage 1: Launch the MVP](#stage-1-launch-the-mvp)
      - [Stage 2: Evolve for Growth](#stage-2-evolve-for-growth)
    - [Summary: Introduction to Software Architecture](#summary-introduction-to-software-architecture)
  - [Communicating Software Architecture](#communicating-software-architecture)
    - [Communicating Software Architecture: Introduction](#communicating-software-architecture-introduction)
    - [Mermaid](#mermaid)
    - [D2: Declarative Diagramming](#d2-declarative-diagramming)
    - [Extra: Excalidraw](#extra-excalidraw)
    - [Communicating Sequences](#communicating-sequences)
    - [Sequence Diagrams: Exercise](#sequence-diagrams-exercise)
    - [Communicating Events](#communicating-events)
    - [Event Diagrams: Exercise](#event-diagrams-exercise)
    - [System Architecture](#system-architecture)
    - [System Architecture: Exercise](#system-architecture-exercise)
      - [HVAC System Sequence Diagram](#hvac-system-sequence-diagram)
      - [HVAC System Event Flow Diagram](#hvac-system-event-flow-diagram)
      - [HVAC System Architecture Diagram](#hvac-system-architecture-diagram)
  - [Microservices and Modular Design Patterns](#microservices-and-modular-design-patterns)
    - [From Systems to Services](#from-systems-to-services)
    - [Form Systems to Services: Exercise](#form-systems-to-services-exercise)
    - [Microservices: The Good, The Bad, and The Ugly](#microservices-the-good-the-bad-and-the-ugly)
    - [Exercise: Monoliths vs. Microservices](#exercise-monoliths-vs-microservices)
    - [How Do I Make My Service Micro?](#how-do-i-make-my-service-micro)
    - [Communicating Microservices](#communicating-microservices)
    - [Exercise: Moving to Microservices](#exercise-moving-to-microservices)
    - [Microservice Patterns: Resilience](#microservice-patterns-resilience)
    - [Microservice Patterns: Consistency](#microservice-patterns-consistency)
    - [Microservice Patterns: Performance](#microservice-patterns-performance)
    - [Microservice Patterns: Exercise](#microservice-patterns-exercise)
  - [Cloud-Native Architectural Patterns](#cloud-native-architectural-patterns)
    - [Cloud-Native Fundamentals](#cloud-native-fundamentals)
    - [Events in the Cloud](#events-in-the-cloud)
    - [The 12 Factors](#the-12-factors)
      - [1. Codebase](#1-codebase)
      - [2. Dependencies](#2-dependencies)
      - [3. Config](#3-config)
      - [4. Backing Services](#4-backing-services)
      - [5. Build, Release, Run](#5-build-release-run)
      - [6. Processes](#6-processes)
      - [7. Port Binding](#7-port-binding)
      - [8. Concurrency](#8-concurrency)
      - [9. Disposability](#9-disposability)
      - [10. Dev/Prod Parity](#10-devprod-parity)
      - [11. Logs](#11-logs)
      - [12. Admin Processes](#12-admin-processes)
    - [Exercise: Cloud Native Concepts](#exercise-cloud-native-concepts)
    - [Scaling in the Cloud](#scaling-in-the-cloud)
    - [Exercise: Scaling in the Cloud](#exercise-scaling-in-the-cloud)
    - [Resilience in the Cloud](#resilience-in-the-cloud)
    - [Exercise: Resilience in the Cloud](#exercise-resilience-in-the-cloud)
    - [Cost-Efficiency in the Cloud](#cost-efficiency-in-the-cloud)
    - [Exercise: Cost-Efficiency in the Cloud](#exercise-cost-efficiency-in-the-cloud)
  - [Data and AI Architecture Patterns](#data-and-ai-architecture-patterns)
    - [Batch an Streaming Data Architectures](#batch-an-streaming-data-architectures)
    - [Exercise: Data-Centric Architectures](#exercise-data-centric-architectures)
    - [Data Persistence and Scaling](#data-persistence-and-scaling)
    - [Data Governance](#data-governance)
    - [Exercise: Data Governance](#exercise-data-governance)
    - [Machine Learning Architecture](#machine-learning-architecture)
    - [Machine Learning Orchestration](#machine-learning-orchestration)
    - [Artificial Intelligence Architecture Patterns](#artificial-intelligence-architecture-patterns)
    - [Exercise: ML and AI Architecture Patterns](#exercise-ml-and-ai-architecture-patterns)
    - [ML and AI Observability](#ml-and-ai-observability)
    - [Exercise: ML and AI Observability](#exercise-ml-and-ai-observability)
  - [Distributed Architecture Patterns](#distributed-architecture-patterns)
    - [At the Edge: Cache and CDN](#at-the-edge-cache-and-cdn)
    - [Advanced CDN](#advanced-cdn)
    - [Exercise: Leveraging CDN](#exercise-leveraging-cdn)
    - [IoT and Edge Networking](#iot-and-edge-networking)
    - [Exercise: IoT and Edge Networking](#exercise-iot-and-edge-networking)
    - [Blockchain and Distributed Consensus](#blockchain-and-distributed-consensus)
    - [Exercise: Blockchain and Distributed Consensus](#exercise-blockchain-and-distributed-consensus)
  - [Project: Real-Time Financial Fraud Detection -- Solution Design](#project-real-time-financial-fraud-detection----solution-design)
    - [Project Overview](#project-overview)
    - [Instructions](#instructions)
    - [Rubric](#rubric)

## Introduction to Software Architecture

### What is Software Architecture?

- Architectural thinking starts by identifying a system's key components and how they interact.
- We refine a high-level model by adding detail progressively:
  - Identify the actors and external systems: a food delivery platform connects users, drivers, restaurants, and a payment processor.
  - Describe how users access the platform, the functionality it provides, and how it persists data.
  - Specify how requests move between components and how security and performance features, such as rate limiting, work.
- We prioritize architectural characteristics according to the system's needs; for instance:
  - **Banking systems:**
    - **Security:** Protect money and sensitive financial information from unauthorized access.
    - **Availability:** Support around-the-clock operation, subject to specific exceptions.
    - **Integrity:** Keep records correct so payments and withdrawals affect accounts by the intended amounts.
  - **Video streaming services:**
    - **Performance:** Deliver large volumes of video to many users globally. Compression can reduce data volume and improve stream quality; Netflix invests in this area.
    - **Scalability:** Accommodate growing demand, including more replicas, connections, and load.
    - **Ease of use:** Make content easy to find and play across televisions, phones, and tablets, including for young users.
  - **Car control systems:**
    - **Safety:** Use fail-safes that prioritize safety over convenience or performance because malfunctions can cause physical harm.
    - **Real-time responsiveness:** Respond promptly to inputs such as brake-pedal presses; delays can endanger drivers and other road users.
    - **Reliability:** Tolerate real-world inputs and conditions while remaining available and predictable.

![Key Characteristics](./assets/key_characteristics.png)

#### Example: Food delivery service architecture, with increasing detail

![Food Delivery Architecture](./assets/food_delivery_architecture_0.png)

![Food Delivery Architecture](./assets/food_delivery_architecture_1.jpeg)

![Food Delivery Architecture](./assets/food_delivery_architecture_2.jpeg)

Some components:

- **API gateway:** An entry point for client requests to the platform's API (Application Programming Interface).
  - Routes requests to the appropriate backend service, such as orders or restaurants; if it only does that, it's the same as the **reverse proxy**.
  - However, usually, an API Gateway does more than just routing: it can centralize authentication, logging, and rate limiting.
  - Example: Route `POST /orders` from the customer app to the order service. The service still checks business rules, such as whether the customer may access a particular order.
- **Load balancer:** Distributes incoming traffic across healthy server or service instances to spread work and maintain availability.
  - Example: Distribute order requests among three instances of the order service and stop sending requests to an instance that fails health checks.
  - A gateway manages API routes and policies; a load balancer selects an instance to handle traffic. One product can perform both roles, and their placement depends on the architecture.
- **Payment gateway:** Securely exchanges payment information and authorization requests between the application and payment-processing systems.
  - Example: During checkout, submit a payment request and receive its status before advancing the order's payment workflow.
  - A payment provider may bundle gateway and processing functions. The platform's payment service handles its own business rules and records the payment outcome.
- **Redis cache:** A fast, in-memory store used here to keep temporary copies of frequently requested data and reduce database reads.
  - Example: Check Redis for a restaurant menu; on a cache miss, read it from the database and cache the result.
  - Use expiration through a TTL (Time To Live) and update or invalidate cached entries when necessary. Cached data can become stale; the durable database remains the source of truth in this design.
- **Rate limiter:** Restricts how many requests a caller can make within a time period to control abuse and protect system capacity.
  - Example: Allow an illustrative limit of 100 restaurant-search requests per user per minute, then reject excess requests, commonly with HTTP (Hypertext Transfer Protocol) status `429 Too Many Requests`.
  - It can run in the API gateway or a service and use shared Redis counters so multiple instances enforce a common limit.
- **Core services:** Implement the platform's main business capabilities and rules.
  - Examples include managing users, restaurant menus, orders, payments, and driver assignments.
  - They coordinate state changes and integrations: an order service can check availability, request payment, and arrange delivery. These capabilities may be modules in one application or separately deployed services.
- **Data layer:** Stores and retrieves application data through databases and the code that accesses them.
  - Example: Persist customers, restaurants, orders, and payment references so records survive application restarts.
  - Its design determines how data is queried, kept consistent, and recovered. Cache use complements durable storage.
- **Maps API:** An external interface for mapping capabilities, such as displaying maps, converting addresses to coordinates, or calculating routes and travel times.
  - Example: Locate a delivery address and estimate a driver's journey from the restaurant to the customer.
  - Live driver tracking also requires the driver's app to send location updates; route calculations alone do not supply those updates.
- **Push notification service:** Sends messages from the backend to users' devices through platform delivery systems, including when the app is not open on screen.
  - Example: Notify the customer that an order was accepted or that the driver is approaching.
  - Providers such as Firebase Cloud Messaging deliver messages to registered app instances. Keep order status in the backend so opening the app retrieves the current state independently of a notification.

Component references:

- [API gateways and load balancing (Apache APISIX)](https://apisix.apache.org/learning-center/api-gateway-vs-load-balancer/)
- [Payment gateways (Stripe)](https://stripe.com/resources/more/payment-gateways-101)
- [Redis caching](https://github.com/redis/docs/blob/main/content/develop/use-cases/cache-aside/go/_index.md)
- [Redis rate limiting](https://github.com/redis/docs/blob/main/content/commands/incr.md)
- [Google Maps documentation](https://developers.google.com/maps/documentation/)
- [Firebase Cloud Messaging architecture](https://firebase.google.com/docs/cloud-messaging/fcm-architecture)

Additional resource: [Encoding & Quality (Netflix Research)](https://research.netflix.com/research-area/video-encoding-and-quality) explains Netflix's work on video encoding and quality.

### Why Design Our Own Software?

- Choose an architecture that fits current requirements and can evolve as needs change.
- **Twitter example:** Traffic during the 2010 World Cup exposed scaling limits that adding servers could no longer solve economically. Twitter redesigned its stack and reorganized its engineering teams.
  - Its original design favored a quick launch; needing a redesign later did not make that initial trade-off wrong.
  - **Conway's law:** Systems tend to reflect team structure; architectural changes can also drive team restructuring.
- Make trade-offs deliberately: prioritize reliability for safety-critical systems, rapid iteration for early products, and compatibility and data integrity for legacy rewrites.

Further reading: [New Tweets per second record, and how!](https://blog.x.com/engineering/en_us/a/2013/new-tweets-per-second-record-and-how).

#### Examples of Software Design

- **Nuclear power plant control system:** Prioritize stability, safety, and timely responses; accept higher operating costs to maintain these characteristics.
- **Growing social media app:** Prioritize rapid development, adaptability, and a responsive interface; some reduction in reliability may be acceptable initially.
- **Government agency's legacy system rewrite:** Prioritize backward compatibility and reliability to preserve internal workflows; accept greater development effort.
- Balance competing characteristics according to business needs. Improving one does not always require sacrificing another, but some compromises are necessary.

### Architecture Pattern: Monolith

- **A monolith packages the application's business capabilities into one deployable unit**, typically maintained in a shared codebase.
  - Components within the same process communicate through function calls, avoiding network latency and serialization overhead between those components.
  - A single database is common, but is not a requirement of the pattern.
- **Internal structure still matters:** Organize code into clear modules rather than allowing dependencies to grow ad hoc.
  - A layered structure separates presentation, business logic, and data access.
  - MVC (Model–View–Controller) separates data and domain behavior, presentation, and request handling.
- **Advantages:**
  - Simple deployment and local development help small teams ship features, gather feedback, and iterate quickly.
  - Debugging and tracing requests are easier when the relevant code runs in one process.
  - Operations within one transactional database can maintain consistency without coordinating distributed transactions.
- **Limitations as the system grows:**
  - A faulty component can affect the whole application, and deploying a change requires deploying the application as a unit.
  - Scaling usually replicates the entire application, even when only one feature needs more capacity--for example, a busy product catalog alongside rarely used administration features.
  - Shared code and release schedules can increase coordination costs and limit team independence.
- **Good fit:** Startups validating an idea, small teams with limited resources, and applications that benefit from straightforward transactions.
- **Reconsider the design** when deployments become bottlenecks, components need different scaling strategies, or teams need independent releases. A well-structured monolith can still support substantial scale; growth alone does not require microservices.

![Monolithic vs Microservices](./assets/monolith_vs_microservices.png)

![Monolithic vs Ad-hoc](./assets/monolith_vs_adhoc.jpeg)

### Architecture Pattern: MVC = Model-View-Controller

- **MVC (Model–View–Controller)** separates responsibilities within an application:
  - **Model:** Represents domain data, behavior, and business rules independently of presentation.
  - **View:** Presents information to the user, such as a page built with HTML (Hypertext Markup Language) and styled with CSS (Cascading Style Sheets).
  - **Controller:** Handles user input, invokes model operations, and selects the view and data to return.
- **Example -- Add to cart:** The controller receives the request, asks the model to update the cart, and supplies the updated data to the view.
- **Benefits:** Clear responsibilities improve testability, support parallel work, and give developers predictable places for code. Web frameworks adapt these ideas with different terminology.
- **Scope:** MVC organizes application code; a monolith describes how the application is packaged and deployed. They can be used together.
- **Communication differs from strict layering:** MVC does not impose an adjacent-layer-only call sequence. Interactions can connect any of its three roles as the MVC variant permits--for example, a controller updates the model, a view reads model state, and model changes notify the view.
  - This flexibility still preserves responsibilities: the model should remain independent of presentation details, and framework conventions may restrict interactions.
  - Strict layered architecture restricts calls to the next lower layer; relaxed layering may allow skipping layers. MVC can itself organize the presentation layer of a larger layered application.
- **Limitations:** Controllers can become bloated and responsibilities can blur. Related presentation patterns include MVP (Model–View–Presenter) and MVVM (Model–View–ViewModel).

![MVC](./assets/mvc.png)

![MVC Evolution](./assets/mvc_evolution.png)

Further reading: [MVC Explained](https://www.tomdalling.com/blog/software-design/model-view-controller-explained/).

#### Django's MVC Implementation

- Django describes its organization as **MTV (Model–Template–View)**. Its names do not map exactly to conventional MVC terminology. [Official explanation](https://docs.djangoproject.com/en/stable/faq/general/#django-appears-to-be-a-mvc-framework-but-you-call-the-controller-the-view-and-the-view-the-template-how-come-you-don-t-use-the-standard-names).

| Responsibility | Django implementation |
| --- | --- |
| Model: data and domain behavior | Classes in `models.py`; the ORM (Object–Relational Mapper) provides database access. |
| Presentation, usually called the MVC view | Templates, commonly under `templates/`, define how the selected data appears. |
| Select data and construct a response | A function or class-based view in `views.py` handles a request and may render a template. |
| Dispatch input to a handler | The framework uses URL (Uniform Resource Locator) patterns in `urls.py` to select a view. Django identifies this routing machinery as its controller. |

- So in comparison to the MVC:

| Traditional MVC | Django |
|---|---|
| Model | Model |
| View | Template |
| Controller | View + framework routing (`urls.py`) |

- For a practical comparison, a Django view performs much of the orchestration commonly assigned to a web MVC controller, while routing is handled by the framework.
- **Example -- Display a restaurant menu:** In an existing Django project, register an app named `menu` in `INSTALLED_APPS`, retain the default app-template discovery, and create the following files. Models define fields and behavior; migrations create the corresponding database structure. [Model documentation](https://docs.djangoproject.com/en/stable/topics/db/models/).

```python
# menu/models.py
from django.db import models


class Dish(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
```

```python
# menu/views.py
from django.shortcuts import render

from .models import Dish


def menu_list(request):
    dishes = Dish.objects.order_by("name")
    return render(request, "menu/list.html", {"dishes": dishes})
```

```python
# menu/urls.py
from django.urls import path

from . import views

urlpatterns = [
    path("", views.menu_list, name="menu-list"),
]
```

```python
# Project URL configuration, e.g. config/urls.py
from django.urls import include, path

urlpatterns = [
    path("menu/", include("menu.urls")),
    # Retain other project routes here.
]
```

```html
<!-- menu/templates/menu/list.html -->
<h1>Menu</h1>
<ul>
  {% for dish in dishes %}
    <li>{{ dish.name }} -- {{ dish.price }}</li>
  {% empty %}
    <li>No dishes available.</li>
  {% endfor %}
</ul>
```

```bash
python manage.py makemigrations menu
python manage.py migrate
python manage.py runserver
```

- Open `http://127.0.0.1:8000/menu/`: URL routing selects `menu_list`, the view retrieves dishes through the model, and `render()` combines the template and context into an HTTP (Hypertext Transfer Protocol) response. The template displays the empty message until dishes are added. [Routing, views, and templates tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial03/).
- Keep presentation in templates and reusable business rules outside request handlers. Models can hold domain behavior; more complex workflows can use separate application services.

### Architecture Pattern: Layered

- **Layered architecture** separates code by responsibility:
  - **Presentation:** Handles user interaction and incoming requests.
  - **Business logic:** Executes business operations and enforces rules, such as pricing and order validation.
  - **Data access:** Reads and writes persistent data.
- **Dependency rules:** In strict layering, a layer uses only the layer immediately below it; relaxed layering permits skipping layers. For example, presentation should not bypass business rules by updating the database directly.
- **Layers are logical boundaries; tiers are deployment boundaries.** All three layers can run in one monolith; separate layers do not require separate servers.
- **Benefits:** Clear boundaries support focused testing, team responsibilities, and reuse of business rules across web and mobile interfaces.
  - Hiding database details behind stable interfaces reduces the impact of switching databases, although differences in queries, transactions, and schemas can still require changes.
- **Costs:** Unnecessary pass-through layers add complexity and call or mapping overhead. Network latency arises when calls cross deployment boundaries, not simply because code has layers.
- **Relationship to MVC (Model–View–Controller):** MVC separates interaction and presentation responsibilities; layering defines broader application boundaries. MVC can organize the presentation layer of a layered application.

![Layered Architecture](./assets/layered_architecture.png)

#### Extra: Domain-Driven Design (DDD) and Onion Architecture

- **DDD (Domain-Driven Design):** Model business concepts and rules with domain experts.
  - **Ubiquitous language:** Shared terminology in discussions and code.
  - **Bounded context:** A boundary within which a model applies, such as ordering or delivery.
  - **Domain objects:** Entities have identity; value objects are defined by values; aggregates enforce consistency through a root entity; domain services hold rules that do not belong to one object.
- **Fit with layering:** Each context can separate these responsibilities:

| Layer | Responsibility | Example |
| --- | --- | --- |
| Presentation | Handle input and responses. | Receive an order request. |
| Application | Coordinate the use case. | Load an order, call `accept()`, save it. |
| Domain | Enforce business rules. | Reject acceptance of a cancelled order. |
| Infrastructure | Implement storage and integrations. | Save orders; send notifications. |

- **Onion architecture:** Source-code dependencies point inward toward the domain. Inner layers define interfaces; infrastructure implements them, keeping business rules independent of databases and frameworks. Runtime calls can still reach outward through those interfaces.
- **Use when business rules are complex:** DDD shapes the model; Onion protects it from technical details. Both work within a monolith and do not require microservices.

![Onion Architecture](./assets/onion_architecture.png)

References:

- [Bounded contexts](https://martinfowler.com/bliki/BoundedContext.html)
- [DDD layers](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/ddd-oriented-microservice)
- [Domain model patterns](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/microservice-domain-model)
- [Onion/Clean architecture](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures).

### Architecture Pattern: Event-Driven

- **Event-driven architecture:** Components publish events describing what happened, such as `OrderReceived` or `PaymentFailed`; interested consumers react to them.
  - In **publish–subscribe**, publishers send events through an event channel or broker without calling each subscriber directly.
  - Consumers typically process events asynchronously; the publisher does not wait for their business operations to finish.
- **Example -- Checkout:**
  - With synchronous request–response, checkout waits for payment, inventory, and shipping calls; a slow or unavailable dependency can delay the response.
  - With events, checkout records the order, publishes `OrderReceived`, and acknowledges that processing has started. Payment, inventory, notifications, and analytics react as the workflow progresses.
  - Acknowledging receipt does not mean payment succeeded or delivery is confirmed; dependent steps still need coordination.
- **Benefits:**
  - Loose coupling lets consumers evolve and scale independently.
  - New subscribers, such as fraud detection or marketing services, can react to existing events without changing publisher logic, provided those events contain the information they need.
  - Fits workflows spanning multiple systems or teams.
- **Trade-offs:**
  - **Eventual consistency:** Updates happen at different times; an accepted order may appear before inventory is updated.
  - **Harder tracing:** A workflow crosses handlers and services, so logs must be correlated rather than followed through one call stack.
  - **Failure propagation:** Invalid events or faulty consumers can disrupt downstream processing; asynchronous communication still requires error handling.
- **Fit with other patterns:** A monolith or layered application can also use events. Deployment structure, code organization, and communication style are separate design choices.
- **Use when** asynchronous workflows and loose coupling justify the additional coordination and operational complexity.

![Request-Response](./assets/request_response.png)

![Event-Driven Architecture](./assets/event_driven_architecture.png)

![Comparing Request and Event](./assets/comparing_request_and_event.png)

![Publisher-Subscriber](./assets/publisher_subscriber.png)

![Synchronous vs Asynchronous](./assets/synch_asynch.png)

Further reading: [Event-Driven Architecture -- AWS](https://aws.amazon.com/event-driven-architecture/).

### Exercise: Architecture Archetypes

- **Scenario:** EcoDweller Solutions is building a SHEMS (Smart Home Energy Management System) to help homeowners monitor and optimize energy use. Architecture should evolve with its business needs.

#### Stage 1: Launch the MVP

- **Goal:** A small team with limited funding needs to launch an MVP (Minimum Viable Product) quickly and validate it with early adopters.
- **Requirements:** Ingest real-time readings from one smart-meter model, display historical consumption in a basic web dashboard, and manually switch a smart plug on or off.
- **Proposed architecture:** A monolith handles web requests, authentication, ingestion, dashboard rendering, and device communication; an external database persists the data.
  - **Advantage:** One application simplifies development and deployment, helping the team launch and iterate quickly.
  - **Future risk:** Coupled releases, shared failures, and scaling the whole application can become constraints as usage and features grow.

![EcoTech: Product Goals](./assets/ecotech_product_goals.png)

![Example Monolith Structure with Everything in One Place](./assets/ecotech_monolith.jpeg)

#### Stage 2: Evolve for Growth

- **Context:** Funding, users, and team size have increased; deployments are slowing and bugs can affect the whole application.
- **New requirements:** Consumption-threshold alerts, scheduled device actions, support for two additional device types such as thermostats and solar inverters, and greater resilience to component failures.
- **Proposed evolution:** Extract ingestion and alerting into separate services, connected through a message queue for asynchronous event handling.
  - Extend ingestion for the new device types; retain and extend scheduling and device control in the core application.
  - Keep authentication and other capabilities in the monolith rather than splitting every feature into a service.
  - **Advantage:** Ingestion and alerting can be maintained and deployed independently. Asynchronous processing reduces direct availability dependencies, provided failures and queued work are handled correctly.
  - **Trade-off:** More services and a queue introduce operational overhead, harder tracing, and a need to manage retries, duplicate messages, and delayed processing.
- **Decision principle:** Make incremental changes that address current requirements. Other designs are valid if their benefits and trade-offs can be justified; a complete microservices or event-driven migration is not required.

![EcoTech: New Features](./assets/ecotech_new_features.png)

![Monolith Structure with Peeled Out Microservices](./assets/ecotech_microservices.jpeg)

### Summary: Introduction to Software Architecture

- **Monolith:** A single deployable application keeps development and operations simple, making it a useful starting point for small teams validating an idea.
- **MVC (Model–View–Controller):** Separates domain data and behavior, presentation, and input handling within an application.
- **Layered architecture:** Establishes boundaries between presentation, business logic, and data access to improve maintainability as complexity grows.
- **Event-driven architecture:** Decouples components through events and asynchronous processing, supporting integrations and independent scaling while complicating debugging and consistency.
- **Choose and combine patterns according to current needs:** They address different concerns and can coexist. Added architectural complexity should solve a concrete problem.
- **Document trade-offs and revisit decisions:** A suitable design today may need to evolve as requirements, team size, and operational demands change.

[Video: Summary of Introduction to Software Architecture](https://www.youtube.com/watch?v=04rEKcoSH3I)


## Communicating Software Architecture

### Communicating Software Architecture: Introduction

- **Effective communication makes architectural decisions usable.** Teams must understand decisions to implement and maintain the system correctly.
  - Explain the purpose of each component and the problem it solves.
  - Be clear about complexity and trade-offs.
- **Adapt the explanation to the audience.** The same system needs different levels of detail and focus.
  - **Technical teams:** Implementation details, authentication flows, error handling, database schemas, and dependencies.
    - **Online store example:** An API (Application Programming Interface) gateway leads to REST (Representational State Transfer) endpoints using Spring MVC (Model-View-Controller) and a GraphQL interface.
      - An order facade orchestrates validation, pricing, inventory, and payments.
      - Data access uses REST or gRPC (gRPC Remote Procedure Call) clients, a JPA (Jakarta Persistence API)/Hibernate repository, and an event publisher.
      - Dependencies include user, product inventory, and payment microservices, plus external payment, tax, and shipping services.
      - PostgreSQL stores data, Redis provides caching, and Kafka carries events.
  - **Business stakeholders:** Business value, user journeys, and system capabilities.
  - **Operations teams:** Operational impact, failure modes, and scaling characteristics.
    - **Online store example:** Web, mobile, administrator, and vendor interfaces connect through an API gateway.
      - Core services handle users, products, orders, inventory, carts, and search.
      - Infrastructure includes a message queue, analytics pipeline, monitoring, logging, and a CDN (Content Delivery Network).
      - Data stores include user, order, and product databases, a session cache, a search index, and image storage.
- **Choose diagrams according to the question being answered.**
  - **Sequence diagrams:** Show synchronous interactions step by step, such as a user action triggering connection checks, asset loading, and dependency calls.
    - Event-driven flows with multiple consumers can become difficult to follow in this format.
  - **Data flow or event flow diagrams:** Show how information moves asynchronously between decoupled components.
    - Example: An occupancy sensor publishes data through an event bus to multiple consumers.
  - **Solution architecture diagrams:** Show the overall system, major components, data sources and destinations, and external dependencies.
    - Useful for executive briefings and onboarding new team members.
- **Choose diagramming tools that fit the workflow.**
  - **Visual tools:** Visio suits Microsoft environments, Miro supports collaborative whiteboarding, and draw.io provides a free browser-based option.
    - Useful for quick sketches, real-time collaboration, and presentation-ready diagrams.
  - **Diagram as code:** Mermaid and D2 express diagrams as plain text and generate consistent visuals.
    - Update diagrams by editing text stored alongside code; Git history tracks architectural changes.
    - Generate documentation diagrams through CI/CD (Continuous Integration/Continuous Delivery) pipelines to keep them aligned with the system.

![Sequence Diagrams Example](./assets/sequence_diagrams.png)

![Event Flow Diagrams Example](./assets/event_flow_diagrams.png)

![System Architecture Diagrams Example](./assets/system_architecture_diagrams.png)

![Diagram for Technical Team Members](./assets/diagram_technical.jpeg)

![Diagram for Operations Teams](./assets/diagram_operations.jpeg)

### Mermaid

- **Mermaid creates diagrams from human-readable plain text.** Its syntax remains understandable without rendering.
  - Keep diagram source in Markdown documentation alongside application code.
  - Track changes in version control and review them in pull requests.
  - Embedded source avoids separate binary diagram files, missing originals, and broken links to exported diagrams.
- **Each diagram type has its own syntax with consistent patterns.**
  - **Flowcharts:** `A --> B` connects two nodes.
  - **Sequence diagrams:** `Alice->>Bob: Hello` sends a labeled message.
  - **Class diagrams:** `Vehicle <|-- Car` indicates that `Car` inherits from `Vehicle`.
- **Use a text editor or IDE (Integrated Development Environment) to write diagrams.** A browser or editor plugin is optional for previewing them.
  - The [Mermaid Live Editor](https://mermaid.live/) provides live previews while editing.
  - Embed diagrams in fenced `mermaid` code blocks for supported Markdown renderers, including GitHub, GitLab, Notion, and documentation sites.
  - IDEs such as Visual Studio Code may need an extension; Markdown support alone does not guarantee Mermaid rendering.
  - Rendered diagrams can use SVG (Scalable Vector Graphics).
- **Mermaid prioritizes simplicity and Markdown integration over visual polish.** Try it alongside the next diagramming tool to compare their fit for your workflow.
- **Example: Remotely change an HVAC (Heating, Ventilation, and Air Conditioning) system's temperature.**
  - `flowchart LR` sets a left-to-right layout; square brackets define actions, braces define decisions, and labeled arrows distinguish outcomes.
  - The diagram below shows validation, authorization, availability checks, command execution, and the final user message.

![Mermaid Basics](./assets/mermaid_basics.png)

```mermaid
flowchart LR
    Request[User requests a temperature change] --> Range{Temperature in valid range?}
    Range -->|Yes| Auth{User authorized?}
    Range -->|No| Invalid[Invalid temperature error]
    Auth -->|Yes| Online{Device online?}
    Auth -->|No| Denied[Authorization error]
    Online -->|Yes| Command[Issue temperature command]
    Online -->|No| Offline[Device offline error]
    Command --> Success[Confirmation message]
    Invalid --> Display[Display result to user]
    Denied --> Display
    Offline --> Display
    Success --> Display
```

### D2: Declarative Diagramming

- **D2 (Declarative Diagramming) creates diagrams from text, emphasizing expressiveness and visual polish.**
  - Suitable for publication-quality architecture documentation and executive presentations.
  - Source files remain version controlled alongside code.
  - Offers more styling control than simpler tools, with a steeper learning curve; start with boxes and arrows and refine them incrementally.
- **Use a text editor and the standalone D2 command-line tool.** See the [installation guide](https://d2lang.com/tour/install/) for platform-specific instructions.
  - Installation options include Homebrew on macOS, the shell installer on Linux, Scoop on Windows, and building from source with Go.
  - Verify installation with `d2 --version`.
  - Save source as `diagram.d2` and render it to SVG (Scalable Vector Graphics), PNG (Portable Network Graphics), or PDF (Portable Document Format).
  - Use `--watch` to regenerate diagrams as source changes.
  - Integrate rendering into CI/CD (Continuous Integration/Continuous Delivery) pipelines and static documentation sites.
- **Describe structure and appearance declaratively.**
  - Connections use `frontend -> backend`; add text after a colon to label components or interactions.
  - Curly braces group related components into nested containers.
  - Properties control shapes, fill and stroke colors, fonts, icons, and themes.
  - Images can come from remote HTTP (Hypertext Transfer Protocol) URLs or local files, including SVG assets mixed with built-in shapes.
  - Grids arrange components into rows or columns, with placement inferred from the declared structure and constraints.
- **Select a layout engine with `--layout`.** Available features depend on the engine.
  - **Dagre:** Free, default engine for directed, hierarchical layouts.
  - **ELK:** Free alternative for directed graph layouts.
  - **TALA:** Proprietary Terrastruct engine installed separately, designed for software architecture diagrams.
    - Supports explicit `top` and `left` coordinates to fix object positions while arranging other elements around them.
- **Example: An API (Application Programming Interface) gateway routes requests to backend services.** The examples below show labeled connections and component styling in D2 and Mermaid.

![D2 Syntax Basics](./assets/d2_syntax_basics.png)

![D2 Example](./assets/d2_example.png)

![D2 Rendering](./assets/d2_rendering.png)

![D2 Example 2](./assets/d2_example_2.png)

Installation alternatives; choose the command for your environment:

```sh
# macOS with Homebrew
brew install d2
# Linux with the shell installer
curl -fsSL https://d2lang.com/install.sh | sh -s --
# Windows with Scoop
scoop install d2
# From source (requires Go)
go install github.com/d2lang/d2@latest
```

Save this D2 example as `diagram.d2`:

```d2
direction: right
client: Client
gateway: API Gateway {
  shape: hexagon
  style.fill: "#dbeafe"
  style.stroke: "#2563eb"
}
services: Backend services {
  users: User Service
  orders: Order Service
}
client -> gateway: Request
gateway -> services.users: User requests
gateway -> services.orders: Order requests
```

```sh
d2 --version
d2 diagram.d2 diagram.svg
d2 diagram.d2 diagram.png
d2 diagram.d2 diagram.pdf
d2 --layout elk diagram.d2 diagram.svg
d2 --watch diagram.d2 diagram.svg
```

Equivalent Mermaid example for Markdown rendering:

```mermaid
flowchart LR
    Client[Client] -->|Request| Gateway{{API Gateway}}
    subgraph Services[Backend services]
        Users[User Service]
        Orders[Order Service]
    end
    Gateway -->|User requests| Users
    Gateway -->|Order requests| Orders
    style Gateway fill:#dbeafe,stroke:#2563eb
```

### Extra: Excalidraw

- **Excalidraw is a visual whiteboard for sketching diagrams with a hand-drawn appearance.** Use it for architecture discussions, component overviews, and early design ideas.
- **Install the VS Code (Visual Studio Code) extension.**
  - Open Extensions with `Ctrl+Shift+X`, search for **Excalidraw**, and install the extension with identifier `pomdtr.excalidraw-editor` ([Marketplace listing](https://marketplace.visualstudio.com/items?itemName=pomdtr.excalidraw-editor)).
- **Create a drawing inside the repository.**
  - In Explorer, create an empty file such as `assets/order-flow.excalidraw` and open it.
  - The extension opens an interactive canvas; if another editor opens, right-click the file and use **Open With...** to select Excalidraw.
  - Use rectangles for services, diamonds for decisions, arrows for interactions, and text for labels.
  - Example: Draw `Client --> API Gateway --> Order Service`, then connect the order service to a database.
  - Select elements to adjust colors, borders, and text; group related components to keep the diagram readable.
  - Save with `Ctrl+S` and commit the drawing with the documentation it explains.
- **Choose a format according to how the drawing will be used.**
  - `.excalidraw` is the native file format and stores editable scene data as JSON (JavaScript Object Notation).
  - For a straightforward workflow, keep this source file and use the canvas export menu to export a separate `.svg` or `.png` image for documentation.
  - After changing the source drawing, export the image again and commit both files.
  - Alternatively, the VS Code extension supports `.excalidraw.svg` and `.excalidraw.png`: images with embedded scene data that remain editable, combining source and documentation image in one file.
  - Prefer SVG (Scalable Vector Graphics) for sharp diagrams at different sizes; use PNG (Portable Network Graphics) when a raster image is needed.
  - The editor toolbar lets you switch between the canvas and the underlying text or image.
  - Arbitrary SVG or PNG images do not become editable Excalidraw scenes simply by renaming them; they need embedded scene data.
- **Embed the exported image in Markdown using a relative path.** The example below assumes the drawing is in `assets` beside the README.

```markdown
![Order request flow](./assets/order-flow.svg)
```

Extension reference: [Excalidraw for VS Code](https://github.com/excalidraw/excalidraw-vscode).

### Communicating Sequences

- **Sequence diagrams show behavior unfolding over time:** who interacts, in what order, and with which messages.
  - Vertical lifelines represent participants; horizontal arrows represent interactions.
  - Time progresses from top to bottom, revealing the order of operations.
- **Use them to explain request-response behavior, especially when components wait for replies before continuing.**
  - **API (Application Programming Interface) flows:** Trace authentication, validation, business logic, and data persistence.
  - **User journeys:** Follow a user action across components, such as a button click loading a video from the browser through backend systems to a device and back.
  - **Error handling:** Document authentication failures, invalid inputs, and timeouts alongside the successful path.
  - For asynchronous, event-driven architectures, data flow or event flow diagrams often communicate the overall behavior more clearly.
- **Keep diagrams focused and readable.**
  - Show architecturally significant interactions across component boundaries rather than every method call.
  - Use clear, consistent participant names, such as `User Service` instead of `US` or `Service 1`.
  - Annotate timing constraints, including timeouts, to explain behavior under load.
  - Group related steps with frames or notes; Mermaid's `alt` / `else` blocks express alternative outcomes.
- **Mermaid and D2 both support sequence diagrams.**
  - **Mermaid example below:** A user controls an HVAC (Heating, Ventilation, and Air Conditioning) device through a gateway and central server.
    - JWT means JSON Web Token; HTTP means Hypertext Transfer Protocol.
    - The success response confirms that the temperature change was initiated, rather than that the room reached the requested temperature.
    - `participant ... as ...` defines readable labels; `->>` shows calls, `-->>` shows replies, and `CS->>CS` represents internal validation.
  - **D2 example image:** A mobile app requests a profile through a gateway; an authentication service validates the token against user data and permissions before profile retrieval through a profile service and database. Responses return toward the app.

![When to Use Sequence Diagrams](./assets/sequence_diagrams_when.png)

![Sequence Diagram in Mermaid 1](./assets/sequence_mermaird_1.png)

![Sequence Diagram in Mermaid 2](./assets/sequence_mermeid_2.png)

![D2 Sequence Diagram](./assets/d2_sequence_diagram.jpeg)

Mermaid example transcribed from the two syntax images:

```mermaid
sequenceDiagram
    participant U as User Browser
    participant AG as API Gateway
    participant CS as Central Server
    participant DeviceDB as Device Database
    participant HVAC as HVAC Controller
    U->>AG: POST /api/hvac/temperature {temp: 72, room: "Conference A"}
    AG->>CS: Authenticate request with JWT token
    CS-->>AG: Authentication successful
    AG->>CS: Forward temperature change request
    CS->>DeviceDB: Query device capabilities for room
    DeviceDB-->>CS: Return device ID and temp range
    CS->>CS: Validate temperature within range
    CS->>HVAC: Send temperature command {deviceId: "hvac-001", temp: 72}
    HVAC-->>CS: Acknowledge command received
    CS-->>AG: Success response with command ID
    AG-->>U: HTTP 200: Temperature change initiated
    Note over U,HVAC: Full synchronous flow from user action to device command
```

### Sequence Diagrams: Exercise

- **Task:** Model a registered, logged-in user turning on an exterior door's magnetic lock through a web dashboard in a centralized security and HVAC (Heating, Ventilation, and Air Conditioning) system.
  - Show the synchronous request-response sequence from the user's click to the final response.
  - Prioritize clarity and accuracy; use Mermaid, D2, draw.io, or another graphical editor.
  - Deliver an image, such as PNG (Portable Network Graphics) or SVG (Scalable Vector Graphics), or a text file containing the diagram definition.
- **Required participants and responsibilities:**
  - **User's Browser:** Starts the interaction.
  - **API (Application Programming Interface) Gateway:** Provides the single entry point for client requests and forwards authentication information in a header.
  - **Central Server:** Verifies the user's session and permission to control the door before issuing a device command.
  - **Maglock Device:** Executes the command and reports its status.
- **Solution:** The diagram below shows the successful path, with session and authorization checks preceding the lock command and the resulting status returning through the server and gateway to the browser.
  - HTTP means Hypertext Transfer Protocol; `200` indicates a successful response.

![Sequence Diagram Exercise](./assets/sequence_diagram_exercise.jpeg)

Mermaid equivalent of the solution image:

```mermaid
sequenceDiagram
    participant U as User's Browser
    participant AG as API Gateway
    participant CS as Central Server
    participant M as Maglock Device
    U->>AG: POST /api/doors/exterior/lock
    AG->>CS: Forward request with auth token
    CS->>CS: Verify user session
    CS->>CS: Check authorization for door control
    CS->>M: Send LOCK command
    M->>M: Engage magnetic lock
    M-->>CS: Return status: LOCKED
    CS-->>AG: Success response with status
    AG-->>U: HTTP 200
```

### Communicating Events

- **Event flow diagrams map asynchronous data journeys:** producers publish events, and consumers process them independently, potentially at different times and speeds.
  - Emphasize loose coupling and parallel processing rather than a synchronous conversation in which each component waits for a reply.
  - Independent consumers can isolate failures so one consumer's failure need not stop the others.
- **Use event flow diagrams for:**
  - Publish-subscribe microservices, stream processing, and reactive architectures.
  - Background processing: A file upload triggers virus scanning, thumbnail generation, metadata extraction, and storage concurrently.
  - Messaging infrastructure: Show producers, brokers, topics or queues, and consumers; examples include RabbitMQ, Apache Kafka, AWS (Amazon Web Services) SNS (Simple Notification Service), and SQS (Simple Queue Service).
  - IoT (Internet of Things) networks: Trace sensor readings through ingestion, analytics, and business rules to resulting actions.
    - Example: A temperature event independently triggers HVAC (Heating, Ventilation, and Air Conditioning) adjustments, logging, alerting, and analytics.
- **Make the event relationships explicit.**
  - Label event types meaningfully and show their sources and flow direction; event direction can differ from the order of business-process steps.
  - Group related consumers and show feedback loops where a consumer publishes a new event.
  - Show communication through the event bus without implying direct calls or synchronous waits between services.
- **Common patterns:**
  - **Fan-out:** One event reaches multiple consumers, such as notification, logging, and analytics services.
    - The order example distributes events to inventory, payment, shipping, email, fulfillment, analytics, and audit services.
    - Inventory, payment, and shipping also publish events back to the stream; the diagram connects fulfillment to a customer and analytics to a warehouse system.
  - **Event sourcing:** Persist the history of state-changing events as the source of truth and derive current state by replaying them.
    - Useful for audit trails and complex business processes; an event stream alone does not establish event sourcing without an authoritative event store ([reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing)).
  - **Saga:** Coordinate a long-running business process across services through local steps and subsequent events or commands.
    - Compensating actions address completed steps when the workflow fails, helping restore business consistency ([reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga)).
  - **CQRS (Command Query Responsibility Segregation):** Separate responsibilities for state-changing commands and data-reading queries.
- **Distinguish workflow coordination from message transport.**
  - **Orchestration:** A central controller directs workflow steps and handles outcomes.
  - **Choreography:** Services react to relevant events and publish their own outcomes without a central workflow controller.
    - Useful across bounded contexts, where each domain boundary should require minimal knowledge of other services.
    - Example: The order service publishes `OrderPlaced`; inventory reacts and publishes `InventoryReserved`; shipping consumes the relevant order and inventory events.
  - A central broker can support either approach; its presence alone does not imply orchestration, despite the labels in the example images ([reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/choreography)).

![Event Flow Diagram](./assets/event_flow_diagrams_2.png)

![Fan-Out Pattern](./assets/fan_out_pattern.png)

![Event Sourcing Pattern](./assets/event_sourcing_pattern.png)

![Saga Pattern](./assets/saga_pattern.png)

![Event Choreography Pattern](./assets/event_choreography.png)

### Event Diagrams: Exercise

- **Scenario:** An occupancy sensor estimates the number of people in a room. The HVAC (Heating, Ventilation, and Air Conditioning) system uses this reading to adjust lighting and air-conditioning targets for staff comfort and records occupancy history to assess room usage.
- **Task:** Create a flowchart or data flow diagram showing the data packet's asynchronous journey from its source to storage.
  - Highlight handoffs between services; physical devices can take time to act, so avoid implying synchronous request-response calls.
  - Use any suitable tool, including draw.io, Mermaid, or D2.
- **Required components and responsibilities:**
  - **Occupancy Sensor:** Produces the original reading.
  - **Device Ingestion Service:** Receives raw device data.
  - **Event Bus:** Brokers messages and decouples services.
  - **Central Controller:** Consumes, validates, and transforms readings; applies preconfigured lighting and air-conditioning targets for the occupancy count; writes historical records.
  - **Time-Series Database:** Stores the processed data over time.
- **Solution approaches:** Choose the view that clearly communicates workflow ownership and event movement to the intended audience.
  - **Orchestration:** A central workflow controller receives inputs, coordinates processing, and uses service outputs to trigger subsequent steps.
    - It may contain business logic; coordination still happens through asynchronous events.
    - The simplified image uses temperature and humidity sensors: the HVAC Workflow Orchestrator sends data to an ML (Machine Learning) Analytics Service, receives results, controls the HVAC Controller, and receives device status.
  - **Choreography:** Workflow logic is distributed among services that react to events and publish further events, including fan-out and feedback loops.
    - The simplified image omits some sensor types to make the flow easier to trace.
    - Temperature and occupancy events feed a Climate Analyzer, which signals cooling requirements to the HVAC Controller, demand spikes to the Energy Monitor, and critical temperatures to the Alert Manager.
    - The HVAC Controller publishes status to the Building Dashboard and activation events to the Energy Monitor.
    - Weather forecasts and occupancy priority updates also feed energy monitoring; usage patterns feed a Predictive Engine, which recommends pre-cooling to the HVAC Controller.
    - Metrics update the dashboard, while alerts reach a Notification Service.
  - A broker can carry events in either style; the distinction is where workflow decisions reside, rather than whether messages pass through centralized infrastructure.
- **Check the exercise requirements against the examples.** The images illustrate broader climate-control workflows; your occupancy diagram must still show ingestion, the event bus, lighting adjustments, and historical time-series storage.

![Simplified Orchestrator Event Flow Diagram](./assets/event_diagram_exercise.jpeg)

![Choreograph-Style Event Flow Diagram](./assets/event_diagram_choreography_exercise.jpeg)

### System Architecture

- **System architecture diagrams map the technology landscape:** the major components, their responsibilities, and their relationships.
  - Provide an overview of what exists and how it fits together; sequence and event flow diagrams describe interactions and event movement in greater detail.
- **Include the architectural information relevant to the audience.**
  - **Components and services:** The system's major building blocks.
  - **Data flow and storage:** Where information lives and how it moves between systems, especially along critical business paths.
  - **External dependencies:** Third-party services, APIs (Application Programming Interfaces), and integrations.
  - **System boundaries:** Ownership and the distinction between components under your control and external systems.
  - **Technology choices:** Databases, messaging systems, and cloud services.
- **Choose the level of detail for the purpose.**
  - **Executive briefings:** Explain capabilities, business objectives, technology strategy, and investment areas.
  - **Onboarding engineers:** Provide a map of the overall landscape and where functions reside before examining individual components.
  - **Integration planning:** Show partners and internal teams available interfaces, dependencies, and integration points.
  - **Roadmaps:** Compare the current architecture with future states for migrations, evolution, and new capabilities.
  - **Compliance and security reviews:** Help auditors and security teams assess the boundaries and data dependencies described above.
- **Use visual structure to make the diagram readable.**
  - Group related components or architectural layers with boxes, colors, or swim lanes.
  - Emphasize critical user journeys and data paths to reveal important dependencies and potential bottlenecks.
  - Keep the view streamlined: include what viewers need for shared understanding without overwhelming them with implementation details.
  - Update diagrams as part of the documentation process and keep them in source control so they evolve with the system.
- **Example: The same system at two levels of detail.**
  - **Basic view:** Backend, load balancer, API, database, and storage.
  - **Advanced view:** An API gateway connects frontends and external integrations to core services, with infrastructure and data stores shown separately.
    - **Frontends:** Web store, mobile app, administrator portal, and vendor portal.
    - **External integrations:** Shipping APIs, tax service, email provider, and fraud detection.
    - **Core services:** Users, products, orders, inventory, carts, and search.
    - **Infrastructure:** Message queue, analytics pipeline, monitoring, logging, and CDN (Content Delivery Network).
    - **Data stores:** User, order, and product databases, a session cache, a search index, and image storage.

![Key Characteristics of System Architecture Diagrams](./assets/system_architecture_diagrams_key_characteristics.jpeg)

![Basic Versus Advanced Architecture Diagrams](./assets/system_architecture_basic_vs_advanced.jpeg)

### System Architecture: Exercise

- **Scenario:** External auditors need one high-level overview of the deployed security and HVAC (Heating, Ventilation, and Air Conditioning) system and its major relationships.
- **Task:** Create a solution architecture diagram, using a component view or a C4-style container view, that distinguishes client requests from asynchronous messaging.
  - Use draw.io, Mermaid, D2, or another suitable tool; keep the overview understandable without excessive technical detail.
  - **Web Dashboard:** Provides user interaction.
  - **API (Application Programming Interface) Gateway:** Supplies the single entry point for client applications.
  - **Device Ingestion Service:** Receives sensor reports.
  - **Event Bus:** Carries asynchronous messages between services.
  - **Central Control Service:** Consumes, validates, and transforms readings; adjusts lighting and air-conditioning targets using preconfigured occupancy rules; writes historical records.
  - **Data stores:** Include at least two database types, such as relational storage for user accounts and time-series storage for sensor data.
- **Suggested architecture:** Devices stream data through a site-local gateway, which aggregates readings and forwards them to ingestion for possible preprocessing and storage.
  - Time-series or analytical storage, such as Prometheus or ClickHouse in the lesson's examples, makes readings available to query services, analytics, and ML (Machine Learning) services.
  - Distinct user personas can have separate interfaces behind the API gateway.
  - External services and data sources enrich collected data and provide integration points.
- **Provided solution samples cover three complementary views.** Alternative designs are valid when they communicate the required behavior and structure clearly.
  - **Sequence:** A facilities manager changes three conference-room targets to 70°F; zone permissions and device mappings are checked, temperatures are validated against 65–75°F, commands run in parallel, and an audit record is created.
    - A separate restricted-zone attempt returns HTTP (Hypertext Transfer Protocol) `403` before device changes.
    - Controller acceptance confirms receipt of the command; it does not establish that a room has reached its target temperature.
  - **Event flow:** Sensor and weather inputs feed an event platform; real-time analytics, historical processing, and prediction operate independently.
    - Climate control, ventilation, alerts, and energy optimization publish outcomes, while dashboards receive live metrics and status updates.
  - **Architecture:** Devices, edge translation and buffering, cloud services, storage, user interfaces, and external integrations form the overall deployed landscape.
    - The sample below adds the required event bus and makes user-account access and historical storage explicit.
- **Image context:** The attached solution image depicts an online store, so use it as a grouping and layout reference rather than an HVAC-specific solution.

![System Architecture Solution](./assets/system_architecture_exercise.jpeg)

#### HVAC System Sequence Diagram

```mermaid
sequenceDiagram
    participant FM as Facilities Manager
    participant WD as Web Dashboard
    participant ZA as Zone API
    participant AS as Authorization Service
    participant ZDB as Zone Database
    participant HC as HVAC Controller
    participant AUD as Audit Service

    FM->>WD: Select zones [Conf-A, Conf-B, Conf-C] set temp to 70°F
    WD->>ZA: POST /api/zones/bulk-temperature {zones: [...], temp: 70}
    ZA->>AS: Verify user permissions for zones
    AS->>AS: Check role and zone access rights
    AS-->>ZA: Authorized for all zones

    ZA->>ZDB: Get zone configurations for [Conf-A, Conf-B, Conf-C]
    ZDB-->>ZA: Zone configs with device mappings
    ZA->>ZA: Validate temperature within range (65-75°F)

    par Conference A
        ZA->>HC: Set temperature {device: "hvac-conf-a", temp: 70}
        HC-->>ZA: Conf-A temperature command accepted
    and Conference B
        ZA->>HC: Set temperature {device: "hvac-conf-b", temp: 70}
        HC-->>ZA: Conf-B temperature command accepted
    and Conference C
        ZA->>HC: Set temperature {device: "hvac-conf-c", temp: 70}
        HC-->>ZA: Conf-C temperature command accepted
    end

    ZA->>AUD: Log bulk temperature change
    AUD-->>ZA: Audit record created
    ZA-->>WD: Success: All zones updated to 70°F
    WD-->>FM: Display confirmation with zone status

    Note over FM,AUD: Authorization failure case
    FM->>WD: Attempt to control restricted zone
    WD->>ZA: POST /api/zones/temperature {zone: "Server-Room", temp: 65}
    ZA->>AS: Verify user permissions for Server-Room
    AS-->>ZA: Access denied - insufficient privileges
    ZA-->>WD: HTTP 403: Unauthorized for zone Server-Room
    WD-->>FM: Error: Access denied for Server-Room
```

#### HVAC System Event Flow Diagram

```mermaid
graph TB
    subgraph Data Sources
        TS[Temperature Sensors]
        HS[Humidity Sensors]
        AQ[Air Quality Sensors]
        OS[Occupancy Sensors]
        WX[Weather API]
    end

    subgraph Ingestion Layer
        SDI[Sensor Data Ingestion]
    end

    subgraph Event Platform
        ESP[Event Streaming Platform]
    end

    subgraph Processing Engines
        RTA[Real-time Analytics]
        HDP[Historical Data Processor]
        MLP[ML Prediction Service]
    end

    subgraph Response Systems
        HCS[HVAC Control Service]
        VCS[Ventilation Control Service]
        AMS[Alert Management Service]
        EOS[Energy Optimization Service]
        BMD[Building Management Dashboard]
    end

    subgraph Storage
        TSDB[(Time Series Database)]
        ML_Store[(ML Model Store)]
    end

    %% Data ingestion flows
    TS --> |temp.reading| SDI
    HS --> |humidity.reading| SDI
    AQ --> |air_quality.reading| SDI
    OS --> |occupancy.detected| SDI
    WX --> |weather.updated| SDI

    SDI --> ESP

    %% Real-time processing
    ESP --> |sensor.*| RTA
    ESP --> |weather.*| RTA

    %% Historical processing
    ESP --> |sensor.*| HDP
    ESP --> |sensor.*| TSDB

    %% ML processing
    HDP --> |patterns.identified| MLP
    TSDB --> MLP
    MLP --> ML_Store

    %% Response flows
    RTA --> |climate.adjustment_needed| HCS
    RTA --> |ventilation.adjustment_needed| VCS
    RTA --> |threshold.exceeded| AMS
    RTA --> |live.metrics| BMD

    MLP --> |prediction.climate_demand| ESP
    MLP --> |prediction.energy_usage| EOS

    %% Secondary event flows
    HCS --> |hvac.adjusted| ESP
    VCS --> |ventilation.adjusted| ESP
    AMS --> |alert.triggered| ESP
    EOS --> |schedule.optimized| ESP

    %% Dashboard updates
    ESP --> |hvac.adjusted| BMD
    ESP --> |alert.triggered| BMD
    ESP --> |schedule.optimized| BMD
```

#### HVAC System Architecture Diagram

```mermaid
graph TB
    subgraph External
        WS[Weather API]
        EP[Energy Pricing]
        ES[Emergency Services]
        CORP[Corporate Systems]
    end

    subgraph Devices
        SENS[Environmental Sensors]
        SEC[Security Devices]
        HVAC[HVAC/Lighting]
        ENERGY[Energy Systems]
    end

    subgraph Edge
        GW[Edge Gateway]
        TRANS[Protocol Translation]
        BUFF[Local Buffer]
    end

    subgraph Cloud
        INGEST[Device Ingestion Service]
        BUS[Event Bus]

        subgraph Services
            API[API Gateway]
            AUTH[Auth Service]
            HVAC_SVC[Central Control Service]
            SEC_SVC[Security Service]
            ANALYTICS[Analytics/ML]
        end

        subgraph Storage
            TSDB[(Time Series DB)]
            RDB[(Relational DB)]
            CACHE[(Cache)]
        end
    end

    subgraph Apps
        OPS[Operations Dashboard]
        MOBILE[Mobile App]
        EXEC[Executive Portal]
        TENANT[Tenant Portal]
    end

    %% Device to Edge
    SENS --> GW
    SEC --> GW
    HVAC --> GW
    ENERGY --> GW

    %% Edge Processing
    GW --> TRANS
    TRANS --> BUFF
    BUFF --> INGEST

    %% External Data
    WS --> INGEST
    EP --> INGEST

    %% Data Flow to Storage
    INGEST -->|Sensor readings| BUS
    BUS -->|Readings to validate and transform| HVAC_SVC
    BUS -->|Sensor events| ANALYTICS
    HVAC_SVC -->|Control events| BUS
    BUS -->|Device commands| GW
    GW --> HVAC

    %% App Layer
    OPS --> API
    MOBILE --> API
    EXEC --> API
    TENANT --> API

    %% API routing
    API --> AUTH
    API --> HVAC_SVC
    API --> SEC_SVC
    API --> ANALYTICS

    %% Service data access
    HVAC_SVC -->|Processed sensor history| TSDB
    AUTH -->|User accounts and permissions| RDB
    SEC_SVC --> RDB
    ANALYTICS --> TSDB
    HVAC_SVC --> CACHE

    %% External integrations
    SEC_SVC --> ES
    API --> CORP

    %% Analytics outputs
    ANALYTICS --> EXEC
```

## Microservices and Modular Design Patterns

### From Systems to Services

- **Choosing between a monolith and separate services involves trade-offs.** Evaluate development speed, deployment, scaling, and operational complexity against business needs.
- **Monolith:** Packages functionality into one application deployed as a unit.
  - In the example, user authentication, product catalog, shopping cart, and payment processing share a database.
  - Supports fast development, straightforward deployment, and debugging within one system.
  - Updating payment processing requires redeploying the whole application.
  - Scaling for heavy product-search traffic also scales other functionality, such as authentication, even when it does not need extra capacity.
- **Services:** Separate specialized responsibilities so they can be deployed and scaled individually.
  - Increase the number of systems and deployments to manage; splitting one application into five services means operating five deployments.
  - Replace internal method calls across the extracted boundaries with network calls that can fail, time out, or respond slowly.
- **Selective extraction is a valid middle ground.** Keep most functionality together when it has similar needs and separate only the part that benefits from independence.
  - Example: Extract payment processing while authentication, the catalog, and the cart remain in the monolith.
- **Choose according to team size, operational capabilities, scaling needs, and tolerance for complexity.** A practical architecture that meets business requirements is more valuable than pursuing technical perfection.

![Microservices Idea Tradeoff](./assets/microservices_idea_tradeoff.png)

![Microservices Alternative](./assets/microservices_alternative.png)

### Form Systems to Services: Exercise

- **Task:** As SimpleShop's lead architect, identify the limitations of its growing e-commerce monolith and propose a service-oriented structure.
  - The original codebase handles accounts, login, and profiles; product browsing, inventory, and search; cart updates; checkout, taxes, shipping, and payments; confirmation emails and shipping notifications.
- **Problems to address:**
  - **Development speed:** Tight coupling allows small changes to break unrelated functionality, creating fear of changes and slowing feature delivery.
  - **Deployment risk:** Every update redeploys the whole application; the scenario's deployment process also requires downtime.
  - **Database contention:** User, product, and order functions compete for one shared database during peak shopping periods.
  - **Scaling inefficiency:** Extra product-catalog traffic requires scaling the whole application, wasting resources on less-busy functions.
- **Proposed solution: Five focused services, each owning its data, logic, and reasons to change.**
  - **User Service:** Accounts, authentication, and profiles.
  - **Product Service:** Catalog, inventory, and search.
  - **Cart Service:** Adding, removing, and updating cart items.
  - **Order Service:** Checkout coordination and payment processing through a payment provider.
  - **Notification Service:** Order confirmations and shipping updates.
  - An API (Application Programming Interface) gateway provides client access, and an event bus carries background messages.
- **Checkout combines two communication patterns.**
  - **Synchronous calls provide immediate answers:** The user submits an order through the gateway; the Order Service retrieves cart contents, validates inventory with the Product Service, and processes payment.
    - The frontend can make its request asynchronously to remain responsive while the backend follows this request-response flow.
  - **Asynchronous events trigger background work:** After payment, the Order Service publishes `OrderCreated`; the Product Service updates inventory counts, and the Notification Service sends a confirmation email when it consumes the event.
  - **Image variation:** The checkout image shows a separate Payment Service, whereas the five-service proposal keeps payment responsibility in the Order Service.
- **Benefits and trade-offs:** Independent boundaries let the team scale the Product Service for Black Friday or update payment handling without redeploying unrelated services.
  - Distributed coordination adds complexity; tightly connected synchronous operations may be better kept within one larger service.
  - Extract only the responsibilities whose independence justifies the added operational cost.

![Microservices Exercise](./assets/microservices_exercises.png)

![Microservices Exercise Checkout Flow](./assets/microservoces_exercise_checkout_flow.png)

[Single Responsibility Principle](http://objectmentor.com/resources/articles/srp.pdf)

### Microservices: The Good, The Bad, and The Ugly

- **The good: Independent services can support technical and organizational growth.**
  - **Deployment:** Fix and redeploy a payment service without redeploying user management or the product catalog.
  - **Scaling:** Allocate additional capacity to the services that need it.
  - **Team autonomy:** Teams own services end to end and choose technologies suited to their responsibilities.
    - Examples: Python with TensorFlow for recommendations, or Go for performance-sensitive order processing, without requiring one company-wide language or framework.
  - **Fault isolation:** Well-designed boundaries can contain a service failure so it does not bring down the whole system.
- **The bad: Distribution adds operational complexity.**
  - Network calls across service boundaries introduce latency, timeouts, and partial failures in place of local method calls.
    - Teams need monitoring, logging, distributed tracing, circuit breakers, and retries, along with the skills to operate them.
  - Debugging an unsuccessful order can require correlating behavior across user, inventory, payment, and notification services.
    - Consistent logging helps reconstruct failures that span several systems.
  - Deployment coordination and testing across services become harder; running the entire system locally can become impractical.
  - Distributed data often needs eventual-consistency patterns instead of one shared ACID (Atomicity, Consistency, Isolation, Durability) transaction across the workflow.
- **The ugly: Costs can outweigh benefits when adoption is premature or ownership is misaligned.**
  - Three developers maintaining five services may gain little independence while taking on substantial distributed-system overhead.
  - One team responsible for every service captures fewer organizational benefits than teams with clear service ownership.
  - Simple applications and organizations without sufficient operational maturity are poor candidates for unnecessary decomposition.
- **Choose based on current constraints and demonstrated needs.**
  - Evaluate whether team capacity and DevOps (Development and Operations) practices can support multiple independently operated services.
  - Look for concrete needs for the deployment, scaling, and technology autonomy described above.
  - For many startups and small teams, a well-built monolith is more practical; extract services later when the benefits justify the costs.
  - Architecture should help the business ship today rather than imitate a much larger company's anticipated needs.

![Microservices Pros and Cons](./assets/microservices_pros_cons.png)

### Exercise: Monoliths vs. Microservices

- **Scenario:** CampusEvent is a newly funded startup helping university students discover and register for campus events.
  - **Features:** Clubs and departments create, edit, and publish listings; student registrations are tracked; organizers view attendance and other metrics.
  - **Differentiator:** Recommendations based on student interests and past registrations.
  - **Future capability:** Ticket purchases for paid events.
  - **Constraints:** Three developers, limited distributed-systems operational experience, and pressure to deliver an MVP (Minimum Viable Product) quickly to validate the concept.
- **Task:** Justify both an initial monolith and microservices from the start, considering current constraints and the long-term independence of recommendations and payments.
- **Case for a monolith:**
  - The small team can collaborate closely without needing separate service ownership.
  - Local function calls simplify development, debugging through a single stack trace, and testing without distributed test environments or mocked service interactions.
  - One deployment and runtime reduce the work required to build, host, expose, connect, and observe the application.
    - The team can instrument a system it understands holistically rather than spread its knowledge across several services.
- **Case for microservices:**
  - **Recommendation Engine:** Iterate, deploy, and scale independently, reducing the impact of changes on other features.
    - Could later be offered as a standalone API (Application Programming Interface) product.
  - **Future payment or ticket-sales service:** Give new developers focused ownership without requiring them to learn the entire application.
  - On-demand compute models, such as FaaS (Function as a Service), may offer cost benefits as suitable workloads scale.
- **Solution: Start with a monolith.**
  - The unproven product needs market validation and delivery speed more urgently than the flexibility described above.
  - Service boundaries are still uncertain: recommendations, payments, and users are candidate divisions that actual usage and domain knowledge must validate.
  - Distributed infrastructure setup and ongoing operations could exceed the team's capacity and delay shipping.
  - Starting with microservices can be justified by well-understood domains, validated use cases, and strong operational expertise; those conditions are absent here.
  - Revisit the decision as the business, product, and team mature; extract services when their benefits justify the costs.

### How Do I Make My Service Micro?

- **Migrate incrementally once team capacity, operational maturity, and concrete needs justify microservices.** Keep the business running while replacing selected parts of the monolith.
- **Use the Strangler Fig pattern to extract one capability at a time.**
  - Choose isolated, well-understood functionality whose failure has limited business impact, such as notifications, report generation, or noncritical audit logging.
  - Build it as a separate service, then route the relevant requests or API (Application Programming Interface) paths to it.
  - Feature flags can control whether the new implementation receives requests.
  - Repeat as appropriate; the original system can eventually be retired if its responsibilities are fully replaced.
  - The payment-extraction image illustrates the mechanism; business-critical payments need not be the safest first candidate.
- **Size services around cohesive business capabilities rather than lines of code or technical layers.**
  - Keep related logic and its data together instead of separating API, business logic, and data access into different services.
  - Aim for high cohesion within services and low coupling between them, allowing independent deployment without coordinated releases.
  - A service should be understandable and maintainable by its team while delivering meaningful business value.
- **Use DDD (Domain-Driven Design) to find natural boundaries and divide shared data ownership.**
  - Identify bounded contexts, within which domain terms and business rules have specific meanings.
  - Illustrative ownership:
    - **User Service:** Profiles, authentication tokens, and preferences.
    - **Inventory Service:** Product information, stock levels, and supplier data.
    - **Order Service:** Order history, shipping addresses, and payment records.
  - Avoid boundaries that require extensive database queries across services.
  - Expect to refine early decisions as domain understanding improves; the image moves order history from the User database to the Order database.
  - Avoid premature fragmentation: splitting later is often easier than repairing poorly chosen boundaries.
- **Plan compatibility and rollback while old and new implementations coexist.**
  - Use a canary deployment to expose the new service to a small percentage of users, monitoring errors and performance before expanding or reverting.
  - Simple weighted load balancing can provide gradual traffic routing when a full canary setup is unavailable.
  - Example progression: 5%, 20%, 50%, then 100% of relevant traffic once behavior and capacity are satisfactory.
  - Learn from each extraction and improve operational capabilities along the way; rushing can produce a distributed system harder to manage than the original monolith.

![Monolith to Microservices](./assets/monolith_to_microservice.png)

![Monolith to Microservices Step by Step](./assets/monolith_to_microservices_step.png)

![Domain-Driven Design (DDD): Database Partitions](./assets/ddd_database_partitions.png)

![Service Boundaries](./assets/service_boundaries.png)

![Gradually Route Traffic](./assets/gradually_route_traffic.png)

Additional material:

- [Strangler Fig Pattern - Martin Fowler](https://martinfowler.com/bliki/StranglerFigApplication.html)
- [Domain Driven Design - Microsoft](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/ddd-oriented-microservice)

### Communicating Microservices

- **Microservices distribute decision-making as well as code, making human coordination essential.**
  - An authentication change that one monolith team could implement, test, and deploy may require agreement across user, order, notification, and recommendation teams.
- **Conway's Law:** System architecture tends to reflect the organization's communication structure.
  - Teams that rarely communicate risk producing services that integrate poorly.
  - One team managing many services may take coordination shortcuts that introduce tight coupling.
  - Treat organizational structure and service design as connected concerns; technical patterns cannot compensate for ineffective collaboration.
- **Adapt explanations to the audience.**
  - **Executives:** Connect architectural decisions to delivery speed, team scalability, and operational costs.
  - **Developers:** Explain service boundaries, API (Application Programming Interface) contracts, and integration patterns.
    - Record why boundaries exist so future developers can decide where new features belong, such as in a User Service or a Profile Service.
- **Maintain living documentation as the system changes.**
  - **Service maps:** Show dependencies and failure impact; the example maps the Order Service's dependencies on User, Product, Payment, and Notification services.
    - Answer questions such as what breaks if Payment fails and how user registration flows through the system.
    - Support onboarding, incident response, and capacity planning.
  - **Automatically tested API contracts:** Check that service interactions remain compatible.
  - **ADRs (Architectural Decision Records):** Preserve the reasoning behind design choices over time.
- **Use communication to assess the design.** Difficulty explaining a simple user action can signal poor service boundaries or excessive decomposition.
  - Dense dependency maps or a lengthy, multi-diagram explanation of registration are reasons to reconsider the design.
  - Share context continuously and discuss uncertain tasks together to keep decisions aligned across teams.

![Conway's Law](./assets/conways_law.png)

![Service Maps](./assets/service_maps.png)

Further reading: [Conway's Law](https://martinfowler.com/bliki/ConwaysLaw.html)

### Exercise: Moving to Microservices

- **Scenario:** QuickBite, a fast-casual restaurant chain, runs a legacy monolith covering menu management, cashier and kiosk orders, kitchen displays, loyalty points and discounts, receipts, and credit-card payments.
  - Even a menu-price change requires full redeployment, creating risk and downtime during busy lunch periods.
  - Planned capabilities include mobile online ordering and a personalized loyalty program.
- **Task:** Design a phased migration that preserves existing functionality.
  - Choose the first extraction based on high value, low risk, and minimal dependencies.
  - Explain how the monolith retrieves current menu items and prices during the transition.
  - Propose at least three eventual services, defining each bounded context, responsibilities, and exclusively owned data.
- **Solution: Extract Menu Service first.**
  - Its responsibility and consumers are clear, complexity is relatively low, and routine restaurant use mainly reads its data.
  - It avoids starting with payment processing, whose failure could stop business operations.
  - Store menu items and prices in a separate, service-owned database so price changes become data updates rather than application redeployments.
  - Use the extraction to validate migration patterns and demonstrate business value before tackling more complex functions.
- **Apply the Strangler Fig pattern:** Replace monolith capabilities incrementally while keeping familiar interfaces available to existing callers.
  - Adapt the monolith's existing menu interface to delegate requests to the new service behind the scenes.
  - Other monolith components continue using that interface while receiving the latest menu data from the service.
- **Candidate service boundaries:**
  - **Menu Service:** Creates, updates, and displays menu items and prices, owning the menu database described above.
  - **Order Service:** Handles cashier and kiosk order creation; reuse suitable existing code and interfaces to preserve the user experience.
  - **Kitchen Service:** Coordinates preparation and kitchen displays by subscribing to order events.
  - **Loyalty Service:** Tracks points and applies discounts, primarily reacting to order events; some features may require additional interactions.
  - **Payment/Receipt Service:** Processes credit-card payments and generates receipts; reliability is critical to continued sales.
- **Add mobile ordering as a new service after validating the approach, potentially as the second or third extraction.**
  - Reuse the migration interfaces and patterns rather than adding this capability to the monolith being replaced.
  - The final diagram combines an Order Service, an event bus, kitchen and menu services, mobile ordering, and payment processing.

![QuickByte Problem](./assets/quickbyte_problem.png)

![QuickByte Services](./assets/quickbyte_services.png)

![QuickByte Microservices](./assets/quickbyte_microservices.png)

### Microservice Patterns: Resilience

- **Design for partial failure:** Dependencies can fail or slow down, so contain problems and preserve useful functionality rather than allowing cascading outages.
- **Circuit breaker:** Stop repeatedly calling a failing dependency, such as a payment service returning errors or timing out.
  - **Closed:** Allow calls and track failures; crossing the failure threshold opens the circuit.
  - **Open:** Fail fast rather than consuming resources while waiting; use a fallback when appropriate.
  - **Half-open:** After a cooldown, allow limited test calls; recovery closes the circuit, while further failures reopen it.
    - The image labels this state "Limited Closed."
- **Bulkhead:** Isolate resource pools or budgets for different operations so one workload cannot exhaust capacity needed by another.
  - Separate thread pools, connection pools, and memory allocations where isolation is needed.
  - Example: Slow report generation should not block critical authentication requests by consuming all shared resources.
- **Timeouts:** Limit waiting so stalled requests do not hold resources indefinitely.
  - Too short rejects legitimate slow responses; too long allows slow dependencies to degrade the wider system.
- **Retries:** Recover from transient failures without overwhelming a struggling service.
  - Too many attempts amplify load; too few abandon recoverable operations prematurely.
  - **Exponential backoff:** Increase the delay between successive attempts.
  - **Jitter:** Randomize those delays to spread retries over time, avoiding synchronized load spikes known as the thundering herd problem.
- **Meaningful health checks:** Assess whether a service can perform its role, beyond whether its web server returns an "OK" response.
  - Check database connectivity, dependency reachability, and queue backlogs.
  - Distinguish healthy, degraded-but-functional, and unavailable states; orchestration systems can route traffic away from instances unable to serve requests.
  - SRE (Site Reliability Engineering) practices and SLOs (Service Level Objectives) help assess service quality beyond a binary health status.
- **Graceful degradation:** Coordinate engineering and user-experience decisions so dependency failures reduce capabilities without breaking the whole experience.
  - Use cached data, defaults, or reduced feature sets when appropriate.
  - Replace unavailable personalized recommendations with popular products.
  - Omit slow reviews from product listings while retaining them on detail pages.

![Circuit Breaker Pattern](./assets/circuit_breaker_pattern.png)

![Bulkhead Pattern](./assets/bulkhead_pattern.png)

![Retry Patterns](./assets/retry_patterns.png)

![Health Checks](./assets/health_checks.png)

Additional material:

- [Circuit Breaker Pattern](https://martinfowler.com/bliki/CircuitBreaker.html)
- [Site Reliability Engineering (or SRE)](https://sre.google/sre-book/introduction/)
- [SLOs](https://sre.google/sre-book/service-level-objectives/)

### Microservice Patterns: Consistency

- **Separate databases turn cross-service updates into a coordination problem.** A monolith can update related records, such as profiles and order history, within one database transaction; independently owned stores do not share that transaction automatically.
  - **ACID (Atomicity, Consistency, Isolation, Durability):** Transaction guarantees still apply within individual services; distributed transactions can extend coordination across stores at additional performance and complexity cost.
  - **BASE (Basically Available, Soft State, Eventual Consistency):** An alternative approach allows temporary differences while updates propagate.
    - Convergence requires reliable propagation and recovery logic; inconsistent data does not repair itself automatically.
    - Use idempotent operations so retries do not repeat business effects, and account for processing delays.
  - **CAP (Consistency, Availability, Partition Tolerance):** During a network partition, a distributed system cannot guarantee both linearizable consistency and availability for every request; this does not mean all microservices must abandon strong consistency.
- **Saga:** Replace one cross-service transaction with a sequence of local transactions and compensating actions for completed steps when later work fails.
  - Example: Reserve inventory, charge the credit card, then create a shipping record.
    - If payment fails, release the inventory reservation.
    - If shipping setup fails after payment, refund the charge and release inventory.
  - Compensation restores an acceptable business outcome; it may require multiple actions rather than literally reversing each change.
- **Event sourcing:** Store the sequence of state-changing events as the source of truth and reconstruct state by replaying them.
  - Example for order `1001`: `OrderPlaced`, `PaymentProcessed`, `ItemsShipped`, then `OrderDelivered` yields the current status `Delivered`.
  - Provides an audit trail and supports reconstructing historical states from the recorded events.
  - Requires event-centered state handling and managed event storage and delivery.
- **CQRS (Command Query Responsibility Segregation):** Separate models for state-changing commands and data-reading queries so each can be optimized independently.
  - Writes may require strong consistency, while read views may tolerate staleness for higher throughput.
  - Models can use different representations and scale independently; separate databases are optional ([CQRS reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs)).
  - Social-media example: Posting writes to a transaction-optimized database; profile views read from a query-optimized replica that may lag by seconds.
- **Choose consistency guarantees according to business requirements.**
  - **User preferences:** Often tolerate delayed propagation.
  - **Shopping carts:** An item may become unavailable before checkout; revalidate stock there rather than locking inventory whenever someone adds it to a cart.
  - **Permissions:** AWS (Amazon Web Services) IAM (Identity and Access Management) changes can take time to become visible; clients must account for propagation delays ([AWS reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot.html)).
  - **Financial transactions:** Need strong correctness guarantees; represent pending transfer steps explicitly rather than assuming money can safely disappear or be duplicated temporarily.
  - **Safety-critical operations:** Need consistency and response-time guarantees appropriate to their safety requirements.
  - Design user interactions to tolerate delay where acceptable and reserve stronger coordination for invariants that require it.

![Data Consistency](./assets/data_consistency.png)

![ACID vs BASE](./assets/acid_vs_base.png)

![Saga Pattern: Idea](./assets/saga_pattern_idea.png)

![Saga Pattern: Example](./assets/saga_pattern_example.png)

![Event Sourcing: Example](./assets/event_sourcing_example.png)

![Event Sourcing: Advantages and Requirements](./assets/event_sourcing_advantages.png)

![CQRS Concept](./assets/cqrs_concept.png)

![CQRS Example: Social Media](./assets/cqrs_example_social_media.png)

Additional material:

- [Event Sourcing Pattern - Martin Fowler](https://martinfowler.com/eaaDev/EventSourcing.html)
- [CQRS Pattern - Martin Fowler](https://martinfowler.com/bliki/CQRS.html)
- [ACID Principles](https://www.databricks.com/glossary/acid-transactions)
- [BASE Principles](https://devonblog.com/software-development/base-principles/)
- [CAP Theorem](https://robertgreiner.com/cap-theorem-revisited/)

### Microservice Patterns: Performance

- **Service boundaries add network latency.** Local method calls become remote calls, and one database query may become several API (Application Programming Interface) requests; the overhead accumulates across a page's dependencies.
  - Use performance monitoring and distributed tracing to identify bottlenecks and frequently executed paths before optimizing.
- **Caching reuses sufficiently fresh results to avoid repeated database, network, or file-system work.** Choose placement and retention according to access patterns and acceptable staleness.
  - **Layers:** CDN (Content Delivery Network) for static content, API gateway for reusable responses, service caches for expensive computations, and database caches for data access; Redis is one distributed-cache option.
  - **Examples:** Infrequently changed profiles can tolerate longer retention; inventory needs shorter retention or additional validation; recommendations can refresh in the background before users request them.
  - **Freshness strategies:** TTL (Time To Live), event-driven invalidation, and write-through updates.
    - Profile changes may require invalidating copies across services; insufficient invalidation shows stale data, while excessive invalidation removes the performance benefit.
- **Optimize database access and ownership.**
  - **Connection pooling:** Reuse connections and control connection overhead.
  - **Read replicas:** Offload read-heavy traffic from the primary database, reserving more capacity for writes.
  - **Sharding:** Distribute data and load across partitions at the cost of more complex queries.
  - Per-service storage allows specialized choices but complicates cross-service joins and consistency.
  - Sharing a database can be an initial trade-off for tightly related access patterns, though it couples services; split storage when independent ownership or scaling justifies the cost.
- **Move suitable downstream work off the synchronous response path using queues or event streams.**
  - Example: An order triggers inventory updates, confirmation emails, and analytics concurrently, allowing an earlier response to the user.
  - Reflect eventual consistency in the interface: order confirmation may appear before inventory changes finish propagating.
- **Load balancing distributes requests among replicas; equal request counts do not guarantee equal work.**
  - Consider traffic origins, replica and load-balancer locations, database proximity, current load, request cost, session affinity, and service health.
  - Service discovery identifies available instances; routing and health checks steer requests away from unhealthy ones.
  - Autoscaling adjusts capacity to demand, supported by monitoring and automated deployment pipelines.
  - Canary rollouts offer controlled exposure to new versions but require operational setup.
- **Gateway aggregation reduces client round trips.** A gateway can call several backend services and combine results into one response for mobile, browser, or service clients.
  - Example: Replace five mobile API calls with one screen-specific response, reducing network round trips and potentially battery usage.
  - **Rate limiting:** Protect backend capacity using policies appropriate to user tiers and request types.
    - Premium users may receive higher limits; critical emergency operations may receive explicit exceptions.
- **Balance acceptable latency against the benefits of decomposition.** Network topology, data locality, and asynchronous processing require deliberate design; some performance cost may be acceptable for team autonomy, independent deployment, and scaling.

![Microservices Latency](./assets/microservices_latency.png)

![Caching](./assets/caching.png)

![Cache Layers](./assets/cache_layers.png)

![Database Optimization](./assets/database_optimization.png)

![Asynchronous Communication](./assets/asynchronous_communication.png)

![Load Balancing](./assets/load_balancing.png)

![Modern Service Discovery](./assets/modern_service_discovery.png)

![API Gateway](./assets/api_gateway.png)

![API Gateway Rate Limiting](./assets/api_gateway_rate_limiting.png)

Further reading: [Service Discovery](https://developer.hashicorp.com/consul/docs/use-case/service-discovery)

### Microservice Patterns: Exercise

- **Scenario:** FlyRight is a growing flight-booking platform whose services communicate primarily through an API (Application Programming Interface) gateway.
  - **User Service:** Accounts and authentication.
  - **Search Service:** Flight availability and prices from external airline APIs.
  - **Booking Service:** Seat reservations.
  - **Payment Service:** Credit-card processing through a third-party payment gateway.
  - **Notification Service:** Booking confirmations by email and SMS (Short Message Service).
- **Resilience task:** Propose at least two patterns that prevent a slow, partially unavailable Payment Service from exhausting Booking Service resources and causing cascading failures.
  - **Circuit breaker:** Track failed or timed-out payment calls and open the circuit when a configured threshold is exceeded, such as a 50% failure rate.
    - Fail new calls immediately while open; after a cooldown, permit limited probes to check recovery.
  - **Bulkhead:** Bound concurrent payment calls with an isolated connection or execution pool; reject excess work promptly so other operations retain capacity.
  - **Timeout:** Limit how long a booking request waits, using a deadline appropriate to the operation rather than an overly permissive default.
    - A timeout ends the caller's wait; it does not prove that the payment provider failed to process the charge.
- **Performance task:** Reduce search latency when traffic peaks and external airline responses are slow.
  - **Caching:** Reuse popular query results from a key-value store such as Redis or Valkey to reduce repeated upstream requests, load, and potential API charges.
    - Configure expiration to bound staleness and an eviction policy such as LRU (Least Recently Used) to manage capacity; tune both to query characteristics.
  - **Prefetching:** Fetch likely searches in the background and populate the cache before users request them.
- **Consistency task:** Coordinate seat reservation, payment, and confirmation, including the case where payment succeeds but notification fails.
  - **Saga:** A booking orchestrator coordinates local steps and compensating actions while services retain ownership of their data.
    - Booking reserves a seat and marks the reservation pending.
    - Payment processes the charge and communicates success or failure to Booking and Notification.
    - On success, Booking finalizes the reservation and Notification sends confirmation, optionally recording delivery status.
    - On payment failure, Booking releases the reservation through compensation; Notification may send a failure message or do nothing, depending on requirements.
  - **Notification failure after successful payment:** The booking can be confirmed while delivery remains pending; track and retry notification rather than automatically undoing a valid paid booking.
    - Compensation should follow business rules; if cancellation is required, explicitly coordinate seat release and any refund.
  - Keep responsibilities and state changes clearly bounded to avoid unexpected updates and extensive database queries across services.

![Microservices Example: Resilience Measures](./assets/microservices_exercise_resilience_measures.png)

![Microservices Example: Performance Measures](./assets/microservices_exercise_performance_measures.png)

![Microservices Example: Consistency Measures](./assets/microservices_exercise_consistency_measures_saga.png)

## Cloud-Native Architectural Patterns

### Cloud-Native Fundamentals

- **Cloud-native architecture deliberately uses cloud capabilities:** elastic scalability, distributed compute, storage and networking, managed services, and consumption-based pricing.
  - Splitting an application into microservices, using containers, or moving it to cloud virtual machines does not establish these design qualities by itself.
  - Microservices can also run on premises when the team has the technical capacity and accepts the operational risks.
- **Treat infrastructure as ephemeral and failures as expected.** Replaceable server instances can come and go while the application continues operating.
- **Avoid the distributed monolith:** Separately deployed services remain tightly coupled, such as a synchronous chain `A → B → C → D` whose entire request depends on every link.
  - A slow or failed dependency can disrupt the whole request, adding network latency, partial failures, and distributed debugging to the original coupling.
  - Aim for services that scale independently, degrade gracefully, and evolve without coordinated releases.
- **Combine complementary practices to support those goals.**
  - **Event-driven architecture:** Loosely couple services through events where appropriate.
  - **Twelve-Factor principles:** Guide application design and operation in cloud environments.
  - **Cloud-native patterns:** Address resilience, scaling, and cost efficiency using the platform's capabilities.
  - Microservices provide component boundaries; these practices help the resulting system operate effectively on distributed infrastructure.

### Events in the Cloud

- **Understand delivery guarantees before choosing messaging infrastructure.**
  - **At-most-once:** A message is delivered once or not at all; suitable for logs or metrics only when loss is acceptable.
  - **At-least-once:** Delivery may repeat, so consumers must tolerate duplicates; retention, retry, and failure-handling policies still matter.
  - **Exactly-once:** Guarantees have a defined scope and conditions; broker deduplication does not automatically ensure a business side effect occurs exactly once.
- **Make event handlers idempotent:** Reprocessing the same event must have the same business effect as processing it once, accommodating retries, delays, and duplicate delivery.
  - Check whether the intended change already exists before applying it.
  - Compare versions or timestamps to reject stale updates where appropriate.
  - Record processed message identifiers in an event or transaction log and ignore repeats.
  - Generate deterministic output keys or hashes so repeats target the same result.
  - Coordinate checks and writes atomically where needed to avoid concurrent duplicates bypassing the check.
- **Match the managed service to its messaging role.**
  - **Queues:** Distribute background jobs among workers that claim and process messages.
  - **Publish-subscribe:** Fan out one published event to multiple interested subscribers, similar to the observer pattern.
  - **Event routing or buses:** Filter, optionally transform, and forward events according to rules or content; their primary role is routing rather than permanent historical storage.
  - **Streams:** Ingest continuous, high-throughput analytics, telemetry, or IoT (Internet of Things) data; retained events can be replayed within the retention window.
  - **Event processing:** Runs the computation triggered by a message; communication infrastructure transports events while functions or processing jobs act on them.
- **AWS (Amazon Web Services) examples:**
  - **SNS (Simple Notification Service):** Publish-subscribe fan-out, such as distributing `OrderPlaced` to billing, shipping, and analytics.
  - **SQS (Simple Queue Service):** Queue-based work distribution for asynchronous tasks.
  - **EventBridge:** Event routing between producers and targets.
  - **Kinesis Data Streams:** Continuous data-stream ingestion and consumption.
  - **DLQ (Dead-Letter Queue):** Configure a redrive policy to isolate repeatedly unsuccessful messages after a receive-attempt threshold.
    - Inspect failures and configure alerts or remediation; a DLQ provides visibility only when it is monitored ([SQS reference](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)).
- **Azure examples:** Event Grid and Event Hubs support at-least-once delivery, but serve different workloads ([comparison](https://learn.microsoft.com/en-us/azure/service-bus-messaging/compare-messaging-services)).
  - **Service Bus:** Brokered messaging through queues and publish-subscribe topics.
  - **Event Grid:** Publish-subscribe routing for discrete events, such as a file upload, delivered to handlers such as Azure Functions.
  - **Event Hubs:** High-throughput stream ingestion feeding processing pipelines and analytics jobs.
- **GCP (Google Cloud Platform) examples:**
  - **Pub/Sub:** Publish-subscribe messaging that decouples event producers from subscribers.
  - **Cloud Tasks:** Queue-based delivery of work to a specified handler, with control over execution timing ([comparison](https://docs.cloud.google.com/pubsub/docs/choosing-pubsub-or-cloud-tasks)).
  - **Dataflow:** Managed batch and streaming data processing; this is a computation service rather than a message broker ([reference](https://cloud.google.com/products/dataflow)).
- **Serverless event processing:** AWS Lambda, Azure Functions, and Google Cloud Run functions run code on demand and scale within platform limits.
  - Google's offering was formerly called Cloud Functions ([reference](https://docs.cloud.google.com/run/docs/functions/comparison)).
  - Consumption billing can reduce idle-capacity costs, especially for intermittent workloads; costs depend on execution duration, resources, requests, and associated services.
    - The lesson's comparison of 1 million events costing $15–$20 versus a $500 virtual machine is illustrative, not a general pricing guarantee.
  - Cold starts add initialization latency that varies by runtime and configuration; the lesson's 1–5 seconds is an example rather than a universal range.
  - Warm capacity or provisioned concurrency can reduce startup delays for latency-sensitive workloads, at additional cost ([Lambda pricing](https://aws.amazon.com/lambda/pricing/)).
- **Account for cloud-scale constraints and observability.**
  - Cross-region propagation supports disaster recovery but adds transfer costs, latency, and consistency challenges.
  - Design around message-size, retention, execution-duration, and scaling limits; higher limits may require different configurations, tiers, or architectures.
  - Instrument event paths with distributed tracing and correlation identifiers to follow work across services.
    - Examples include AWS X-Ray, Azure Application Insights, and Google Cloud Trace; useful traces require instrumentation across participating components.

![Amazon SNS and SQS: Publish/Subscribe and Queues](./assets/amazon_sns_sqs_pupsub_queues.png)

![Dead Letter Queue = DLQ](./assets/dead_letter_queue_dlq.png)

![Azure Events](./assets/azure_events.png)

Further reading:

- [AWS EventBridge](https://aws.amazon.com/eventbridge/)
- [AWS SQS](https://aws.amazon.com/sqs/)
- [AWS SNS](https://aws.amazon.com/sns/)
- [Azure Event Service Comparison](https://learn.microsoft.com/en-us/azure/service-bus-messaging/compare-messaging-services)
- [Google Pub/Sub](https://cloud.google.com/pubsub/docs/overview)
- [Google Cloud Tasks](https://cloud.google.com/tasks/docs/dual-overview)
- [Google Dataflow](https://cloud.google.com/dataflow/docs/overview)

### The 12 Factors

The Twelve-Factor App methodology guides portable, scalable applications and repeatable cloud operations. Its principles support continuous delivery and recovery; they do not guarantee these outcomes automatically.

#### 1. Codebase

- Track one application codebase in version control, such as Git, and use it as the source for multiple deployments, including development, testing, and production.

![12 Factors: Factor 1](./assets/12_factors_factor_01.png)

#### 2. Dependencies

- Explicitly declare and isolate dependencies rather than relying on implicitly installed system packages or external tools.
  - Use ecosystem tooling and manifests, such as RubyGems for Ruby or pip with a maintained `requirements.txt` for Python.

![12 Factors: Factor 2](./assets/12_factors_factor_02.png)

#### 3. Config

- Supply deployment-specific configuration through environment variables, including database connection details, API (Application Programming Interface) keys, and feature flags.
  - Hard-coded values or configuration files baked into a container image require rebuilding when those values change.
  - Reuse the same build across environments; CI/CD (Continuous Integration/Continuous Delivery) supplies each deployment's configuration.
  - Changing an environment variable may require a new release and process restart, but not a code rebuild.

![12 Factors: Factor 3](./assets/12_factors_factor_03.png)

#### 4. Backing Services

- Treat databases, message queues, caches, and email services as attached resources identified through configuration.
  - Examples include PostgreSQL, RabbitMQ, and Redis; the application should not depend on whether a compatible resource is locally or externally managed.
  - Failover or replacement can use updated connection details without code changes when interfaces and semantics remain compatible.
  - Switching technologies, such as PostgreSQL to MySQL or RabbitMQ to SQS (Simple Queue Service), may still require adapters or application changes ([official explanation](https://12factor.net/backing-services)).

![12 Factors: Factor 4](./assets/12_factors_factor_04.png)

#### 5. Build, Release, Run

- Separate three stages: build executable artifacts and dependencies, combine the build with configuration to create a release, then run that release.
  - Keep deployed code and releases immutable; changes go through the build and release process rather than editing a running application ([official explanation](https://12factor.net/build-release-run)).

![12 Factors: Factor 5](./assets/12_factors_factor_05.png)

#### 6. Processes

- Run the application as stateless processes, keeping persistent data and sessions in backing services rather than process memory or local disk.
  - Local files, such as those in `/tmp`, may be used for disposable temporary work.
  - Do not assume successive requests reach the same instance; replaceable instances support load balancing and horizontal scaling without losing user data.
  - Autoscaling can use CPU (Central Processing Unit) or memory utilization as signals.

![12 Factors: Factor 6](./assets/12_factors_factor_06.png)

#### 7. Port Binding

- Export the application's service by listening on a port, with its server included as a declared dependency.
  - Example: A Python application served by Uvicorn, rather than relying on application code embedded in an external web-server installation, as with Apache's mod_php model.

![12 Factors: Factor 7](./assets/12_factors_factor_07.png)

#### 8. Concurrency

- Scale independently by process type, such as web request handlers and background data-processing workers.
  - This avoids forcing unrelated workloads to scale together; threads or other concurrency techniques inside each process remain implementation choices.

![12 Factors: Factor 8](./assets/12_factors_factor_08.png)

#### 9. Disposability

- Start quickly and shut down gracefully to support scaling, deployments, host maintenance, and interruptible-instance termination.
  - On `SIGTERM` (termination signal), finish or safely hand off active work, close connections, and exit within the platform's shutdown window.
  - The lesson's 30-second notice is illustrative; actual deadlines vary, and abrupt failures must also be considered.

![12 Factors: Factor 9](./assets/12_factors_factor_09.png)

#### 10. Dev/Prod Parity

- Keep development, staging, and production as similar as practical, including services, runtime architecture, and database schemas.
  - Data volume is harder to reproduce: reindexing at 100 times the development dataset may expose production-only problems.
  - Reducing differences still improves debugging even when exact parity is impractical.

![12 Factors: Factor 10](./assets/12_factors_factor_10.png)

#### 11. Logs

- Emit logs as event streams to standard output (`stdout`); let the execution environment collect, aggregate, store, and rotate them.
  - Central platforms such as CloudWatch, Datadog, or ELK (Elasticsearch, Logstash, Kibana) support querying and alerts.
  - Structured JSON (JavaScript Object Notation) logs and correlation identifiers help follow requests across services.

![12 Factors: Factor 11](./assets/12_factors_factor_11.png)

#### 12. Admin Processes

- Run database migrations, cleanup, record merges, and other maintenance as one-off processes using the same release, configuration, and dependency environment as the application.
  - Ship administrative code with application code so maintenance remains synchronized with the deployed version.
  - The lesson recommends restricted access and private, on-demand execution rather than unrestricted laptop access to production databases.
  - Separating privileged maintenance from user-facing operations reduces exposure; the factor itself does not prohibit properly secured admin panels ([official explanation](https://12factor.net/admin-processes)).

![12 Factors: Factor 12](./assets/12_factors_factor_12.png)

Further reading:

- [The Twelve-Factor App](https://12factor.net/)
- [Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html)
- [Datadog Log Management](https://docs.datadoghq.com/logs/)
- [Elastic Logging](https://www.elastic.co/docs/deploy-manage/monitor/logging-configuration)
- [SIGTERM and Other Program Termination Signals](https://www.gnu.org/software/libc/manual/html_node/Termination-Signals.html)

### Exercise: Cloud Native Concepts

- **Task:** Explain how microservices and EDA (Event-Driven Architecture) support cloud-native applications, then describe three relevant Twelve-Factor principles.
- **Microservices:** Decompose an application into focused services whose teams independently develop, deploy, and own their technology stacks and data.
  - Containers and managed cloud deployments support these boundaries, allowing services to scale separately and helping contain failures.
- **EDA:** Decouple publishers from subscribers so components communicate through events and process them independently.
  - Managed event services simplify messaging, support scaling consumers according to event load, and provide resilient infrastructure.
- **Three Twelve-Factor examples:**
  - **Factor 3 -- Config:** Supply configuration through the environment so the same code and container build can be deployed across environments with different settings.
  - **Factor 6 -- Processes:** Run stateless processes, keeping persistent data in backing services rather than individual instances.
    - Any healthy, initialized replica can handle requests, supporting horizontal scaling and replacement without relying on instance-local state.
  - **Factor 7 -- Port Binding:** Expose the service through its own listening port, supporting portable container deployment and routing without depending on an externally installed application web server.

![Microservices and Cloud](./assets/microservices_cloud.png)

![Event-Driven Architecture and Cloud](./assets/event_driven_cloud.png)

### Scaling in the Cloud

- **Scale to handle unpredictable demand efficiently, balancing capacity, response times, and cost.** Different tiers need different strategies.
- **Vertical scaling:** Increase an instance's CPU (Central Processing Unit) capacity or RAM (Random Access Memory).
  - Resizing may require downtime; multiple replicas can help maintain availability while individual instances are resized.
- **Horizontal scaling:** Add instances, particularly for stateless services that can serve requests interchangeably.
  - Cloud provisioning makes it practical to adjust instance counts with demand.
  - Multiple healthy replicas can continue serving traffic after one fails, provided routing and remaining capacity support it; fault tolerance is not automatic.
- **Load balancers distribute requests across service replicas.**
  - **Round-robin:** Rotate requests among instances; suitable when capacity and request costs are similar.
  - **Least connections:** Prefer instances with fewer active connections, which can help when workloads or processing speeds vary.
  - **Health checks:** Exclude unhealthy instances from routing; combine this with the selected balancing algorithm.
- **Database scaling:** Additional service replicas can expose a shared database as the next bottleneck.
  - **Read replicas:** Keep writes on the primary and direct suitable queries, such as product searches, reports, or order-history views, to read-only copies.
    - Asynchronous replication can return stale data; lag varies with load and replication conditions.
    - Route reads requiring the latest committed data to the primary rather than relying on replica freshness.
  - **Caching:** Reduce database queries by keeping frequently accessed data in memory, using systems such as Redis or Memcached.
    - Candidates include product catalogs, preferences, and session data, subject to their freshness requirements.
- **Background-job scaling:** Use queues and worker pools for long-running work that should not block an interactive request.
  - Video-encoding example: The upload service queues job details; workers retrieve jobs and convert videos into required formats, potentially taking minutes.
  - The queue buffers demand spikes while workers scale out during busy periods and scale in when demand falls.
- **Autoscaling:** Define policies using workload-relevant metrics, such as CPU utilization, queue depth, or response time.
  - A growing encoding backlog can trigger more workers; lower nighttime API (Application Programming Interface) traffic can allow fewer service replicas.
  - Scaling too aggressively wastes money; scaling too conservatively causes delays.
  - CPU alone may be misleading for I/O (Input/Output)-bound services, so choose signals that reflect the actual bottleneck.
- **Align spending with demand:** Variable capacity can serve more customers at peaks and reduce idle costs during quiet periods, compared with provisioning peak capacity around the clock.
  - Combine load-balanced stateless services, replica-backed and cached database reads, and queue-driven workers according to each tier's role.

![Vertical vs Horizontal Scaling](./assets/vertical_vs_horizontal.png)

![Load Balancers](./assets/load_balancers.png)

![Database Scaling: Read Replicas](./assets/db_read_replicas.png)

![Caching for Scaling](./assets/caching_for_scaling.png)

![Autoscaling](./assets/autoscaling.png)

### Exercise: Scaling in the Cloud

- **Task:** Compare horizontal and vertical scaling, explain why stateless cloud-native services often favor horizontal scaling, and describe how a load balancer or reverse proxy routes traffic to replicas.
- **Scaling approaches:**
  - **Horizontal:** Add service replicas and distribute requests among them; stateless instances can handle requests interchangeably without depending on data held by a particular replica.
  - **Vertical:** Increase the CPU (Central Processing Unit) and memory resources of an individual instance.
- **Traffic distribution:** A load balancer provides an entry point and selects a backend using configured routing rules so the added replicas receive work.
  - **Round-robin:** Give each backend a turn; a simple, common strategy when instance capacity and request costs are comparable.
  - More replicas alone do not ensure efficient utilization; routing must distribute incoming work appropriately.
- **If the database becomes the bottleneck, scale that tier separately.**
  - **Read replicas:** Send writes to the primary and suitable read queries to replicas, reducing the primary's load.
  - **Sharding:** Partition data across database instances when the engine supports it, distributing storage and processing work further.
  - **Caching:** Serve common requests from frequently accessed data stored close to the application, avoiding database access.
    - The cache may run within the application or in a sidecar container.
- **Example: An asynchronous video-encoding pipeline.**
  - An Upload Service accepts a video and stores the source in object/blob storage.
  - A Work Queue signals that an encoding job is ready.
  - Multiple Encoder Service workers consume jobs and produce transcoded videos, allowing processing capacity to scale independently.
  - Workers store results in output object/blob storage and signal completion through a separate Work Complete Queue.

![Database Scaling](./assets/database_scaling.png)

![Architecture for Video Encoding Application](./assets/achitecture_video_encoding.png)

### Resilience in the Cloud

- **Resilience means handling failures gracefully:** Networks, service instances, data centers, and regions can fail despite preventive measures.
- **Circuit breakers contain cascading failures.** Open the circuit after excessive dependency failures so callers fail fast or use a fallback rather than repeatedly waiting for timeouts.
  - Messaging example: Queue notifications for later or continue message routing without them when the Notification Service fails.
  - After a cooldown, permit limited test requests; close the circuit on recovery or reopen it if failures continue.
- **Retries with exponential backoff handle transient network problems and brief overloads.** Increase the waiting interval after successive failures to give the dependency time to recover.
  - Add random jitter so clients do not retry in synchronized waves, creating the thundering herd problem and worsening overload.
- **Health probes support instance recovery and traffic management.**
  - **Liveness:** Detect an instance unable to make progress where restarting may help; repeated failures can trigger a container restart.
  - **Readiness:** Check whether the instance can serve requests; failure removes it from service traffic without inherently restarting it.
    - Message-routing readiness may depend on loaded routing tables and required broker connections.
    - Chat-history readiness may depend on usable database access, initialized schema, and any required cache warmup.
  - A shared broker or database outage alone is usually a poor liveness criterion: restarting every dependent instance may amplify the outage rather than fix it ([Kubernetes guidance](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)).
- **Multi-region deployment addresses outages too large for instance restarts to solve.** Place services and replicated data in geographically separated regions.
  - **Active-passive:** A primary region serves traffic while another remains on standby; the lesson uses a hot standby with replicated chat history.
    - Failover redirects traffic to the secondary; asynchronous replication may leave it behind the primary.
  - **Active-active:** Multiple regions serve traffic, improving utilization but complicating synchronization and consistency.
    - Concurrent updates to the same chat room need conflict-handling rules.
    - Despite the image's "Standby" label, both regions are serving regions in this model.
  - Choose the model according to availability needs and operational complexity rather than assuming active-active is always preferable.
- **Global traffic management directs users to healthy regional endpoints.** Health checks can trigger failover or select a suitable nearby region.
  - Examples include Cloudflare and Google Cloud's global load balancing; implementations may use DNS (Domain Name System) steering or proxy-based routing rather than the same mechanism.
  - Design for stateless application instances, appropriate replication, and cross-region latency; failover is not necessarily instantaneous or seamless.
  - A chat interface may show a temporary loading state while clients reconnect or requests retry.
- **Layer the patterns:** Circuit breakers limit dependency failures, backoff handles transient faults, probes support local recovery, and regional redundancy covers wider outages.
  - Managed cloud services simplify implementation, but resilience still adds complexity, latency, and cost that must be justified by the impact of downtime.

![Circuit Breaker Pattern](./assets/circuit_breaker.png)

![Retry with Exponential Backoff](./assets/retry_exponential_backoff.png)

![Health Checks](./assets/health_checks_resilience.png)

![Multi-Region Architecture](./assets/multi_region_architecture.png)

![Global Traffic Management](./assets/global_traffic_management.png)

Additional material: [Implementing Health Checks in Kubernetes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)

### Exercise: Resilience in the Cloud

- **Scenario:** Design a global, real-time chat backend for millions of concurrent users, where message loss, delays, and outages undermine trust.
  - **User Presence Service:** Broadcasts online/offline status.
  - **Message Routing Service:** Delivers messages between users.
  - **Chat History Service:** Stores and retrieves conversations.
  - **Notification Service:** Sends push notifications when recipients are offline.
  - **Media Upload Service:** Uploads and stores shared images, videos, and files.
  - Services primarily use EDA (Event-Driven Architecture) through a high-throughput broker for work such as history persistence and notifications.
  - Critical interactions may remain synchronous API (Application Programming Interface) calls, such as Presence querying authentication.
- **Task 1 -- Protect Routing-to-Notification interactions.** Choose two patterns: retry with exponential backoff, circuit breaker, or fallback.
  - For each, explain its behavior in this interaction, the failures it addresses, and where it belongs, such as the routing client's library or a service mesh.
  - Show how temporary problems can be handled without degrading the overall messaging experience.
- **Task 2 -- Automate instance recovery.** Define liveness and readiness probes separately for Routing and Chat History.
  - **Liveness:** Specify an instance-local failure that warrants restarting the process.
  - **Readiness:** Specify what must be initialized and available before accepting traffic; explain why the two services need different checks.
  - Relate the probes to platform-managed lifecycle and traffic routing.
- **Provided solution discussion: Regional resilience and a unified public endpoint.** This addresses broader deployment concerns rather than directly answering the two tasks above.
  - **Regional deployments:** Start with at least two regions, such as the US and EU (European Union); APAC (Asia-Pacific) or additional standby regions can extend coverage.
    - Deploy complete application stacks so a regional outage does not remove all serving capacity.
    - Users moving between regions must retain access to their chat history.
  - **Active-passive data replication:** The lesson favors a single active writer to simplify ordering and avoid concurrent multi-region write conflicts.
    - Cross-region access adds latency; replication alone does not guarantee ordering, duplicate prevention, or loss-free failover, which require explicit application and data-store guarantees.
  - **Anycast front door:** DNS (Domain Name System) resolves the public hostname to an IP (Internet Protocol) address advertised from multiple PoPs (Points of Presence) using BGP (Border Gateway Protocol).
    - Internet routing determines the ingress PoP by network paths, not necessarily geographic proximity ([Cloudflare reference](https://developers.cloudflare.com/reference-architecture/architectures/cdn/)).
    - A global proxy can then choose a healthy backend with capacity and carry traffic across its provider network; exact behavior depends on the product ([Google Cloud reference](https://docs.cloud.google.com/load-balancing/docs/https)).
    - This separates a stable public address from regional backends, avoiding region-specific user URLs and supporting failover.
  - **Alternative:** Return different regional addresses through DNS steering; this is valid but adds endpoint and failover management, especially as services and internal load balancers change.

![Multiple Regions and Anycast DNS Routing](./assets/multiple_regions_anycast_dns_routing.png)

### Cost-Efficiency in the Cloud

- **Choose a pricing model that matches the workload rather than paying for unnecessary flexibility.** Analyze actual usage before committing.
  - **Predictable baseline:** Reserved instances or committed-use discounts can reduce costs for capacity needed continuously, such as five image-processing instances running around the clock.
    - Examples include AWS (Amazon Web Services) Reserved Instances, Google Cloud committed use discounts, and Azure reserved virtual-machine instances.
    - Commitments commonly span one or three years; lower prices come with the risk of paying for unused capacity if demand or business direction changes.
  - **Spiky event-driven demand:** FaaS (Function as a Service), such as AWS Lambda or Azure Functions, can reduce idle-compute spending.
    - Image-processing example: An upload creates a queued job; a function processes it and terminates. More functions can run concurrently during bursts, within platform limits.
    - Queues such as SQS (Simple Queue Service) or Google Cloud Pub/Sub decouple uploads from processing; reliable completion still requires appropriate delivery, retry, and failure handling.
    - No invocations can mean no execution charges, but storage, messaging, provisioned capacity, and other associated resources may still cost money.
    - Steady, high-volume workloads may cost less on right-sized containers.
  - **Interruptible batch jobs:** Spot instances can offer substantial savings when the workload tolerates interruption.
  - **High-performance computing:** More expensive instances may be justified if faster completion improves total cost or business value.
  - The lesson's 30–70% commitment savings and approximately 70% spot savings are illustrative, not universal discount guarantees.
- **Right-size resources to measured demand while meeting performance requirements.**
  - Example: An instance allocated four CPU (Central Processing Unit) cores but using two, or 8 GB (gigabytes) of RAM (Random Access Memory) with a 3 GB peak, warrants review.
  - Measure memory, network I/O (Input/Output), and application metrics such as queue depth alongside CPU utilization.
  - More function memory or compute can shorten execution but raise the unit rate; compare total execution cost and latency rather than allocation alone.
- **Create continuous cost-optimization feedback loops.** Workloads change as features launch and traffic evolves.
  - Alert on anomalies, such as a function's execution duration doubling.
  - Review utilization regularly: Are read replicas used? Does staging need expensive instances overnight?
  - Include infrastructure cost estimates in pull requests and cost per request alongside latency in performance tests.
  - Give teams spending budgets as well as reliability targets.
- **Make spending attributable through resource tagging.** Tag instances, storage, databases, and functions by project, team, environment, cost center, and other relevant dimensions.
  - Use billing tools such as AWS Cost Explorer or Google Cloud Billing to analyze and share spending by those dimensions.
  - Identify expensive services, rapidly growing team costs, and unused resources, then direct follow-up to the responsible owners.
- **Account for the cost of optimization itself.** Monitoring, tagging, and recurring reviews take time and add operational complexity; prioritize improvements whose savings and business benefits justify that effort.

### Exercise: Cost-Efficiency in the Cloud

- **Goal:** Adapt a photo-sharing application's background image-processing service as business needs change, maintaining cost-efficiency through successive deployment and resource-allocation decisions.
- **Phase 1 -- Predictable container workload:** After one month, five instances are consistently needed, with occasional predictable spikes handled by autoscaling, but compute costs exceed expectations.
  - **Task:** Explain the on-demand cost, recommend a cheaper baseline strategy, and discuss commitment trade-offs.
  - **Solution:** Reserve or commit to baseline compute usage instead of paying a flexibility premium for capacity needed continuously.
    - Commit to all five instances only if confidence in sustained demand is high; a smaller commitment reduces exposure, while spikes can use on-demand capacity.
    - Payment obligations continue for the fixed term even if usage falls.
    - Changes in required CPU (Central Processing Unit), memory, or I/O (Input/Output) capacity may not fit the commitment; flexibility depends on the selected offering.
- **Phase 2 -- Intermittent event-driven workload:** Months later, a business pivot makes processing less central to the product and driven by infrequent, unpredictable uploads.
  - **Task:** Explain why reserved capacity now wastes money, design a FaaS (Function as a Service) and queue-based alternative, and compare its costs and resilience.
  - **Flow:** The frontend uploads an image to cloud blob storage; an upload event creates a queued job; a function processes the image, stores the result, and makes it available.
    - The provided image simplifies this to a storage-triggered function and omits the queue required by the task.
  - **Queue role:** Buffer bursts, decouple uploads from processing, and support retrying failed jobs so functions need not run continuously.
  - **Cost benefit:** Reduce idle compute spending by paying for invocations and execution resources, while retaining managed scaling and configurable resource allocation.
    - Messaging, storage, and other associated charges still apply; moving to FaaS does not automatically remove an existing reservation commitment.
- **Right-size the function using evidence.**
  - Start with historical container utilization, accounting for differences in runtime, base images, background processes, and platform overhead.
  - Measure execution duration and resource use, then tune memory and compute for efficient completion with appropriate headroom.
  - Watch error rates as well as startup time and runtime; minimum allocation is not necessarily minimum total cost.
- **Make cost and performance measurable over time.**
  - Tag resources with at least service name, environment, and version.
  - Track or derive cost per invocation, total cost, and total execution time to compare code and allocation changes.
  - Build dashboards and alerts for cost anomalies, duration trends, and memory and CPU utilization.
  - Involve the developers who own the function, set a realistic cost-per-use target, and review progress continuously.

![FaaS = Function as a Service](./assets/faas.png)

## Data and AI Architecture Patterns

### Batch an Streaming Data Architectures

- **Data architecture focuses on how information flows and evolves:** Records, events, and histories support analysis of the past and predictions about the future.
  - It complements software architecture's focus on behavior, service interactions, scaling, and recovery.
  - Design for both **volume** (how much data exists) and **velocity** (how quickly it arrives).
- **Batch processing:** Collect data over an interval, such as an hour, day, or week, then process the accumulated dataset as a job.
  - **Pipeline:** Ingest and store raw data, transform it with engines such as Apache Spark or Hadoop, then deliver results to dashboards, reports, databases, or machine-learning datasets.
  - Parallel compute analyzes millions of records together; cloud resources can scale for the job and shut down afterward to avoid idle costs.
    - EC2 (Elastic Compute Cloud) instances are one compute option.
  - **Lesson example:** Netflix-style daily country rankings and recommendations use viewing records collected from devices into S3 (Simple Storage Service), with Spark running on EMR (Elastic MapReduce) to calculate trends.
  - Suitable for monthly reports, model training, and data-warehouse updates when delayed results are acceptable.
  - Prioritizes throughput, cost efficiency, and repeatable processing over immediate responses; failed jobs can be retried against stored inputs.
- **Streaming processing:** Continuously compute results as events arrive, supporting timely decisions without waiting for a scheduled batch.
  - **Pipeline:** Applications, sensors, and services publish events to a broker or streaming platform, such as Apache Kafka or Amazon Kinesis; processors such as Apache Flink consume them.
    - Retained events buffer temporary downstream overload and support recovery; durability and ordering depend on configuration and partitioning, rather than being unconditional guarantees.
  - Stateful processing supports rolling averages, patterns across time windows, anomaly alerts, transformations, and machine-learning inference.
  - **Lesson example:** Uber-style dynamic pricing uses rider requests and driver availability to update geographic supply-demand estimates and prices every few seconds.
  - **Fraud detection:** Analyze card transactions within a tight authorization deadline rather than waiting for a batch; the required latency depends on the system.
  - Requires careful state management, error handling, and recovery; exactly-once processing is an optional, scoped guarantee rather than a universal requirement.
  - Continuously provisioned processors consume resources during quiet periods, trading some batch-style cost efficiency for responsiveness.
- **Combine both when their purposes differ:** Batch provides large-scale historical analysis, while streaming gives immediate awareness and reactions.

![Software vs. Data Architecture](./assets/sw_vs_data_architecture.png)

![Batch Processing: Idea](./assets/batch_processing_idea.png)

![Stream Processing: Idea](./assets/streaming_idea.png)

### Exercise: Data-Centric Architectures

- **Scenario:** A logistics company needs two separate data systems. Select streaming or batch for each and justify the choice using its latency, volume, and processing schedule.
- **System 1 -- Live delivery updates:** Ingest GPS (Global Positioning System) readings from trucks to show customers current locations and ETAs (Estimated Times of Arrival).
  - **Choose streaming** when updates must be immediate: Process the lightweight readings continuously and feed location-dependent services as events arrive.
  - If the business accepts updates every 10 seconds or longer, short-interval batches may suffice; the acceptable delay, rather than the label "real time," determines the design.
- **System 2 -- Historical analysis:** Process terabytes of delivery records at month-end for route-optimization reports and vehicle-maintenance planning.
  - **Choose batch:** The workload is large and periodic, with no requirement to recompute results continuously.
  - Allocate compute for the processing window, including additional resources for unusually large inputs.
  - Tune efficiency through:
    - **Parallelization:** Adjust chunk sizes, concurrent workers, and resources per worker.
    - **Input filtering:** Restrict regional analysis jobs to records relevant to their region.
    - **Incremental processing:** Use previous route calculations as baselines when suitable.
  - The same approach can run every few hours, daily, or less frequently if business needs and data availability change; this scenario specifically requires monthly reporting.

### Data Persistence and Scaling

- **The persistence layer keeps data durable, consistent, and available beyond application restarts and changes in instance count.** Choose storage according to access patterns.
  - **Profiles:** Fast lookups by identifier.
  - **Transaction history:** Time-based queries.
  - **Product catalogs:** Search and filtering across multiple attributes.
- **Match persistence models to the workload.**
  - **Relational databases:** Represent structured relationships, support joins, and enforce constraints and transactional consistency.
    - University example: Students enroll in courses taught by professors; grades relate students, courses, and semesters.
    - Music example: A song catalog's related entities can fit PostgreSQL.
  - **Search indexes:** Systems such as Elasticsearch support keyword search when complex search queries would burden the primary database.
  - **NoSQL (Not Only SQL) stores:** Key-value or document-oriented models can suit high-volume activity records and user-centric access.
    - E-learning examples include quiz attempts, watched videos, and logins; music platforms similarly track play history.
    - MongoDB is document-oriented; DynamoDB supports key-value and document models.
    - Append activity records and partition by user identifier, with an appropriate ordering key for recent-activity queries.
- **Polyglot persistence:** Combine specialized stores within one system, connected through the application layer.
  - Example: RDS (Relational Database Service) for transactions, DynamoDB for sessions, Elasticsearch for search, and Redis for quick cached reads.
  - Each store serves a particular responsibility rather than forcing every workload into one model.
- **Optimize existing storage before adding distributed complexity.**
  - Index frequently queried fields and choose partition and ordering keys that support expected lookups and range scans.
  - Partition data to distribute load, cache frequent reads, and archive older, rarely accessed records.
  - These changes can extend existing capacity, but growth may eventually exceed what tuning alone can address.
- **Recognize big-data pressures through the three Vs.**
  - **Volume:** Terabytes, petabytes, or exabytes may exceed a single machine's practical storage or processing capacity.
  - **Velocity:** Incoming data outpaces processing, such as high-volume social posts or millions of sensor readings per hour.
  - **Variety:** Structured records, semi-structured JSON (JavaScript Object Notation) logs, and unstructured text, images, videos, and sensor payloads need different handling.
  - Warning signs include transaction bottlenecks, slow search, delayed recommendations, overnight jobs running into the next day, and out-of-memory pipeline failures as usage grows from thousands to millions.
- **Distributed data systems spread work across machines.**
  - **Processing:** Apache Spark partitions large datasets for parallel execution, potentially across cloud compute instances and availability zones.
  - **Orchestration:** Apache Airflow schedules and coordinates dependent jobs.
  - **Storage:** Amazon S3 (Simple Storage Service) and Google Cloud Storage provide scalable object storage for batch and streaming inputs and outputs.
    - Object storage can underpin a data lake; the storage service itself is not automatically a complete data-lake architecture or database.
  - **Managed options:** Amazon EMR (Elastic MapReduce), Azure Synapse, and Google Cloud Dataproc support distributed analytics; AWS (Amazon Web Services) Glue, Azure Data Factory, and Google Cloud Composer help coordinate pipelines.
    - Dataproc primarily provides managed data processing, although it also offers workflow features; Composer is Google's managed Airflow offering.
    - Snowflake is another managed data-platform option; capabilities such as backups, scaling, and maintenance vary by service and configuration.
- **Distribution adds failure and data-quality challenges.**
  - Account for network failures, consistency, and job coordination.
  - Across billions of records, a 0.1% error rate can produce millions of bad records; schema changes can break downstream consumers, and duplicate detection becomes more expensive.
  - Managed services reduce operational work, but effective partitioning, monitoring, observability, and failure recovery remain architectural responsibilities.

![Data Access Patterns](./assets/data_access_patterns.png)

![Polyglot Persistence](./assets/polyglot_persistence.png)

![Big Data: 3 Vs](./assets/big_data_3vs.png)

![Distributed Data Systems](./assets/distributed_data_systems.png)

### Data Governance

- **Governance defines policies and controls for secure, compliant, and responsible data use.** Embed them in architecture and workflows, especially for sensitive healthcare and financial information.
  - Relevant frameworks include HIPAA (Health Insurance Portability and Accountability Act), GDPR (General Data Protection Regulation), and PCI DSS (Payment Card Industry Data Security Standard) for payment-card data.
- **Access control:** Define who may access which data, when, and for what purpose.
  - **RBAC (Role-Based Access Control):** Assign permissions by job role.
    - The hospital example gives doctors record-editing rights, nurses read access, and administrators summaries; actual permissions must reflect duties rather than treating this illustration as a universal policy.
  - **ABAC (Attribute-Based Access Control):** Evaluate context such as time, location, and emergency circumstances, potentially granting expanded access during critical care.
  - **Least privilege:** Give human and service identities only the permissions needed for their work.
    - HIPAA's related minimum-necessary standard limits applicable uses and disclosures of health information, with exceptions including provider-to-provider treatment disclosures ([HHS guidance](https://www.hhs.gov/hipaa/for-professionals/faq/minimum-necessary/index.html)).
- **Encryption:** Make data unreadable without the appropriate keys, protecting stored databases and files at rest and communications in transit.
  - Key-management options include AWS (Amazon Web Services) KMS (Key Management Service), Google Cloud KMS, and Azure Key Vault.
  - Encryption is one control for protecting payment and other sensitive data; it does not establish compliance by itself.
- **Network segmentation:** Permit only required communication paths, isolate production from unrestricted internal access, and expose only necessary public endpoints.
- **Secrets management:** Keep database credentials, API (Application Programming Interface) keys, and private certificate keys out of source code and built images.
  - Tools such as HashiCorp Vault and AWS Secrets Manager support encrypted storage, controlled retrieval or injection, rotation, and access auditing.
  - Environment variables may be an injection mechanism, but are not a secrets vault and can expose values through logs, diagnostics, or process inspection; the image's blanket prohibition is an oversimplification.
- **Privacy-preserving analysis:** Reduce identification risk while retaining useful data for analytics and research.
  - **Pseudonymization:** Replace identifiers with tokens, as in the medical dataset image; if individuals remain identifiable using additional information, the data remains personal data.
  - **Anonymization:** Prevent identification by reasonably available means; token replacement alone does not demonstrate this ([European Commission explanation](https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/application-gdpr_en)).
  - Apply safeguards appropriate to the purpose and legal context; GDPR does not universally require every research dataset to be anonymized.
  - **k-anonymity:** Make each combination of selected identifying attributes indistinguishable among at least k records.
    - Generalization or suppression can reduce analytical utility, and auxiliary datasets may still reveal sensitive information.
  - **Delta presence:** Assess the risk of revealing whether someone belongs to a sensitive dataset; it addresses membership disclosure rather than every identification risk.
  - Adversarial testing can help reveal what an attacker could infer from released data.
- **Traceability:** Record data origins, transformations, and usage to support audits and debugging.
  - **Data lineage** traces movement and derivation across pipelines; **access-audit logs** establish who accessed data.
  - Complexity grows with the system; Slack's example uses lineage across Airflow, RDS (Relational Database Service), and Spark pipelines.
  - Governance-focused monitoring helps track sensitive-data use and changes.
- **AI (Artificial Intelligence) governance:** Address biased, discriminatory, or unexplainable model outcomes through bias testing, fairness assessment, and appropriate explainability.
  - These controls matter particularly in healthcare, finance, and hiring, where automated decisions can materially affect people.

![RBAC Hospital Example](./assets/rbac_hospital.png)

![ABAC Examples](./assets/abac_examples.png)

![Encryption](./assets/encryption.png)

![Network Segmentation](./assets/network_segmentation.png)

![Secret Management](./assets/secret_management.png)

![Anonymization](./assets/anonymization.png)

![Data Traceability](./assets/data_traceability.png)

Additional material:

- [GDPR Compliance for Data Teams - AWS](https://aws.amazon.com/compliance/gdpr-center/)
- [Data Lineage at Slack](https://slack.engineering/data-lineage-at-slack/)
- [k-anonymity](https://www.immuta.com/blog/k-anonymity-everything-you-need-to-know-2021-guide/)
- [Delta Presence](https://desfontain.es/blog/delta-presence.html)

### Exercise: Data Governance

- **Scenario:** A hospital is centralizing patient health records for clinical and administrative staff. Protect sensitive information, establish its provenance, and make it discoverable and understandable to authorized users while meeting applicable requirements such as HIPAA (Health Insurance Portability and Accountability Act).
- **Tasks:** Explain how access controls and encryption protect records, which privacy safeguards are needed, and how data lineage supports auditing and compliance.
- **Access-control solution:** Apply least privilege, granting access according to job responsibilities.
  - **RBAC (Role-Based Access Control):** The lesson proposes these illustrative permissions:
    - **Doctors:** Access their patients' records and request access to others when needed.
    - **Nurses:** Access assigned patients' medication and observation records for their shift or ward, with a process for requesting broader history.
    - **Specialists:** Access referred patients and relevant record categories, such as imaging for radiologists.
    - **Administrators:** Use aggregated or de-identified operational information where sufficient, with scheduling access as required.
  - **ABAC (Attribute-Based Access Control):** Refine permissions using department, shift, network location, and circumstances; emergency-room staff may receive temporary elevated access during their shift.
  - Actual permissions must support legitimate clinical, billing, and operational duties rather than treating these examples as fixed regulatory rules.
- **Privacy and compliance safeguards:**
  - Collect only information needed for the intended purpose and de-identify it where identification is unnecessary.
  - Maintain detailed audit trails and assess vendor compliance, including cloud providers.
  - The task also asks about encryption, but the supplied solution does not explain its implementation; the preceding section covers protection at rest and in transit.
- **Data lineage:** Trace records and transformations back to their original source or input event.
  - **Auditing:** Add provenance to access and change logs, supporting investigation of how a record was produced; lineage alone does not prove authenticity.
  - **Clinical safety:** Preserve distinctions between information sources, such as a patient-reported allergy and a clinically investigated finding, so clinicians can evaluate their context.
  - **Error correction:** Trace incorrect records to their origins and identify systemic input or processing problems.

![RBAC Example](./assets/rbac_example.png)

![Regulatory Requirements Example](./assets/regulatory_requirements_example.png)

![Data Lineage Example](./assets/data_lineage_example.png)

### Machine Learning Architecture

- **ML (Machine Learning) architecture builds on data architecture to manage models that learn patterns rather than relying solely on explicitly programmed rules.** Coordinate three stages throughout a continuous lifecycle: data preparation, training, and prediction serving.
- **Data preparation:** Ingest, validate, and preprocess data at the required scale.
  - Use batch or streaming ingestion, reject missing or corrupted records, and clean, normalize, and transform inputs into model-compatible representations.
  - Image recognition may involve millions or billions of images; representations help models distinguish objects and context, such as a vehicle or background trees.
  - Listening-event pipelines provide another example: Streams can feed validation and feature preparation, with Kafka as one possible ingestion component.
- **Model training:** Support computationally intensive experiments, potentially testing dozens or hundreds of model and hyperparameter variations.
  - Distribute suitable workloads across GPUs (Graphics Processing Units), track experiments, and manage compute costs.
  - Managed training services, such as AWS (Amazon Web Services) SageMaker, reduce infrastructure work and can integrate into existing pipelines, especially when dedicated ML engineering capacity is limited.
- **Prediction serving:** Choose an architecture according to latency requirements.
  - **Batch inference:** Generate overnight recommendations, such as related purchases, using processing systems such as Spark clusters.
  - **Real-time inference:** Serve latency-sensitive predictions, such as fraud detection, through model microservices behind load balancers.
    - Cache reusable features or preprocessing results, for example in Redis, to avoid repeating expensive work on every request.
- **Orchestration coordinates dependencies, execution, and failure handling.**
  - Apache Airflow and Google Cloud Composer use DAGs (Directed Acyclic Graphs) to express task dependencies; AWS Step Functions provides state-machine workflows with sequencing and branching.
  - **Example inference pipeline:** Ingest sources into object storage, validate incoming files, preprocess inputs, generate predictions with an already trained model, then produce downstream reports.
    - This example does not train a model on every run.
  - Route validation failures to human review and serving errors to a fallback model where appropriate.
  - Alert the data engineering team while allowing unaffected batches to continue rather than blocking all work on one failure.
- **Trigger workflows according to data arrival and business needs.**
  - **Scheduled:** Run batches at intervals, such as hourly.
  - **Event-driven:** Start when new files arrive in object storage.
  - **Hybrid:** Combine scheduled processing with event triggers for more urgent inputs.
- **Orchestrate model releases as well as data processing.**
  - Canary deployments gradually shift traffic while monitoring model and system performance; the image illustrates 20%, 50%, then 100% on the new model.
  - A/B testing compares outcomes between model versions using assigned traffic groups.
  - Sensitive or high-impact deployments may require human approval before release.
- **MLOps (Machine Learning Operations) closes the feedback loop.** Monitor production performance and changes in data distributions, trigger retraining when appropriate, validate candidates, and deploy approved models.
  - Coordination among data, models, and people continues after deployment as real-world conditions change.

![ML Pipeline](./assets/ml_pipeline.png)

![ML Data Preparation](./assets/ml_data_preparation.png)

![ML Model Training](./assets/ml_model_training.png)

![ML Serving](./assets/ml_serving.png)

![ML DAG Example](./assets/ml_dag_example.png)

![ML Triggering Pipelines](./assets/ml_triggering_pipelines.png)

![ML Model Routing](./assets/ml_model_routing.png)

### Machine Learning Orchestration

- **Orchestration coordinates pipeline dependencies, triggers, and recovery.** Tools such as Apache Airflow, Prefect, and AWS (Amazon Web Services) Step Functions connect individual processing services into managed workflows.
  - Airflow represents task dependencies as DAGs (Directed Acyclic Graphs); Step Functions uses state machines rather than requiring every workflow to be a DAG.
- **Example: Manufacturing anomaly detection.** Each incoming batch follows three dependent stages.
  - **Ingest:** Store data, potentially in a warehouse, applying required transformations or normalization.
  - **Analyze:** Run an already trained ML (Machine Learning) model against the newly ingested data.
  - **Report:** Generate results and send them to engineers only after analysis succeeds.
  - Airflow's `>>` operator declares dependencies; its default `all_success` trigger rule requires successful upstream completion.
- **Choose a trigger that matches the input system.**
  - **Object storage:** A new-object notification starts the workflow; the image shows Amazon S3 (Simple Storage Service) invoking Lambda, which calls the orchestrator.
  - **Data warehouse:** The lesson proposes matching relevant BigQuery audit-log events through Google Eventarc to invoke a function that starts processing; filter for the intended completed data operation.
  - **Scheduled or hybrid:** Run periodic batches or combine schedules with event-triggered execution.
- **Handle failures without blocking unrelated batches.**
  - Inspect model API (Application Programming Interface) responses; continue on successful results and retry eligible transient failures, such as selected server-side `5xx` responses, with backoff.
  - Once retries are exhausted or the failure is non-retryable, inspect and handle known data problems, such as sensor transmission errors.
  - Route unresolved batches to human review or a DLQ (Dead-Letter Queue) for a separate remediation workflow, preserving the input for later recovery.
  - Use Airflow's `trigger_rule`, rather than the source's "trigger type" field, to run failure-handling tasks; for example, `one_failed` responds to an upstream failure.
  - Alert engineers while allowing independent work to proceed.
- **Extend orchestration across the model lifecycle.** Coordinate model-version tracking, A/B tests, deployment approvals, and audit trails through integrations with the relevant systems.
  - Workflows can provision processing clusters, scale resources for data volume, and shut them down after completion when supported and configured.

![ML Orchestration DAGs](./assets/ml_orchestration_dags.png)

![ML Orchestration Triggers](./assets/ml_orchestration_triggers.png)

![ML Orchestration Errors](./assets/ml_orchestration_errors.png)

Airflow dependency expression, assuming the three task objects are already defined:

```python
ingest >> analyze >> report
```

### Artificial Intelligence Architecture Patterns

- **AI (Artificial Intelligence) architectures combine generation, information retrieval, tools, and human decisions to solve multi-step problems.** They extend prediction-focused ML (Machine Learning) systems with task-oriented workflows.
- **RAG (Retrieval-Augmented Generation):** Retrieve relevant information and supply it alongside the user's question to an LLM (Large Language Model) before generating a response.
  - Context can come from company records or a vector database, supplementing information learned during training.
  - Travel example: A Tokyo spring-trip question retrieves recent weather, travel information, and event schedules to produce a more specific answer than generic seasonal advice.
  - Freshness and accuracy depend on the retrieved sources and the model's use of them; retrieval alone does not guarantee either.
- **Agentic flows:** Let the system select and use tools across multiple steps rather than only generate text.
  - Tools can call APIs (Application Programming Interfaces), query databases, run calculations, invoke other models, or trigger cloud services.
  - Example components include Lambda functions for calculations, RDS (Relational Database Service) queries for customer information, and external APIs for current information.
  - Orchestration coordinates tool execution and handles failures; the image includes a retrieval agent and a separate summarization model.
- **Human-in-the-loop:** Add approval workflows for decisions requiring human accountability, such as sensitive financial or medical recommendations.
  - The AI proposes options and supporting rationale; a human approves or rejects the action before the system responds or proceeds.
  - Example: Escalate a customer's discount request to a supervisor, then return the approved outcome.
- **Deterministic workflow control:** Use conventional software rules for fixed sequencing, validation, calculations, and repeatable reporting where required.
  - Fixed model versions, controlled randomness, and input validation improve reproducibility but do not alone guarantee identical generated outputs for identical inputs.
  - Separate predictable control flow from probabilistic model behavior when designing for auditability and compliance requirements.
  - The lesson names Google's ADK (Agent Development Kit) workflow agents and CrewAI Flows as framework examples for integrating structured workflows with model-centric applications.

![RAG Pattern](./assets/rag_pattern.png)

![Agentic Workflows](./assets/agentic_workflows.png)

![Human in the Loop](./assets/humna_in_the_loop.png)

### Exercise: ML and AI Architecture Patterns

- **Scenario:** Build an AI (Artificial Intelligence) travel assistant around an LLM (Large Language Model).
  - Integrate a traditional ML (Machine Learning) model for hotel-review sentiment analysis.
  - Use a regularly updated database of flight schedules, hotel availability, and pricing to support current, personalized recommendations.
- **Exercise:** Explain how the assistant invokes the sentiment model, retrieves travel knowledge, and coordinates a request for a well-reviewed Paris hotel and a flight from London.
- **Solution -- expose the sentiment model as a tool:** For "Show me hotels in Paris with good reviews," the agent:
  - Identifies the need for hotel search and sentiment filtering.
  - Calls the hotel-search API (Application Programming Interface) to retrieve Paris hotels and recent reviews.
  - Passes review text to the sentiment-analysis tool, which returns scores for each hotel.
  - Filters and ranks hotels to prioritize positive sentiment, then presents recommendations with sentiment-informed descriptions.
- **Solution -- use RAG (Retrieval-Augmented Generation) for travel knowledge:** Airline and hotel policies may be absent from training data and difficult to locate and parse during a request.
  - Maintain a vector store containing flight and hotel information, policy documents, and government-agency recommendations.
  - Run a vector-similarity search for the user query, retrieve relevant information, and inject it into the LLM's context before generating the response.
  - Freshness depends on updating the underlying sources and index; retrieval does not guarantee accuracy or real-time booking availability.
- **Solution -- orchestrate an agentic flow:** For "Find me a hotel with good reviews in Paris and a flight from London," the agent:
  - Splits the request into hotel recommendations in Paris and flights from London to Paris, selecting the appropriate tools.
  - Runs independent hotel and flight searches in parallel.
  - Applies sentiment analysis after retrieving hotel reviews.
  - Combines both result streams into hotel and flight recommendations, using retrieved travel knowledge where relevant.
  - Can optionally offer booking through additional hotel and flight booking tools.

![Models as Tools](./assets/models_as_tools.png)

![RAG: Motivation and Solution](./assets/rag_motivation_solution.png)

![Agentic Workflow Example](./assets/agentic_workflow_example.png)

### ML and AI Observability

- **Purpose:** ML (Machine Learning) and AI (Artificial Intelligence) observability checks whether models still make useful decisions alongside service health.
  - An e-commerce recommendation service can have low latency and almost no errors while users ignore its suggestions because products, trends, and customer behavior have changed.
- **Detect drift:** Compare production inputs with training distributions and predictions with observed outcomes.
  - **Data drift:** Input distributions change, such as a larger share of new users or previously unseen locations.
  - **Feature changes:** Input meaning or structure changes, such as altered event logging or a price field containing colors. The lesson calls this “feature drift”; terminology can overlap with data drift.
  - Monitor feature distributions, prediction confidence, and statistical drift measures to surface changes before accuracy visibly declines.
  - Navigation examples include road closures, expanded transit systems, improved GPS (Global Positioning System) accuracy, and traffic patterns that differ from historical data.
- **Instrument the data path:** Input → lightweight validator → model → logger → persistent storage or observability platform.
  - Validators catch malformed or unexpected features and can also log inputs.
  - Record representative inputs, predictions, and eventual outcomes to investigate trends, such as doubled new-user traffic or poor recommendation coverage for new product categories.
- **Apply the familiar observability signals to model behavior:**
  - **Metrics:** Accuracy, latency, throughput, confidence, and drift indicators. Examples in the lesson include Prometheus, Datadog, and Amazon CloudWatch.
  - **Logs:** Feature samples, predictions, and outcomes. Examples include Google Cloud Logging and Azure Monitor.
  - **Traces:** Follow a request through preprocessing, prediction, and postprocessing, including multiple models across services, to locate failures. Examples include OpenTelemetry, Jaeger, and AWS X-Ray.
- **Close the improvement loop:** A drift threshold can trigger orchestration to collect recent data, retrain, validate, and redeploy a model.
  - Experiment and dataset tracking: Weights & Biases and Comet track experiments, datasets, and performance over time.
  - Production monitoring: Arize AI and WhyLabs are examples for monitoring feature distributions, drift, and prediction anomalies.
  - Managed examples: Vertex AI Model Monitoring, SageMaker Model Monitor, and Azure Machine Learning monitoring can form part of monitoring and retraining pipelines; automation requires the appropriate pipeline integration.
- **Extend observability to LLMs (Large Language Models) and agents:** Track multi-step workflows, retrieval, model calls, and tool use.
  - **Metrics:** Completion quality, user feedback, token usage, cost per request, latency, and errors reveal system and business performance.
  - **Logs:** Capture prompts, responses, retrieved context, and tool calls while filtering or redacting PII (Personally Identifiable Information).
  - **Traces:** Connect prompt construction, retrieval, model invocation, tool execution, and response generation into one execution path to debug unexpected behavior.
  - Evaluate response quality, hallucinations, bias, and safety flags, linking results to model versions and datasets.
- **Tooling examples from the lesson:** Capabilities evolve, so choose tools against the workflow and signals required.
  - OpenTelemetry can connect AI instrumentation with conventional microservice telemetry.
  - Datadog, New Relic, and Grafana are conventional observability options discussed for inference latency, cost, and errors, including calls to providers such as OpenAI and Vertex AI.
  - Weights & Biases, Comet, and Arize AI are discussed for prompt evaluation and model behavior analysis.
  - LangSmith, Helicone, Langfuse, and PromptLayer specialize in LLM workflow visibility, such as prompt tracing, session inspection, retrievals, tool invocations, and per-call latency and cost.
- **Support governance:** Auditable records of training data, outputs, and human interventions provide traceability and accountability alongside reliability.
  - The slide references the EU (European Union) AI Act, the NIST (National Institute of Standards and Technology) AI Risk Management Framework, and DHS (Department of Homeland Security) AI safety guidance. Their obligations and applicability differ; the [NIST framework is voluntary](https://www.nist.gov/itl/ai-risk-management-framework/ai-risk-management-framework-faqs).
  - Its reference to US Executive Order 14110 is historical: the order was [revoked on January 20, 2025](https://www.govinfo.gov/content/pkg/CDOC-119hdoc28/html/CDOC-119hdoc28.htm).

![Model Drift](./assets/model_drift.png)

![Tracking](./assets/tracking.png)

![Observability](./assets/observability.png)

![Proactive Re-Training](./assets/proactive_retraining.png)

![Observability for LLMs](./assets/observability_llms.png)

![AI Observability and Governance](./assets/ai_observability_and_governance.png)

### Exercise: ML and AI Observability

- **Scenario:** A ride-sharing company's ML (Machine Learning) model predicts ETA (Estimated Time of Arrival). Six months after deployment, its predictions have become less accurate.
  - Explain the likely cause and useful metrics, design monitoring and alerts for the responsible teams, and describe tracing for one prediction request.
- **Solution -- investigate data drift:** Production conditions may have changed since training.
  - Infrastructure: New roads, closures, bypasses, and disruptions such as disasters.
  - Behavior and traffic: Shifting driver behavior, traffic volumes from particular locations, and increases or decreases in user numbers available for identifying trends.
  - Time: Seasonal changes and daylight-saving transitions.
  - Data quality: Better or worse mobile connectivity and GPS (Global Positioning System) coverage.
- **Solution -- monitor and alert:**
  - Statistically compare incoming feature distributions with the training baseline. Choose comparison methods appropriate to the data.
  - Examine shorter time windows to reveal patterns such as bias at particular times of day.
  - Compare predicted travel times with measured trip durations to track prediction error directly.
  - Alert when prediction quality falls below expectations, drift becomes significant, or latency exceeds a threshold.
  - Notify the responsible data engineering and data science teams so they can investigate data changes and model performance.
- **Solution -- trace an individual request:** Follow the complete execution path to locate the source of an inaccurate prediction, using concrete examples alongside aggregate trends.
  - The user app sends start and end locations to the API (Application Programming Interface) gateway.
  - The route-planning service calculates a path using map data.
  - The traffic-prediction service analyzes current conditions, while the historical-data service retrieves similar trip patterns. The diagram shows these as separate branches feeding the ETA model.
  - The ETA model combines the inputs to predict travel time.
  - Response aggregation formats the ETA and confidence interval, returning the result through the gateway to the app.

![Monitoring Methods](./assets/monitoring_methods.png)

![Request Diagram](./assets/request_diagram.png)

## Distributed Architecture Patterns

### At the Edge: Cache and CDN

- **Edge computing** moves computation and data storage closer to users to reduce latency and bandwidth usage.
  - Geographically distributed resources reduce requests to a central server.
  - **CDNs (Content Delivery Networks)** apply this approach by caching content on servers around the world.
  - For example, Netflix serves cached movies from servers near viewers instead of streaming every request from one central data center.
- **Caching works at multiple layers:** Each layer can reduce the distance data must travel.
  - Browsers cache resources on user devices.
  - CDN servers cache content at the network edge.
  - Applications cache frequently accessed data.
- **Performance and scalability benefits:**
  - Latency can fall from hundreds of milliseconds to tens of milliseconds.
  - The lesson cites load-time improvements of 50–80%; actual gains depend on the application and caching setup.
  - Reduced origin traffic lowers central server and network capacity requirements and can reduce costs.
  - Distributing traffic across sites helps absorb spikes and avoids making one data center a global bottleneck.
- **Cache invalidation** controls when cached content is refreshed so users do not receive stale data after content changes.
  - **TTL (Time to Live)** limits how long cached content remains valid; purging removes cached copies when needed.
  - Short TTL values improve freshness but reduce caching benefits.
  - Long TTL values improve cache reuse but increase the risk of outdated content.
  - Choose cache locations, TTL values, and purging strategies according to data access and update patterns.

![Edge Computing](./assets/edge_computing.png)

![Content Delivery Networks (CDN)](./assets/cdn_idea.png)

![CDN Traffic](./assets/cdn_traffic.png)

![CDN Cache Invalidation](./assets/cdn_cache.png)

### Advanced CDN

- **CDNs (Content Delivery Networks)** adapt content placement and delivery to demand, network conditions, and server load.
  - **Push-based distribution:** Proactively place popular content, such as widely watched videos, on edge servers.
  - **Pull-based distribution:** Fetch content only when requested, avoiding unnecessary pre-distribution of less predictable or frequently changing content.
- **Hierarchical caching** adds regional cache clusters between local edge nodes and origin servers.
  - On a local cache miss, check the regional cache before contacting the origin.
  - Multiple cache tiers reduce requests that must travel all the way to the origin.
- **Intelligent routing and predictive placement** use user behavior, network conditions, and server load to optimize delivery.
  - Rising demand in Berlin for content served from Tokyo can prompt placement on European nodes.
  - The lesson uses Spotify as an example of pre-positioning emerging tracks in regions before demand peaks.
- **Consistency models** balance performance, data freshness, and the network cost of propagating updates.
  - Blog posts may tolerate eventual consistency, with updates taking minutes to reach all locations.
  - Financial data and breaking news can require stricter freshness guarantees.
  - Cache coherence mechanisms coordinate updates according to the content's requirements.
- **Edge execution** runs code near users and can avoid contacting the origin.
  - Resize images for the requesting device.
  - Adjust compression and resolution to connection quality, such as smaller images for slow mobile connections.
  - Generate dynamic responses at the edge.
- **Monitoring** provides evidence for delivery decisions and infrastructure investment.
  - Track response codes, response times, and resource utilization where exposed by the service.
  - Measure the **cache hit ratio**, the proportion of requests served from cache.
    - A 95% hit ratio leaves 5% as cache misses; in a simple edge-to-origin setup, those requests reach the origin.
  - When building a CDN, plan how to collect the data needed to evaluate and improve these strategies.

![Hierarchical Caching](./assets/hierarchical_caching.png)

![CDN Consistency Models](./assets/cdn_consistentcy_models.png)

![CDN Metrics](./assets/cdn_metrics.png)

### Exercise: Leveraging CDN

- **Scenario:** StreamWave is launching a worldwide video service with an on-demand library and a live channel.
  - Provide low-latency viewing across all continents.
  - Prepare for millions of simultaneous viewers at a heavily promoted live concert.
- **Tasks:** Design a CDN (Content Delivery Network) strategy that matches each content type.
  - Justify push-based or pull-based delivery for the video library and live concert.
  - Choose a TTL (Time to Live) for static videos and explain how to make a removed movie inaccessible.
  - Deliver concert metadata, such as song titles updated every 30 seconds, with near-real-time freshness without overwhelming the origin.
  - Explain why an Australian viewer sees the concert start 10 seconds after a New York viewer, and propose how to reduce the discrepancy.
- **Provided solution -- use a hybrid delivery strategy:**
  - **On-demand videos:** Pull content into the CDN on the first request, then serve subsequent requests from cache.
  - **Live concert:** Provision CDN capacity and proactively distribute the stream from the origin to edge servers to reduce cache misses and absorb high demand.
- **Provided solution -- separate caching from metadata delivery:**
  - Start static video caching with a seven-day TTL, then tune it according to observed performance and cost.
  - Fetch frequently changing metadata through a dedicated API (Application Programming Interface), with clients requesting updates at regular intervals.
  - Keep video delivery on the CDN while bypassing it for this metadata; the lesson considers invalidating metadata caches every 30 seconds expensive and cumbersome.
- **Provided solution -- explain regional delays:** Longer origin-to-edge routes can delay stream availability.
  - More network hops create opportunities for added latency and reduced throughput.
  - Bottlenecks and QoS (Quality of Service) traffic shaping can further slow delivery to distant regions.
- **Remaining design questions:** The supplied solution does not specify how to revoke access to removed movies, scale metadata requests for millions of viewers, or synchronize playback across regions.
  - Its geographic explanation identifies causes of delay but does not provide a concrete mitigation for the 10-second discrepancy.

![CDN Exercise](./assets/cdn_exercise.png)

![CDN Exercise: Cache Strategy](./assets/cdn_exercise_cache_strategy.png)

### IoT and Edge Networking

- **IoT (Internet of Things)** connects distributed systems to physical devices under resource and environmental constraints.
  - Sensors may rely on batteries or solar power and have intermittent network access.
  - Devices can be remote, buried underground, embedded in concrete, or mounted on moving vehicles, making maintenance difficult.
- **Mesh networks** let devices relay messages through peers until they reach a gateway.
  - Sensors do not all need a direct gateway connection.
  - Alternative paths can maintain communication when a direct route fails, provided another route remains available.
- **Lightweight communication protocols** reduce messaging overhead for constrained devices.
  - **MQTT (Message Queuing Telemetry Transport)** uses publish-subscribe messaging through a broker, supporting many sensors publishing to a central collection point.
    - MQTT commonly runs over TCP (Transmission Control Protocol); its lightweight messaging does not eliminate TCP's transport overhead. See the [MQTT FAQ](https://mqtt.org/faq/).
  - **CoAP (Constrained Application Protocol)** provides lightweight request-response communication for simple queries and commands.
    - Its original specification uses UDP (User Datagram Protocol). See [RFC 7252](https://www.rfc-editor.org/rfc/rfc7252.html).
- **Edge processing and sensor fusion** combine sensor streams locally before sending results to the cloud.
  - Reduce upstream bandwidth while producing richer insights.
  - For example, combine air-quality and atmospheric measurements for a more complete picture than either sensor provides alone.
- **Hierarchical architectures** support growth from hundreds to hundreds of thousands of devices.
  - Local gateways aggregate nearby sensor data.
  - Regional controllers manage groups of gateways.
  - Cloud systems provide global coordination and analytics.
- **Fault tolerance** must account for hardware that is costly or difficult to replace.
  - Use redundant sensors and predictive models to maintain functionality with partial failures.
  - Degrade gracefully when some devices become unavailable.
- **Energy efficiency** limits communication and retry budgets.
  - Schedule transmissions predictively.
  - Adapt data rates to conditions.
  - Use cooperative networking to share the communication burden across devices.
- **Applications include:**
  - Smart cities adapting traffic lights to current conditions.
  - Industrial monitoring that predicts equipment failures.
  - Agricultural systems optimizing water usage across large areas.

![IOT Mesh](./assets/iot_mesh.png)

![MQTT and CoAP](./assets/mqtt_coap.png)

![Sensor Fusion](./assets/sensor_fusion.png)

![Hierarchical IoT Architecture](./assets/hierarchical_iot_architecture.png)

### Exercise: IoT and Edge Networking

- **Scenario:** Design communication infrastructure for smart farms spread across a large urban area.
  - Each farm has hundreds of soil-moisture, temperature, and light sensors, plus irrigation actuators.
  - Cellular and Wi-Fi coverage is unreliable; the system must scale while remaining fault-tolerant and energy-efficient.
- **Tasks:**
  - Choose network topologies for individual farms and the overall system, explaining their resilience to unreliable connectivity.
  - Choose between MQTT (Message Queuing Telemetry Transport) and CoAP (Constrained Application Protocol), considering power limits, device counts, topology, and future device types and groups.
  - Explain how farm-level sensor fusion, such as combining soil-moisture and light readings, reduces cloud traffic and improves insight.
- **Provided solution — connect each farm through a self-organizing mesh and gateway:**
  - Sensors relay packets through peers to a local router or gateway that aggregates data before forwarding it upstream.
  - Alternative paths provide redundancy, extend coverage, and adapt to changing farm conditions.
- **Provided solution — favor MQTT for configurable messaging:** Either protocol can be justified, but the lesson emphasizes MQTT's delivery options and scalability.
  - Select QoS (Quality of Service) levels according to delivery needs, balancing reliability against overhead.
    - QoS controls delivery guarantees rather than message priority. See the [MQTT 5.0 standard](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html).
  - TCP (Transmission Control Protocol) provides ordered, reliable transport at additional communication and energy cost.
  - Partition messaging streams by location and use broker clustering to serve groups of farms as the deployment grows.
  - Use local queues for store-and-forward behavior during outages; buffering depends on the client or gateway implementation and session configuration.
- **Provided solution — fuse data and act at the gateway:**
  - Combine sensor readings into targeted information for each farm area instead of forwarding every raw event to the cloud.
  - Detect dry areas locally and trigger a notification or irrigation directly.
  - Reduce upstream transmissions, respond faster, and maintain local autonomy during Internet outages.

![IoT Mesh Example](./assets/iot_mesh_example.png)

![Sensor Fusion Example](./assets/sensor_fusion_example.png)

### Blockchain and Distributed Consensus

- **Distributed consensus** lets independent participants agree on shared state and transaction order without relying on one central decision-maker.
  - Blockchain is one application of consensus, which also applies beyond cryptocurrencies.
  - A centrally operated database requires trust in its operator; a shared ledger distributes validation across participants.
  - Uses discussed include banking, asset management, supply-chain provenance, decentralized file storage, and coordination of autonomous vehicles.
- **A blockchain links blocks through cryptographic hashes:** Each block references the hash of its predecessor.
  - Changing an earlier record changes its hash and invalidates subsequent links.
  - Rewriting accepted history requires rebuilding the affected chain and overcoming the consensus mechanism's security assumptions.
  - Hash linking makes tampering detectable; consensus determines which valid history participants accept. Immutability is conditional, rather than absolute.
- **PoW (Proof of Work)** uses a computational race to select the next block proposer.
  - Bitcoin miners compete to solve cryptographic puzzles, while other nodes validate proposed blocks.
  - Security depends on honest participants controlling sufficient computing power; sustained majority hash power can enable history-reorganization attacks. See the [Bitcoin white paper](https://bitcoin.org/bitcoin.pdf).
  - Competitive computation makes PoW energy-intensive.
- **PoS (Proof of Stake)** bases validator participation and influence on economic stake.
  - Validators propose and validate blocks according to protocol rules; penalties discourage specified forms of misconduct.
  - Avoiding competitive mining greatly reduces energy use; transaction speed and finality depend on the protocol. See [Ethereum's comparison](https://ethereum.org/developers/docs/consensus-mechanisms/pos/pos-vs-pow/).
- **Block proposal and validation are separate responsibilities:** A selected proposer assembles a block, and other participants verify it.
  - Proposer selection can rotate among participants according to the consensus rules.
  - In a supply-chain example, a processor, retailer, or farming cooperative might propose successive blocks.
  - Participants reject records that violate ledger rules; agreement alone cannot establish whether a physical-world provenance claim is truthful.
- **BFT (Byzantine Fault Tolerance)** allows some participants to behave maliciously while the system preserves its stated guarantees.
  - Tolerance depends on the algorithm, voting weight, and network assumptions; there is no universal threshold for all blockchains.
  - For example, Hyperledger Fabric's BFT ordering service tolerates malicious orderers representing less than one-third of the orderer participants. See its [ordering-service documentation](https://hyperledger-fabric.readthedocs.io/en/latest/orderer/ordering_service.html).
- **Choose the participation model and consensus mechanism together:**
  - Private or permissioned ledgers restrict participation to known entities, supporting business governance and potentially more efficient consensus.
  - Public ledgers emphasize open participation and censorship resistance, with trade-offs in efficiency and coordination.
  - Known business partners do not inherently require PoS; choose according to trust assumptions, security, decentralization, performance, energy use, and business requirements.

![Decentralization](./assets/decentralization.png)

![Blockchain](./assets/blockchain.png)

![Proof of Work](./assets/proof_of_work.png)

![Proof of Stake](./assets/proof_of_stake.png)

### Exercise: Blockchain and Distributed Consensus

- **Scenario:** A coffee company wants consumers to verify product provenance from farm to store and assess ethical-sourcing claims.
  - Record transfers among farms, truckers, processing plants, warehouses, and the retailer in a shared ledger.
  - Combine controlled participation with publicly verifiable evidence.
- **Tasks:**
  - Explain why a private blockchain could suit the problem better than a centralized database, focusing on decentralization and immutability.
  - Choose between PoW (Proof of Work) and PoS (Proof of Stake), considering transaction speed and energy consumption.
  - Explain leader election and how distributed validation and redundancy protect against one stakeholder altering the ledger.
- **Provided solution — distribute oversight and preserve an audit trail:**
  - Participants share records instead of relying exclusively on the retailer or its suppliers to report history accurately.
  - Compare transfer records and receipts to detect discrepancies, such as a processor claiming receipt of 21 tons when the farm recorded 20.
  - The ledger preserves accepted transactions as an audit trail; its resistance to rewriting depends on the consensus assumptions.
- **Provided solution — favor PoS over competitive mining:**
  - Avoid PoW's computational and energy costs for this permissioned business network.
  - The lesson proposes allocating stake in proportion to each supplier's involvement, while keeping adoption and verification practical.
  - Define stake allocation and governance carefully so one organization cannot dominate consensus; transaction performance depends on the chosen protocol.
- **Proposed safeguards:** These require explicit protocol and application design.
  - **Leader selection:** Randomized, time-bounded proposal terms limit continuous control by one proposer; other participants still validate blocks.
  - **Economic incentives:** Require collateral and define penalties for verifiable misconduct, as illustrated by [PoS rewards and penalties](https://ethereum.org/developers/docs/consensus-mechanisms/pos/rewards-and-penalties/).
  - **Two-party verification:** Require both sender and receiver to confirm a transfer.
  - **Geographic checks:** Reject transfers whose timing and distance are implausible.
  - **Redundancy and consensus:** Replicate the ledger and reject invalid changes under the protocol's fault assumptions; copies alone do not prevent malicious updates.
- **Verification limits and open design points:**
  - A ledger records agreed claims; it cannot by itself prove ethical sourcing or the truth of physical-world inputs. See the [NIST (National Institute of Standards and Technology) blockchain overview](https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8202.pdf).
  - The supplied solution does not specify how consumers verify evidence from the private ledger or fully define the consensus and stake-allocation rules.

![Proof of Stake Example](./assets/proof_of_stake_example.png)

![Leader Selection](./assets/leader_selection.png)

## Project: Real-Time Financial Fraud Detection -- Solution Design

The final solution is in [`project/README.md`](./project/README.md).

### Project Overview

#### Scenario

You are a software architect at a major financial institution that has migrated most services to a cloud-native architecture. Its aging, batch-driven fraud detection system remains to be modernized. The bank is willing to invest in better fraud detection and in meeting the scenario's upcoming requirements for real-time detection.

Design a high-volume, low-latency financial fraud detection system that:

- Accepts transactions processed by the bank.
- Analyzes and classifies them using an ML (Machine Learning) model.
- Reports results and issues alerts for transactions classified as fraudulent with high confidence.

#### Required Capabilities

- Analyze transactions in real time.
- Capture every transaction that passes through the system and support replay for compliance purposes.
- Support a peak of **1,000 transactions per second**.
- Scale services elastically to meet peak demand without paying for peak capacity continuously.
- Present findings and real-time alerts through a frontend for fraud analysts.
- Include observability and operational alerting.

### Instructions

The original brief allows **Mermaid, D2, or Draw.io** for diagrams. For this implementation, author the diagrams in **Excalidraw first**, then translate them to **Mermaid** and document the solution in [`project/README.md`](./project/README.md).

#### Deliverable

Produce a solution architecture report for a robust, scalable, observable fraud detection system. The report may include:

- Component diagrams showing interactions.
- Data-flow diagrams following a transaction through the system.
- A proposed technology stack with clear justifications.
- A detailed observability plan for distributed tracing, centralized logging, and metrics, including tools and data points.
- An explanation of how service mesh, BFF (Backend for Frontend), caching, and event-driven patterns contribute to scalability, resilience, security, and observability.
- A critical evaluation of design trade-offs and challenges in a financial-services context.

#### Steps

##### 1. Understand the Problem and Requirements

Analyze the scenario and identify the key requirements before choosing technologies.

##### 2. Define Core Microservices

Group related functionality into distinct, loosely coupled microservices. For each service, explain:

- Its responsibility and the requirement it fulfills.
- Its inputs and outputs.
- Its communication with other services and the coupling this introduces.

##### 3. Design Event-Driven Communication

Define the events and flows that connect services through a messaging mechanism. Propose event schemas at an architectural level.

- Identify each key event: what happens, when it happens, and why it matters.
- Name its publishers and consumers.
- Explain any communication that deliberately departs from an event-driven pattern.

##### 4. Architect the Frontend

Design how the frontend fetches data while remaining responsive. Consider performance optimizations.

##### 5. Design Observability

Explain how logs, traces, and metrics are aggregated across the system. Identify operationally important metrics and define reasonable SLOs (Service Level Objectives).

Use the SLOs to determine what must be instrumented. Objectives must be specific, measurable, and objective:

- **Insufficiently specified:** “99% system uptime.”
- **More specific:** “99% of GET calls to the frontend service are completed in less than 200 ms.”

State the measurement window and scope when defining the solution's own objectives.

##### 6. Suggest a Technology Stack

Choose databases, frameworks, and infrastructure for each layer and service. Justify choices against the requirements and trade-offs.

##### 7. Bring the Design Together

Consolidate the decisions into a comprehensive architecture document.

- Include visual aids throughout the report using the selected diagram formats.
- Whenever describing relationships between components or entities, provide a diagram that clearly shows the data flow, event, or other relationship.
- Use enough diagrams to make the architecture understandable without repeating the same content unnecessarily.

##### 8. Critically Evaluate the Design

Explain significant trade-offs, why they are worthwhile, and the rationale for each architectural pattern. Discuss costs and benefits, particularly risks in financial services.

#### Submission Instructions

Develop the report in an editor or word processor, then submit it as a **PDF (Portable Document Format)** for readability across devices.

### Rubric

#### Understanding Microservices Architecture

**Learning outcome:** Identify key system functions and define microservices that fulfill them.

- Discuss the functional decomposition into **at least three distinct functions**.
- Detail service responsibilities, inputs, and outputs.
- Discuss inter-service communication and coupling.

**Learning outcome:** Identify event patterns and use them to drive the microservices design.

- Identify key events and explain what triggers them, when, and why.
- Clearly identify publishers and consumers.
- Explain departures from event-driven communication.
- Define a trigger, usually an event, for **every microservice**.

#### Designing for Observability

**Learning outcome:** Analyze and communicate key performance characteristics.

- Identify **at least three key metrics** based on the system's needs.

**Learning outcome:** Design rich, extensible telemetry that keeps the system maintainable as it grows.

- Include a dedicated observability section.
- Explain how logs and metrics are collected.
- Explain how logs, metrics, and spans are correlated.

#### Designing for Resilience

**Learning outcome:** Identify failure modes and mitigation strategies.

- Identify single points of failure.
- Explain existing or proposed mitigations.
- Describe possible data loss and how lost data would be restored.

**Learning outcome:** Communicate strategies for scaling to meet demand.

Explain how to scale:

- Individual microservices.
- Analytic workloads.
- Event messaging.

Connect these strategies to the technology choices and functional decomposition.

#### Communicating Architectures

**Learning outcome:** Communicate high-level solutions to complex requirements.

- Translate business problems into technical objectives.
- Explain the solution at component level and what each component achieves.
- Justify approaches and patterns, including their costs and benefits.
- Provide high-level guidance rather than prescribing exact message contents or service implementations.

**Learning outcome:** Create meaningful, maintainable architecture diagrams.

Include, at minimum:

1. A solution architecture diagram showing component interactions.
2. An event-flow diagram showing every event type.
3. An end-to-end transaction-flow diagram.

Add other diagrams when they clarify something not already represented.

#### Suggestions to Make the Project Stand Out

- Propose a realistic deployment, including a compute provider and adaptations required by that provider.
- Plan proactively for usage outside normal profiles, such as compliance audits and end-of-financial-year workloads, so the system remains operable during those events.
