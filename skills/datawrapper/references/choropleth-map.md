# Datawrapper - Choropleth map

`d3-maps-choropleth` colors regions by a value. Use rates or shares: absolute counts mostly show where people live. General steps are in SKILL.md; here is what is specific.

## The four required settings

```json
{
  "metadata": {
    "data": {"column-format": {"cod_reg": {"type": "text"}}},
    "axes": {"keys": "cod_reg", "values": "tasso"},
    "visualize": {"basemap": "italy-regions", "map-key-attr": "COD_REG"}
  }
}
```

| Setting | Meaning |
|---|---|
| `axes.keys` | CSV column with the region codes |
| `axes.values` | CSV column with the numbers |
| `basemap` | map id |
| `map-key-attr` | property of the map to match with `axes.keys` |

Set these first, export, and see that the colors vary (this technical export does not count among the corrections of step 5). Then add colors, tooltip and texts.

**Numeric codes** (`COD_REG`, `PRO_COM`): declare the key column as text, as above, or the whole map stays grey with no error. The axis `keys` accepts only text.

## Find the map and its key

There are thousands of maps (4,879 on 2026-12-23).

```bash
curl -s https://api.datawrapper.de/v3/basemaps -H "Authorization: Bearer $DATAWRAPPER_API" | jq -r '.[] | "\(.id): \([.keys[].value] | join(", "))"' | grep -i ital
```

Then see which codes a key contains, and compare them with the data:

```bash
curl -s https://api.datawrapper.de/v3/basemaps/italy-regions/COD_REG -H "Authorization: Bearer $DATAWRAPPER_API" | jq -c '.values[:10]'
```

Before creating the chart, compare **all** the codes of the data with those of the map, in both directions: the two lists must differ only where you expect it.

Common ones, read on 2026-12-23:

| Area | `basemap` | `map-key-attr` |
|---|---|---|
| Italy, regions | `italy-regions` | `COD_REG`, `DEN_REG` |
| Italy, provinces | `italy-provinces-2025` | `COD_PROV`, `SIGLA`, `DEN_UTS` |
| Italy, municipalities | `italy-municipalities-2025` | `PRO_COM`, `COMUNE` |
| Italy, municipalities of a region | `italy-sicilia-municipalities`, ... | `PRO_COM`, `COMUNE` |
| Italy, NUTS (for Eurostat codes such as `ITC4C`; NUTS 3 = provinces) | `italy-nuts2-2024`, `italy-nuts3-2024` | `NUTS_ID` |
| Europe, NUTS | `europe-nuts1-2024`, `europe-nuts2-2024`, `europe-nuts3-2024` | `NUTS_ID` |
| Europe, countries | `europe-sovereign-states` | `ISO_2_SOV`, `ISO_3_SOV` |
| World | `world-2019` | `DW_STATE_CODE`, `ISO_2`, `DW_NAME` |
| United States | `us-states` | `id`, `NAME_ABBR`, `NAME` |

**Eurostat country codes** differ from ISO in two cases: `EL` is `GR`, `UK` is `GB`. Remove the aggregates (`EU27_2020`, `EA20`, ...), and check what the basemap lacks: `europe-sovereign-states` has no Georgia.

Prefer codes to names: `PRO_COM` rather than `COMUNE`, because names repeat and are spelled differently. Italian codes in a basemap have no leading zeros. Municipalities and provinces change over time: pick the map of the same year as the data.

## Two categories (yes/no)

To color regions by a yes/no, use a numeric column with 0 and 1, a discrete scale with custom stops and custom legend labels. Seen working on 2026-12-24 on `italy-municipalities-2025`:

```json
{"metadata": {"visualize": {
  "colorscale": {"mode": "discrete", "stops": "custom", "customStops": [0, 0.5, 1], "stopCount": 2,
    "colors": [{"color": "#d9572b", "position": 0}, {"color": "#dcdcdc", "position": 1}]},
  "legends": {"color": {"enabled": true, "labels": "custom", "customLabels": ["No", "Yes"]}}
}}}
```

Keep a text column (`Sì`/`No`) next to the 0/1 for the tooltip.

## A readable static map of many small regions

On a municipal map (about 7,900 polygons) the white borders cover the small, dense municipalities, and a whole area looks white. Neither the schema nor the theme has a setting for border width or color (checked 2026-12-24). Two things worked:

