# Datawrapper - Data, axes, units

## CSV

- First row: column headers. First column: categories, dates or labels.
- Wide format for most charts: one column per series.
- **`grouped-column-chart` reads the table the other way round**: each row becomes a series (a color) and each column a group on the horizontal axis. With a CSV in the usual form (first column = groups, one column per series) it came out inverted on 2026-12-24, with a legend made of the group names. Fix it with `"metadata": {"data": {"transpose": true}}`, or upload the table already transposed. Look at the PNG: the API gives no warning.
- Regions or cities on a map: one row each, with a column for the readable name (the tooltip needs it).

```
Area,2023,2024,2025
Nord,5.1,4.8,4.4
Centro,7.9,7.2,6.8
```

One row per category (or date) and one value per cell: if a category repeats, aggregate first, by count, sum or mean according to the question. Do not average percentages or rates of groups of different size: recompute them from the totals.

If a line has so many points that the noise hides the trend (daily data over years), aggregate by week or month and say so in the intro.

Clean the data first. No negative values in pies and stacked charts: they distort the total.

## Axes: which column does what

Simple charts work without `axes`: Datawrapper assigns the columns in order. Set them when the order is not enough, and always on maps and scatter plots. The names change with the type, the schema does not list them, `/v3/visualizations` does (see SKILL.md, step 2). Some, read on 2026-12-23:

| Type | Required | Optional |
|---|---|---|
| `d3-bars` | `labels`, `bars` | `groups`, `colors` |
| `d3-bars-grouped`, `d3-bars-split`, `d3-bars-stacked` | `labels`, `bars-multiple` | `groups` |
| `d3-lines`, `d3-area` | `x`, `y` | |
| `d3-range-plot`, `d3-arrow-plot` | `labels`, `start`, `end` | `groups` |
| `d3-pies`, `d3-donuts` | `labels`, `slices` | |
| `d3-scatter-plot` | `x`, `y` | `labels`, `size`, `shape`, `color` |
| `d3-maps-choropleth` | `keys`, `values` | `labels`, `pattern` |
| `d3-maps-symbols` | `lat`, `lon` | `area`, `labels`, `values`, `address` |

```json
{"metadata": {"axes": {"x": "GDP per capita", "y": "Life expectancy", "size": "Population", "color": "Continent", "labels": "Country"}}}
```

Values are column headers, written exactly as in the CSV.

## Column types

Datawrapper guesses if a column is text, number or date. When it guesses wrong (numeric codes, years as headers), declare the type:

```json
{"metadata": {"data": {"column-format": {"istat_code": {"type": "text"}}}}}
```

## Units and number formats

An axis or a label without its unit is wrong. Set the unit on the column:

```json
{
  "metadata": {
    "data": {"column-format": {"Nord": {"type": "number", "number-append": " %"}}},
    "visualize": {"y-grid-format": "0.0", "value-labels-format": "0.0"}
  }
}
```

- Put the unit in one place only. `number-append: " %"` on the column plus a format that already contains it (`"value-label-format": "0 %"`) printed `78 % %` on `d3-bars-stacked` (2026-12-24).
- `describe.number-append` had no visible effect on lines and grouped bars on 2026-12-23: do not count on it.
- Format strings: `0` (integer), `0.0`, `0,0` (thousands), `0.0 %` (a unit can go inside), `0.0a` (1.2k). Which `...-format` properties exist depends on the type: look them up.
- **Percent sign on the axis: `"y-grid-format": "0%"`** (or `0.0%`). In Datawrapper `%` only adds the sign, it does not multiply by 100: 30 becomes `30%` ([docs](https://www.datawrapper.de/docs/custom-number-formats-that-you-can-display-in-datawrapper)). On `grouped-column-chart`, `number-append` on the columns did not reach the axis labels; `y-grid-format: "0%"` did (2026-12-24). Datawrapper writes the unit only on the top label of the axis: that is its style, not an error.
- State the unit in `describe.intro` too.

## Grid lines

`y-grid` and `x-grid` take `"on"`, `"off"` or `"ticks"`. `true` is accepted and **removes** the grid lines (seen on `d3-lines`, 2026-12-23).

## Readability

| Chart | Guide limit | Otherwise |
|---|---|---|
| Columns, grouped bars | about 10 groups | bars, or small multiples |
| Stacked bars | about 8 segments | group the small ones |
| Pie, donut | about 6 slices | group the rest as "Other" |
| Lines | about 5 highlighted | `multiple-lines` |

- The title says what the reader should learn, the intro says what is measured, when, and in which unit.
- Check every claim in the title and intro against the data before exporting: counts, shares, and words that describe a place or group ("inland", "all in the South"). A title that says more than the numbers is the error the reader remembers.
- Lines, dots and ranges may start above zero, but then say it in `annotate.notes` ("The vertical axis does not start at zero"): differences look larger than they are. `custom-range-y: ["0", ""]` starts lines at zero.
- Spell out each abbreviation once, in the intro or in the notes.
- Titles accept inline HTML to color a word like its line: `Unemployment at <span style="color:#c0392b">historic lows</span>`.
