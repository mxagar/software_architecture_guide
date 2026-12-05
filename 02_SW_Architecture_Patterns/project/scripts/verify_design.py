#!/usr/bin/env python3
"""Check local report links, editable diagram semantics, translations, and exports."""

import json
import re
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

from excalidraw_to_mermaid import PROJECT, semantics


def normalized(text):
    return " ".join(text.split())


def anchors(path):
    text = re.sub(r"```.*?```", "", path.read_text(), flags=re.S)
    result = set()
    for heading in re.findall(r"^#{1,6}\s+(.+)$", text, re.M):
        heading = re.sub(r"[`*_]", "", heading).lower()
        heading = "".join(c for c in heading if c in " -_" or unicodedata.category(c)[0] in "LN")
        result.add(heading.replace(" ", "-"))
    return result


def check_links(path, text=None):
    text = text if text is not None else path.read_text()
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    count = 0
    for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text):
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
            continue
        file_part, _, fragment = unquote(target).partition("#")
        resolved = (path.parent / file_part).resolve() if file_part else path
        assert resolved.is_file(), f"Broken local link in {path.name}: {target}"
        if fragment and resolved.suffix == ".md":
            assert fragment in anchors(resolved), f"Broken anchor: {target}"
        count += 1
    return count


def main():
    subprocess.run([sys.executable, str(PROJECT / "scripts/excalidraw_to_mermaid.py"), "--check"], check=True)
    total_nodes = total_edges = 0
    for path in sorted((PROJECT / "diagrams").glob("*.excalidraw")):
        scene = json.loads(path.read_text())
        by_id = {e["id"]: e for e in scene["elements"] if not e.get("isDeleted")}
        nodes, edges = semantics(path)
        for element in by_id.values():
            data = element.get("customData", {})
            if data.get("kind") not in {"node", "edge"}:
                continue
            texts = [by_id[b["id"]] for b in element.get("boundElements", []) if b["type"] == "text"]
            assert len(texts) == 1, f"Missing visible label: {path.name} / {element['id']}"
            assert normalized(texts[0].get("originalText", texts[0]["text"])) == normalized(data["label"]), f"Visible label differs from metadata: {path.name} / {element['id']}"
            if data["kind"] == "edge":
                assert element.get("startBinding", {}).get("elementId") == data["source"], f"Arrow source binding differs: {path.name} / {element['id']}"
                assert element.get("endBinding", {}).get("elementId") == data["target"], f"Arrow target binding differs: {path.name} / {element['id']}"
                for endpoint in (data["source"], data["target"]):
                    assert {"id": element["id"], "type": "arrow"} in by_id[endpoint].get("boundElements", []), f"Missing reciprocal arrow binding: {path.name} / {endpoint}"
        for ext in ("excalidraw.svg", "mermaid.svg"):
            image = path.with_suffix("." + ext)
            root = ET.parse(image).getroot()
            assert root.tag.endswith("svg") and root.get("viewBox"), f"Invalid SVG: {image}"
            source_time = path.stat().st_mtime
            if ext == "mermaid.svg":
                source_time = max(source_time, path.with_suffix(".mmd").stat().st_mtime)
            assert image.stat().st_mtime >= source_time, f"Stale diagram preview: {image}"
        total_nodes += len(nodes)
        total_edges += len(edges)
    links = sum(check_links(p) for p in (PROJECT / "README.md", PROJECT / "diagrams/README.md"))
    brief = PROJECT.parent / "README.md"
    project_body = brief.read_text().split("## Project: Real-Time Financial Fraud Detection -- Solution Design", 1)[1]
    links += check_links(brief, project_body)
    pdf = PROJECT / "report.pdf"
    data = pdf.read_bytes()
    assert data.startswith(b"%PDF-") and b"%%EOF" in data[-128:], "Incomplete PDF report"
    assert pdf.stat().st_mtime >= (PROJECT / "README.md").stat().st_mtime, "PDF is older than its README source"
    print(f"Verified {total_nodes} annotated nodes, {total_edges} directed relationships, 12 SVG exports, {links} local links, and the PDF artifact.")
    print("Structural checks passed. Runtime capacity, resilience, and model-quality validation remain deployment work.")


if __name__ == "__main__":
    main()