- **Light neutral for the background category, a strong color only for the subject.** With dark blue against orange, the borders made the North look white; with `#dcdcdc` for "with" and `#d9572b` for "without", the white border blends into the grey and only the orange stands out. Put the subject of the title in the strong color. The price: `#dcdcdc` on white has a contrast of 1.37:1, below the 3:1 of the accessibility rules. A grey that passes (`#949494`, with `#7a1f05` for the subject) brought the white borders back and the map was harder to read (2026-12-24). If the map must comply, use the passing pair, or a provincial map; in any case offer the data as a table or download.
- **Export with an explicit height.** With `height=auto` a wider image did not make the map bigger: only the margins grew. `width=900&height=1300&zoom=2` gave a map about twice as large, with the same thin borders. Raising `zoom` alone scales the borders too.

A provincial map of the same data (share per province) is a good companion: it shows the pattern that the municipal map shows only as texture.

## Place labels

On `italy-municipalities-2025` the PNG came out full of town names, even though the schema gives `labels.enabled` as `false` by default (2026-12-24). On a dense map they hide the data: switch them off explicitly.

```json
{"metadata": {"visualize": {"labels": {"enabled": false, "places": []}}}}
```

## Names and values on the map

Checked on `europe-sovereign-states`, 40 countries, on 2027-01-01. `check_chart.py` cannot see any of this: it gave no warnings on a map that could not be read.

**First decide how many labels** (SKILL.md, "Decide how much to show"). Forty countries fit at 800 px with work; a hundred provinces do not. With many regions, label only the ones the message names and the extremes: on 107 Italian provinces, 7 labels at 800 px and 5 on a phone were clear. There, start from labels outside the map with a line: even a large province cut a white label.

**Then ask of every label: can the reader tell which region it belongs to?** A bare number fails when it is wider than its region, sits across a border or floats in the sea. Write the name with the value.

In order of preference: inside the region; inside, smaller (9-10 px); on empty space with a short line; on empty space with a line that crosses one region; no label. Text on top of another region is never an option, even with a line: it reads as the value of that region.

**Automatic labels** (`labels.type: "column"`, column in `axes.labels`) are enough when all regions are large. With small ones, neither setting works: `avoid-label-overlap: true` silently dropped five countries, `false` printed numbers over each other and over the neighbors.

**With small regions, use `text-annotations` for all labels** and set `labels.enabled` to `false`. On a map, `position` takes longitude as `x` and latitude as `y`; `text` accepts `<br>` and `<b>`. General syntax: [annotations.md](annotations.md).

```json
{"metadata": {"visualize": {
  "labels": {"enabled": false, "places": []},
  "text-annotations": [
    {"id": "label0000A", "text": "Poland<br><b>89</b>", "position": {"x": 19.3, "y": 52.3}, "align": "mc", "size": 12, "color": "#1a1a1a", "bg": false, "mobileFallback": false, "connectorLine": {"enabled": false}},
    {"id": "label0000B", "text": "Malta <b>113</b>", "position": {"x": 14.4, "y": 35.9}, "dx": -63, "dy": 0, "align": "mc", "size": 12, "color": "#1a1a1a", "bg": false, "showMobile": false, "mobileFallback": false, "connectorLine": {"enabled": true, "type": "straight", "arrowHead": false, "stroke": 1, "targetPadding": 0}}
  ]
}}}
```

**Where to anchor.** Do not guess coordinates: the basemap has a point for each region, `cx` (longitude) and `cy` (latitude). On `italy-nuts3-2024` and `europe-sovereign-states` all of them fall inside their region (checked 2027-01-01). Move it only if the text needs a wider part of the region.

```bash
curl -s "https://api.datawrapper.de/v3/basemaps/italy-nuts3-2024" -H "Authorization: Bearer $DATAWRAPPER_API" | jq -r '.content.objects[].geometries[]?.properties | select(.cx) | [.NUTS_ID, .cx, .cy] | @tsv'
```

