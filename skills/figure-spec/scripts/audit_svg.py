#!/usr/bin/env python3
"""Offline structural checks for an authored scientific SVG.

Exit 0: automated checks passed, possibly with review items.
Exit 1: a structural check failed. Exit 2: invalid or unannotated input.
This does not render SVG, verify visible arrows, or certify journal compliance.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

SVG = "http://www.w3.org/2000/svg"
XLINK = "{http://www.w3.org/1999/xlink}href"


def local(tag):
    return tag.rsplit("}", 1)[-1]


def normalize(text):
    return " ".join(text.split())


def expected_graph(value):
    if not isinstance(value, dict):
        raise ValueError("relationship record must be an object")
    nodes, edges = value.get("nodes"), value.get("edges")
    if not isinstance(nodes, list) or not nodes or not isinstance(edges, list):
        raise ValueError("nonempty nodes and an edges array are required")
    result = {}
    for node in nodes:
        if not isinstance(node, dict):
            raise ValueError("each node must be an object")
        key, label = node.get("id"), node.get("label")
        if not isinstance(key, str) or not key.strip() or key in result:
            raise ValueError("node IDs must be unique nonempty strings")
        if not isinstance(label, str) or not label.strip():
            raise ValueError("node labels must be nonempty strings")
        result[key] = normalize(label)
    directed = []
    for edge in edges:
        if not isinstance(edge, dict):
            raise ValueError("each edge must be an object")
        a, b, relation = edge.get("from"), edge.get("to"), edge.get("relation")
        if not all(isinstance(x, str) and x.strip() for x in (a, b, relation)):
            raise ValueError("edges require string from, to and relation")
        if a not in result or b not in result:
            raise ValueError("edge endpoint absent from nodes")
        directed.append((a, b, normalize(relation)))
    if len(set(directed)) != len(directed):
        raise ValueError("duplicate expected relations")
    return result, Counter(directed)


def audit(svg: str, expected=None, vector_only=False):
    result = {
        "status": "passed", "failures": [], "review": [],
        "checked": [], "limits": [
            "Metadata does not prove visible arrow direction or scientific truth.",
            "No rendering, glyph measurement, collision or contrast checks were run.",
            "A passed structural check is not a publication-readiness certificate.",
        ],
    }

    def fail(code, detail):
        result["failures"].append({"code": code, "detail": detail})

    if re.search(r"<!\s*(DOCTYPE|ENTITY)\b", svg, re.I):
        raise ValueError("DTD and entity declarations are not supported")
    root = ET.fromstring(svg)
    if root.tag != "{" + SVG + "}svg":
        raise ValueError("expected an SVG root with SVG namespace")
    values = re.split(r"[\s,]+", root.get("viewBox", "").strip())
    try:
        box = [float(v) for v in values]
    except ValueError:
        box = []
    if len(box) != 4 or not all(math.isfinite(v) for v in box) or min(box[2:]) <= 0:
        fail("viewbox", "viewBox needs finite x, y and positive width and height")
    ids, nodes, edges, images = [], {}, [], 0
    all_elements = list(root.iter())
    parents = {child: parent for parent in all_elements for child in parent}
    for e in all_elements:
        name = local(e.tag)
        if e.get("id"):
            ids.append(e.get("id"))
        if name in ("script", "foreignObject", "style"):
            fail("active_or_unsupported_content", name)
        if any(k.lower().startswith("on") for k in e.attrib):
            fail("event_handler", name)
        for key, val in e.attrib.items():
            if local(key) in ("href", "src"):
                if not val.startswith(("#", "data:")):
                    fail("external_resource", val)
            if "url(" in val.lower():
                for target in re.findall(r"url\(\s*['\"]?([^)'\"\s]+)", val, re.I):
                    if not target.startswith("#"):
                        fail("external_resource", target)
        if name == "image":
            images += 1
        key = e.get("data-node-id")
        if key is not None:
            # Nested annotated nodes make label ownership ambiguous.
            parent = parents.get(e)
            while parent is not None:
                if parent.get("data-node-id") is not None:
                    fail("nested_nodes", key)
                    break
                parent = parents.get(parent)
            if not key.strip() or key in nodes:
                fail("duplicate_node", key)
            labels = ["".join(t.itertext()) for t in e.iter()
                      if local(t.tag) == "text"]
            if not labels:
                fail("node_without_live_text", key)
            nodes[key] = normalize(" ".join(labels))
        fields = [e.get("data-from"), e.get("data-to"), e.get("data-relation")]
        if any(x is not None for x in fields):
            if not all(isinstance(x, str) and x.strip() for x in fields):
                fail("edge_metadata", str(fields))
            else:
                edges.append((fields[0], fields[1], normalize(fields[2])))
    duplicates = sorted(k for k, n in Counter(ids).items() if n > 1)
    if duplicates:
        fail("duplicate_svg_ids", duplicates)
    if images:
        item = {"code": "image_objects", "detail": f"{images} image objects need provenance and editability review"}
        if vector_only:
            fail("vector_only", item["detail"])
        else:
            result["review"].append(item)
    result["image_objects"] = images
    result["checked"].extend(["viewbox", "resource_references", "ids", "image_objects"])
    if expected is not None:
        want_nodes, want_edges = expected_graph(expected)
        if not nodes:
            result["status"] = "not_auditable"
            result["review"].append({"code": "no_annotations", "detail": "semantic nodes are not annotated"})
        else:
            if nodes != want_nodes:
                fail("node_labels", {"expected": want_nodes, "found": nodes})
            if Counter(edges) != want_edges:
                fail("directed_relations", {"expected": list(want_edges.elements()), "found": edges})
            result["checked"].append("node_and_directed_relation_metadata")
    else:
        result["review"].append({"code": "no_expected_graph", "detail": "scientific relationships were not compared"})
    if result["failures"]:
        result["status"] = "failed"
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    parser.add_argument("--expected", type=Path)
    parser.add_argument("--vector-only", action="store_true")
    args = parser.parse_args(argv)
    try:
        expected = json.loads(args.expected.read_text(encoding="utf-8-sig")) if args.expected else None
        result = audit(args.svg.read_text(encoding="utf-8-sig"), expected, args.vector_only)
    except (OSError, ValueError, ET.ParseError) as exc:
        print(json.dumps({"status": "not_auditable", "error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return {"passed": 0, "failed": 1, "not_auditable": 2}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
