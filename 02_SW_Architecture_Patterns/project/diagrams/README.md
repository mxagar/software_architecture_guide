# Diagram sources and maintenance

These six views were authored as native Excalidraw scenes before being translated into Mermaid. The `.excalidraw.svg` files were exported with Excalidraw; the `.mermaid.svg` files were rendered from the translated `.mmd` sources. The project report embeds the Mermaid definitions directly.

| View | Excalidraw source | Excalidraw preview | Mermaid source | Mermaid preview |
|---|---|---|---|---|
| Solution architecture | [Edit](01-architecture.excalidraw) | [SVG](01-architecture.excalidraw.svg) | [Source](01-architecture.mmd) | [SVG](01-architecture.mermaid.svg) |
| Domain events | [Edit](02-events.excalidraw) | [SVG](02-events.excalidraw.svg) | [Source](02-events.mmd) | [SVG](02-events.mermaid.svg) |
| Transaction flow | [Edit](03-transaction.excalidraw) | [SVG](03-transaction.excalidraw.svg) | [Source](03-transaction.mmd) | [SVG](03-transaction.mermaid.svg) |
| Replay and recovery | [Edit](04-replay.excalidraw) | [SVG](04-replay.excalidraw.svg) | [Source](04-replay.mmd) | [SVG](04-replay.mermaid.svg) |
| Observability | [Edit](05-observability.excalidraw) | [SVG](05-observability.excalidraw.svg) | [Source](05-observability.mmd) | [SVG](05-observability.mermaid.svg) |
| Deployment | [Edit](06-deployment.excalidraw) | [SVG](06-deployment.excalidraw.svg) | [Source](06-deployment.mmd) | [SVG](06-deployment.mermaid.svg) |

Open a `.excalidraw` file through **Open** in Excalidraw or an editor extension. All boxes, text, and arrows are editable; these are not flattened images. Blue boxes are services, green boxes are persistent stores, amber boxes are events or event infrastructure, and gray boxes are external actors or boundaries. An arrow expresses the labeled relationship; request/response transport can carry responses in the opposite direction.

Each node and arrow includes `customData` with its stable semantic ID, label, and relationship endpoints. Excalidraw supplies the editable layout; Mermaid uses automatic layout. Layout coordinates need not match, but component labels, event labels, and relationship directions must match.

After changing labels or relationships in Excalidraw, update the corresponding `customData` as well. New nodes and arrows must receive this metadata. The converter reads that metadata; moving shapes alone needs no metadata changes. Export updated Excalidraw SVGs from the editor, then regenerate the Mermaid sources and embedded README diagrams:

```bash
python3 02_SW_Architecture_Patterns/project/scripts/excalidraw_to_mermaid.py
python3 02_SW_Architecture_Patterns/project/scripts/verify_design.py
```

Render the `.mmd` files with a Mermaid-capable Markdown viewer or renderer when refreshing the `.mermaid.svg` previews. Re-export the PDF after substantive changes. The structural check verifies sources and embedded diagrams; a Mermaid renderer is still needed to verify syntax and refresh visual exports.
