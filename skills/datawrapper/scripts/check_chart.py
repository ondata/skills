#!/usr/bin/env python3
"""Check a Datawrapper chart for mistakes the API accepts without an error.

Usage: DATAWRAPPER_API=<token> python3 check_chart.py <chart-id>

Read-only. Exit code: 0 no errors, 1 errors found, 2 could not run.
"""
import csv
import io
import json
import os
import re
import sys
import urllib.error
import urllib.request

API = "https://api.datawrapper.de"
DOCS = "https://www.datawrapper.de/developer/visualizations"
# Undocumented keys Datawrapper writes by itself in every new chart
OWN_KEYS = {"map-type-set", "chart-type-set", "labelFormat"}


def get(url, auth=True):
    headers = {"User-Agent": "datawrapper-skill-check"}
    if auth:
        headers["Authorization"] = "Bearer " + os.environ["DATAWRAPPER_API"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return r.read().decode("utf-8-sig")


def variable(name):
    """Column name -> tooltip variable. Port of Datawrapper's columnNameToVariable."""
    s = re.sub(r"\s+", "_", str(name).lower())
    s = re.sub(r"[^\w-]+", "", s, flags=re.ASCII).replace("-", "_")
    s = re.sub(r"__+", "_", s).strip("_")
    s = re.sub(r"^(\d)", r"_\1", s)
    return re.sub(r"^(and|or|in|true|false)$", r"\1_", s)


def template_variables(template):
    names = set()
    for expr in re.findall(r"\{\{(.*?)\}\}", template or "", flags=re.S):
        expr = re.sub(r"\"[^\"]*\"|'[^']*'", "", expr)
        for m in re.finditer(r"(?<![\w.])[A-Za-z_]\w*", expr):
            if not expr[m.end():].lstrip().startswith("("):
                names.add(m.group())
    return names - {"and", "or", "not", "in", "true", "false", "PI", "E"}


def against_schema(value, schema, path, out):
    if "enum" in schema and value not in schema["enum"]:
        out.append(f"{path} = {json.dumps(value)}: allowed values are {schema['enum']}")
    if isinstance(value, dict) and schema.get("properties"):
        for key, sub in value.items():
            if key in schema["properties"]:
                against_schema(sub, schema["properties"][key], f"{path}.{key}", out)
            elif sub not in (None, "", [], {}) and key not in OWN_KEYS and not isinstance(schema.get("additionalProperties"), dict):
                out.append(f"{path}.{key}: not in the official schema, check on the PNG that it has any effect")


def is_number(s):
    return bool(re.fullmatch(r"-?\d+([.,]\d+)?", s.strip()))


def main(chart_id):
    errors, warnings = [], []
    chart = json.loads(get(f"{API}/v3/charts/{chart_id}"))
    kind, meta = chart["type"], chart["metadata"]
    vis, axes = meta.get("visualize", {}), meta.get("axes") or {}
    print(f"{chart_id}  {kind}  {chart['title']}")

    schema = json.loads(get(f"{DOCS}/{kind}.json", auth=False))
    against_schema(vis, schema["properties"]["visualize"], "visualize", warnings)
    settings(kind, vis, meta, schema["properties"]["visualize"].get("properties", {}), errors, warnings)

    if kind != "locator-map":
        text = get(f"{API}/v3/charts/{chart_id}/data")
        delimiter = max(",;\t|", key=text.split("\n", 1)[0].count)
        rows = list(csv.reader(io.StringIO(text), delimiter=delimiter))
        columns, rows = rows[0], [r for r in rows[1:] if r]

        types = json.loads(get(f"{API}/v3/visualizations"))
        known = next((t.get("axes") or {} for t in types if t["id"] == kind), {})
        for axis, column in axes.items():
            if not column:
                continue
            if known and axis not in known:
                errors.append(f"axes.{axis}: {kind} has no such axis, it has {sorted(known)}")
            for c in column if isinstance(column, list) else [column]:
                if c not in columns:
                    errors.append(f"axes.{axis}: column {c!r} is not in the data, which has {columns}")

        variables = {variable(c): c for c in columns}
        for block in ("tooltip", "clusterTooltip"):
            tip = vis.get(block) or {}
            for field in ("title", "body"):
                for name in sorted(template_variables(tip.get(field)) - set(variables)):
                    errors.append(f"{block}.{field}: {{{{ {name} }}}} is undefined, the whole tooltip will show an error. Available: {sorted(variables)}")

        if kind == "d3-maps-choropleth":
            choropleth(vis, axes, meta, columns, rows, errors, warnings)

    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def settings(kind, vis, meta, props, errors, warnings):
    """Settings that are valid one by one but do nothing, or too much, together."""
    if (vis.get("color-category") or {}).get("map") and "color-by-column" in props and vis.get("color-by-column") is not True:
        errors.append("visualize.color-category.map is set but color-by-column is not true: the default colors stay")
    formats = {k: v for k, v in vis.items() if k.endswith("format") and isinstance(v, str)}
    for column, fmt in (meta.get("data", {}).get("column-format") or {}).items():
        unit = ((fmt or {}).get("number-append") or "").strip()
        for key, value in formats.items():
            if unit and unit in value:
                warnings.append(f"unit {unit!r} both in data.column-format.{column}.number-append and in visualize.{key} = {value!r}: it may print twice")
    if kind == "d3-maps-choropleth" and "municipalities" in str(vis.get("basemap")) and (vis.get("labels") or {}).get("enabled") is not False:
        warnings.append("municipal basemap without labels.enabled = false: place names came out on the PNG anyway, set it explicitly")


def choropleth(vis, axes, meta, columns, rows, errors, warnings):
    missing = [n for n, v in (("axes.keys", axes.get("keys")), ("axes.values", axes.get("values")),
                              ("visualize.basemap", vis.get("basemap")),
                              ("visualize.map-key-attr", vis.get("map-key-attr"))) if not v]
    if missing:
        errors.append(f"not set: {', '.join(missing)}")
        return
    if axes["keys"] not in columns:
        return
    i = columns.index(axes["keys"])
    keys = {r[i].strip() for r in rows if len(r) > i}
    declared = (meta.get("data", {}).get("column-format", {}).get(axes["keys"]) or {}).get("type")
    if keys and all(map(is_number, keys)) and declared != "text":
        errors.append(f"key column {axes['keys']!r} is numeric: set data.column-format.{axes['keys']}.type = \"text\" or the map stays grey")
    try:
        found = json.loads(get(f"{API}/v3/basemaps/{vis['basemap']}/{vis['map-key-attr']}"))
    except urllib.error.HTTPError as e:
        errors.append(f"basemap {vis['basemap']!r} with key {vis['map-key-attr']!r}: HTTP {e.code}")
        return
    regions = {str(v) for v in found["values"]}
    if not keys & regions:
        errors.append(f"no key matches the basemap: data has {sorted(keys)[:5]}, basemap has {sorted(regions)[:5]}")
    elif keys - regions:
        warnings.append(f"{len(keys - regions)} of {len(keys)} keys not in the basemap: {sorted(keys - regions)[:10]}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        sys.exit(0 if sys.argv[1:] in (["-h"], ["--help"]) else 2)
    if not os.environ.get("DATAWRAPPER_API"):
        print("DATAWRAPPER_API is not set", file=sys.stderr)
        sys.exit(2)
    try:
        sys.exit(main(sys.argv[1]))
    except urllib.error.URLError as e:
        print(f"request failed: {e}", file=sys.stderr)
        sys.exit(2)
