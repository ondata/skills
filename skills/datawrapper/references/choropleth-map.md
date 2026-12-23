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

Set these first, export, and see that the colors vary. Then add colors, tooltip and texts.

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

Common ones, read on 2026-12-23:

| Area | `basemap` | `map-key-attr` |
|---|---|---|
| Italy, regions | `italy-regions` | `COD_REG`, `DEN_REG` |
| Italy, provinces | `italy-provinces-2025` | `COD_PROV`, `SIGLA`, `DEN_UTS` |
| Italy, municipalities | `italy-municipalities-2025` | `PRO_COM`, `COMUNE` |
| Italy, municipalities of a region | `italy-sicilia-municipalities`, ... | `PRO_COM`, `COMUNE` |
| Italy, NUTS | `italy-nuts2-2024`, `italy-nuts3-2024` | `NUTS_ID` |
| Europe, NUTS | `europe-nuts1-2024`, `europe-nuts2-2024`, `europe-nuts3-2024` | `NUTS_ID` |
| World | `world-2019` | `DW_STATE_CODE`, `ISO_2`, `DW_NAME` |
| United States | `us-states` | `id`, `NAME_ABBR`, `NAME` |

Prefer codes to names: `PRO_COM` rather than `COMUNE`, because names repeat and are spelled differently. Italian codes in a basemap have no leading zeros. Municipalities and provinces change over time: pick the map of the same year as the data.

## Only part of a map

There is no basemap for every area: for the provinces of one region, use the national map, upload only the rows you need, and crop.

```json
{"metadata": {"visualize": {"hide-empty-regions": true, "mapView": "crop"}}}
```

## Colors, legend and tooltip

- Color scale: [colors.md](colors.md). Remember that `colorscale.colors` draws the scale, `palette` alone does not.
- Legend: `legends.color`, with `enabled`, `titleEnabled`, `title`. Set `enabled` explicitly and put the unit in the title.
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
