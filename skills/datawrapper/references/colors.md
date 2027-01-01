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
- `customStops` lists minimum, cuts and maximum: N + 1 numbers for N classes, with `stopCount` N. Give N `colors` at positions i / (N - 1), from 0 to 1, and each class gets its own color (seen with 5, 6 and 7 classes, 2027-01-01).
- Diverging scales: set `rangeCenter` to the neutral value.
- On a map, a grey neutral class is hard to tell from the grey of regions without data: use another pale hue, such as `#ebdfb5`.

To start from the palettes of the default theme:

```bash
curl -s "https://api.datawrapper.de/v3/themes/datawrapper?extend=true" -H "Authorization: Bearer $DATAWRAPPER_API" | jq -c '.data.colors.gradients | to_entries[]'
```

On 2026-12-23 there were nine: 0 green-blue, 1 yellow-purple, 2 yellow-blue, 3 yellow-green, 4 pink-purple, 5 yellow-dark blue, then three diverging: 6 brown-teal, 7 pink-green, 8 red-blue. The first color is often close to white: if the user asks for "yellow", use a stronger one.

### Start from a studied scale, do not invent the steps

Tints chosen by eye looked fine and were not: on a diverging scale the -20% class came out darker than the +20% one, and the step from neutral to the first warm class was half the others (measured in OKLab, also with simulated color blindness, 2027-01-01). Start from ColorBrewer:

| Scale | Colors |
|---|---|
| Diverging, blue - red (`RdBu`, 9 classes), neutral changed | `#2166ac` `#4393c3` `#92c5de` `#d1e5f0` **`#efe5c8`** `#fddbc7` `#f4a582` `#d6604d` `#b2182b` |
| Sequential, purple (measured here, not ColorBrewer) | `#e3dcef` `#bfaed9` `#9679bd` `#6c4299` `#3b1361` |

- **Same distance from the center, same position in the scale on both sides.** If the data goes further on one side, use more classes there and leave the other end unused; do not stretch it. For -2, -1, 0, +1, +2, +3: `#4393c3` `#92c5de` `#efe5c8` `#f4a582` `#d6604d` `#b2182b`, which skips the palest pair because it is too close to the neutral.
- The original neutral of `RdBu` (`#f7f7f7`) is lost on a white page, with white borders: `#efe5c8` is not.
- On these colors white text reads only on `#2166ac` and `#b2182b`; use dark text on the others.
- Gradient 8 of the default theme is almost the same scale with 7 colors, but its steps next to the center are too small for classes.
- **Isolated extremes** (one value at +93% when the others stop at +35%): an open class at the end ("over +50%"), not a wider step for everyone.
- **A class that swallows the message**: if one class covers most of the area the title talks about, split it. On a map of Italian provinces a class from -49% to -26% gave Naples (-34%) and Agrigento (-49%) the same color.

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
