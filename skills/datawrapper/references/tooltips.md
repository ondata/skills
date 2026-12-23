# Datawrapper - Tooltips by API

Custom tooltips exist on three types: `d3-maps-choropleth`, `d3-maps-symbols` and `d3-scatter-plot`. They are fully configurable by API. All the examples were checked on 2026-12-23 with a real mouse on charts made only through the API.

## Working example

Data (`regions.csv`):

```
code,region,cases
9,Toscana,1337.5
12,Lazio,1450
```

Settings:

```json
{
  "metadata": {
    "visualize": {
      "tooltip": {
        "enabled": true,
        "sticky": true,
        "title": "{{ region }}",
        "body": "<b>{{ FORMAT(cases, \"0,0.0\") }}</b> cases<br>{{ cases > 1400 ? \"above\" : \"below\" }} the threshold"
      }
    }
  }
}
```

The reader sees **Toscana**, then **1,337.5** cases, below the threshold. `sticky` keeps the tooltip open after a click.

## Column names become variable names

Inside `{{ }}` you do not write the column name but a variable made from it. The documentation does not explain the rule; it comes from Datawrapper's public code (`columnNameToVariable`): lowercase, spaces and hyphens to `_`, every other character outside `a-z0-9_` removed **including accented letters**, no `_` at the ends, `_` in front of a leading digit, `_` after `and`, `or`, `in`, `true`, `false`.

| Column | Variable |
|---|---|
| `Tasso Grezzo` | `{{ tasso_grezzo }}` |
| `tasso-x` | `{{ tasso_x }}` |
| `Quota (%)` | `{{ quota }}` |
| `Città capoluogo` | `{{ citt_capoluogo }}` |
| `2024` | `{{ _2024 }}` |

Simple column names avoid the problem.

## Pitfalls

- **One undefined variable breaks everything**: the whole tooltip becomes "Woops! There's an error in your tooltip formula: undefined variable: ...". The API gives no error and the PNG does not show it. `scripts/check_chart.py` finds it.
- **`tooltip.fields` is ignored.** Datawrapper's guide "Creating a map" still shows it (`"literacy_rate": "literacy-rate"`), and its example works only because `literacy_rate` is the name Datawrapper derives anyway. On 2026-12-23 a different alias was undefined, and a derived name mapped to another column still showed its own. It is not in the schema either.
- **Numbers are raw** (`1337.5`) unless you use `FORMAT(column, "0,0.0")`, which also follows the chart language (`"language": "it-IT"`, next to `title`, not inside `metadata`). Write a unit outside the braces: `{{ FORMAT(rate, "0.0") }}%`.
- **`%REGION_NAME%`**, the default title on choropleth maps, showed the key (`9`), not the name, with a numeric code as key. Put a column with the names in the data and use it.
- **A column whose name looks like a year** may be read as dates: values such as `2009` came out as "Thu Jan 01 2009". Declare it: `"data": {"column-format": {"2024": {"type": "number"}}}`.

## Formulas

Operators `+ - * / % ^`, comparisons, `condition ? a : b`, and functions such as `FORMAT`, `ROUND`, `UPPER`, `LOWER`, `PROPER`, `CONCAT`. HTML works: `b`, `i`, `br`, `hr`, `table`, `img`, `a`, `span`. Reference: https://www.datawrapper.de/docs/customizing-tooltips

## Other types

- `d3-lines`, `d3-area`, `multiple-lines`, `multiple-columns`, `dual-axis`: the content is fixed. You can set `show-tooltips` (on/off), `tooltip-number-format`, `tooltip-x-format`.
- `waterfall`: `show-tooltips`, `tooltipsTotals`, `tooltipsDifferences`.
- The other charts have no tooltip settings in the schema.

## Check it

1. `python3 scripts/check_chart.py <ID>`: variables against columns.
2. For the final look, hover the map in the editor, `https://app.datawrapper.de/chart/<ID>/visualize`. The map is drawn on a canvas, so events simulated in JavaScript show nothing: a real mouse is needed, yours through a browser tool or the user's.