- **The label fits in the region**: put it inside, centered (`align: "mc"`), in white on dark classes. White text that spills over the border is lost on a pale neighbor or on the background. If it spills a little, give it an outline in the color of its own region, with an inline style in `text`: `<span style=\"text-shadow:-1px -1px 1px #7f2409,1px -1px 1px #7f2409,-1px 1px 1px #7f2409,1px 1px 1px #7f2409\">Switzerland<br><b>155</b></span>` (seen working in the PNG on 2027-01-01, with offsets from -2 to 2 px in every direction for a solid outline). Do not use `bg: true` for this: its white outline hid most of a small region. If it spills a lot, move it out.
- **It does not fit**: put it in the sea (mind the small islands) or in an empty area, with a connector line that ends inside the region. Use this rather than numbers explained in a legend, which send the reader back and forth and look like values.
- **Short distance, no line**: when the text is close to its point the line is not drawn, and the label seems to belong to whatever is under it.
- **Lines**: keep them short and over the sea or empty areas. They must not cross other labels. Cross another region only when there is no free space nearby, and never with two parallel lines: they draw the eye to a region they are not about. When the point falls within the width or the height of the text, the line is vertical or horizontal; otherwise it is slanted. Check the order of nearby labels so that lines do not cross each other. For lighter lines, `"stroke": 0.5` was drawn in the PNG (2027-01-01), although the documentation allows only 1, 2 and 3; 0.7 thinned only the slanted ones.
- **Phones**: the point follows the map, but `dx`, `dy` and the text size are in pixels and stay the same, so a layout is right for one width only. The phone version was used at 380 px, the desktop one from 460 up (the exact threshold was not looked for). Make two sets: all the labels with `showMobile: false`, and a shorter set for the phone, with its own `dx`, `dy` and `size`, with `showDesktop: false`:

```json
{"metadata": {"visualize": {"text-annotations": [
  {"id": "desk00001A", "text": "Rome<br><b>+29%</b>", "position": {"x": 12.5, "y": 41.9}, "dx": -55, "dy": 45, "align": "mc", "size": 13, "showMobile": false, "mobileFallback": false, "connectorLine": {"enabled": true, "type": "straight", "arrowHead": false, "stroke": 1, "targetPadding": 0}},
  {"id": "phone0001A", "text": "Rome<br><b>+29%</b>", "position": {"x": 12.5, "y": 41.9}, "dx": -55, "dy": 25, "align": "mc", "size": 12, "showDesktop": false, "mobileFallback": false, "connectorLine": {"enabled": true, "type": "straight", "arrowHead": false, "stroke": 1, "targetPadding": 0}}
]}}}
```

Export at the final width, at `width=380` and, if the map will be embedded, at the widths in between: at 460 px the PNG still used the desktop labels, and at 460-700 px labels placed for 800 collided (2027-01-01). Look at every label in each. Zoom in on the crowded areas: collisions are easy to miss on the whole map.

## Codes from another year

When the data and the basemap are from different years, codes do not match even for municipalities that did not change: from 1 January 2026 all Sardinian municipalities have new ISTAT codes, so 2026 data on `italy-municipalities-2025` left 380 of them grey. Bridge through a code that does not change, such as the cadastral code (`COD_CATASTO` in ISTAT's lists at the two dates), and give merged municipalities a row for each old code. Then `check_chart.py` should list only the few regions really missing from the map.

## Only part of a map

There is no basemap for every area: for the provinces of one region, use the national map, upload only the rows you need, and crop.

```json
{"metadata": {"visualize": {"hide-empty-regions": true, "mapView": "crop"}}}
```

## Colors, legend and tooltip

- Color scale: [colors.md](colors.md). Remember that `colorscale.colors` draws the scale, `palette` alone does not.
- Legend: `legends.color`, with `enabled`, `titleEnabled`, `title`. Set `enabled` explicitly and put the unit in the title. For your own class names, `labels: "custom"` and `customLabels`, one per class; write the spaces inside each name as non-breaking (`\u00a0`), or an entry can break in two at 380 px.
- Map size: `max-map-height` is 650 px by default and can keep a tall map small at 800 px: raise it (750-900).
- If the title names an area ("the South"), the reader must see where it is: say in the notes which regions it includes, and make it visible if you can, with a label or an annotation.
- Tooltip: [tooltips.md](tooltips.md). Put the region name in a CSV column, so the title can be `{{ regione }}`.

## When something is wrong

`python3 scripts/check_chart.py <ID>` finds the first four.

| What you see | Cause | Fix |
|---|---|---|
| One color everywhere, "Refine" empty in the editor | `axes.keys` or `axes.values` missing | set them |
| All grey, numeric codes | key column read as numbers | declare it as text |
| All grey, or most of it | codes do not match the map | check `map-key-attr` and the codes |
| Tooltip with "Woops!" | undefined variable | [tooltips.md](tooltips.md) |
| Some regions grey | no data, or codes of another year | expected, change map, or hide them (see "Only part of a map") |
| Colors do not change | only `palette` was set | set `colors` |
