# Datawrapper - Colors

## Colors per series or category

| Property | Where | Use |
|---|---|---|
| `base-color` | most charts | one color for everything |
| `color-category.map` | charts with series or categories | `{"name": "#hex"}` |
| `color-by-column` | bars, columns, pies, dots, scatter | must be `true` for the map to work, where the type has it |

```json
{
  "metadata": {
    "visualize": {
      "color-by-column": true,
      "color-category": {"map": {"Sud": "#c0392b", "Nord": "#2980b9"}}
    }
  }
}
```

- On `d3-bars`, `d3-bars-grouped` and `d3-bars-stacked`, `color-category.map` without `color-by-column: true` changes nothing (seen 2026-12-23, stacked on 2026-12-24): the default palette stays, with no error. `d3-lines`, `d3-area`, `multiple-lines` and `stacked-column-chart` do not have `color-by-column`: the map is enough.
- The names must match exactly. With several series they are the column headers; with one series they are the values of the column in `axes.colors` (on `d3-bars`, for example, `"axes": {"labels": "Area", "bars": "2025", "colors": "Area"}`).
- `custom-colors` (`{"name": "#hex"}`) is an older, undocumented form. It still worked on lines, bars and grouped bars on 2026-12-23. Prefer the documented one.

## Color scale of maps

`colorscale` colors regions or symbols by value.

```json
{
  "metadata": {
    "visualize": {
      "colorscale": {
        "mode": "discrete",
        "stops": "quantiles",
        "stopCount": 5,
        "palette": 1,
        "colors": [
          {"color": "#fcfcbe", "position": 0},
          {"color": "#e45563", "position": 0.5},
          {"color": "#2c1160", "position": 1}
        ]
      }
    }
  }
}
```

- **`colors` is what draws the scale.** `palette` alone changed nothing (seen 2026-12-23): it only tells the editor which palette is selected. Any list of colors works, from `position` 0 to 1.
- `mode`: `continuous` or `discrete`. For discrete classes, `stops`: `equidistant`, `quantiles`, `pretty`, `natural`, or `custom` with `customStops`.
- Continuous shows the overall pattern; discrete is easier to read against the legend, and right when a threshold matters (`stops: "custom"`).
- Diverging scales: set `rangeCenter` to the neutral value.

To start from the palettes of the default theme:

```bash
curl -s "https://api.datawrapper.de/v3/themes/datawrapper?extend=true" -H "Authorization: Bearer $DATAWRAPPER_API" | jq -c '.data.colors.gradients | to_entries[]'
```

On 2026-12-23 there were nine: 0 green-blue, 1 yellow-purple, 2 yellow-blue, 3 yellow-green, 4 pink-purple, 5 yellow-dark blue, then three diverging: 6 brown-teal, 7 pink-green, 8 red-blue. The first color is often close to white: if the user asks for "yellow", use a stronger one.

## A palette for the number of series

When the user has no brand colors, start from these. They come from the open source project Graph Italia; of its palettes, these are the best for each number when measured for normal vision, deuteranopia and protanopia, with at least 3:1 on white (2026-12-24).

| Series | Colors |
|---|---|
| 1 | `#0066CC` |
| 2 | `#0066CC` `#CC7A00` |
| 3 | `#0066CC` `#B32D43` `#CC7A00` |
| 4 | `#0066CC` `#4392E0` `#CC7A00` `#B32D43` |
| 5 | the four above and `#737373` |

The margin shrinks as colors are added: with four or five, use direct labels too. Beyond five, highlight a few series and leave the rest gray, or use small multiples.

`scripts/check_chart.py` measures the colors you set: it warns when two are hard to tell apart, also with color blindness, and when one is too pale on white. Do not judge this by eye. It finds colors that are nearly the same, so no warning does not prove that they are easy to tell apart: two dark blues can pass.

## Choosing

- Few strong colors: highlight what the title talks about, leave the rest gray.
- Sequential scale for low to high, diverging only when there is a meaningful middle.
- Do not rely on red against green. For a diverging scale, blue - light grey - orange (`#2166ac`, `#dddddd`, `#d9572b`) kept its two ends well apart in simulations of deuteranopia and protanopia; green - yellow - orange, which some guides suggest, did not: the ends became much more alike with deuteranopia and almost the same color with protanopia (2026-12-24). Check both forms, not just one.
- Do not rely on color alone, but do not give every line its own color, dash and symbol either: it is noise. Direct labels, plus a different dash for lines that share a color, are enough. More in [accessibility.md](accessibility.md).
