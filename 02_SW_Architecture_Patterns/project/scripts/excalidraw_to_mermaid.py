#!/usr/bin/env python3
"""Translate this project's annotated Excalidraw scenes into Mermaid flowcharts.

No third-party packages are required. Scene nodes and arrows carry customData
with stable IDs and original labels; drawing coordinates stay in Excalidraw.
This is a converter for these annotated scenes, not arbitrary Excalidraw files.
"""

import argparse
import json
import re
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
COLORS = {
    "service": "fill:#dbeafe,stroke:#334155,color:#0f172a",
    "store": "fill:#dcfce7,stroke:#334155,color:#0f172a",
    "event": "fill:#fef3c7,stroke:#334155,color:#0f172a",
    "external": "fill:#f1f5f9,stroke:#334155,color:#0f172a",
}


def semantics(path):
    scene = json.loads(path.read_text())
    assert scene["type"] == "excalidraw", path
    nodes, edges = [], []
    for element in scene["elements"]:
        if element.get("isDeleted"):
            continue
        data = element.get("customData", {})
        if data.get("kind") == "node":
            nodes.append(data)
        elif data.get("kind") == "edge":
            edges.append(data)
    ids = {n["semanticId"] for n in nodes}
    assert len(ids) == len(nodes) and nodes, f"Duplicate or missing nodes: {path}"
    for edge in edges:
        assert edge["source"] in ids and edge["target"] in ids, edge
    return nodes, edges


def label(text):
    return text.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br/>")


def translate(path):
    nodes, edges = semantics(path)
    direction = "TB" if path.name[:2] in {"01", "02", "03", "04"} else "LR"
    lines = [f"%% Translated from {path.name}; preserve semantic IDs and relationships.", f"flowchart {direction}"]
    for n in nodes:
        lines.append(f'    {n["semanticId"]}["{label(n["label"])}"]:::{n["category"]}')
    for e in edges:
        lines.append(f'    {e["source"]} -->|"{label(e["label"])}"| {e["target"]}')
    for kind, style in COLORS.items():
        lines.append(f"    classDef {kind} {style}")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check translation and README parity without changing files.")
    args = parser.parse_args()
    readme_path = PROJECT / "README.md"
    readme = readme_path.read_text() if readme_path.exists() else ""
    count = 0
    for scene in sorted((PROJECT / "diagrams").glob("*.excalidraw")):
        content = translate(scene)
        target = scene.with_suffix(".mmd")
        slug = scene.stem
        pattern = rf"(<!-- diagram:{re.escape(slug)} -->\n```mermaid\n).*?(```\n<!-- /diagram:{re.escape(slug)} -->)"
        if args.check:
            assert target.read_text() == content, f"Stale Mermaid: {target}"
            match = re.search(pattern, readme, re.S)
            assert match and match.group(0) == f"<!-- diagram:{slug} -->\n```mermaid\n{content.rstrip()}\n```\n<!-- /diagram:{slug} -->", f"Stale README diagram: {slug}"
        else:
            target.write_text(content)
            readme = re.sub(pattern, lambda m: m.group(1) + content + m.group(2), readme, flags=re.S)
        count += 1
    assert count == 6, f"Expected six diagram views, found {count}"
    if not args.check and readme_path.exists():
        readme_path.write_text(readme)
    print(f'{"Verified" if args.check else "Translated"} {count} Excalidraw scenes; Mermaid and README labels and relationships match.' if args.check else f'Translated {count} Excalidraw scenes to Mermaid.')


if __name__ == "__main__":
    main()
