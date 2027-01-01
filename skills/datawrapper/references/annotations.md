# Datawrapper - Annotations

Two lists in `metadata.visualize`: `range-annotations` (bands and reference lines) and `text-annotations` (labels, with or without an arrow). A PATCH with a list replaces the whole list. The schema asks for ids of 10 characters; shorter ones also rendered on `d3-lines` (2026-12-23).

## Highlighted periods

```json
{
  "metadata": {
    "visualize": {
      "range-annotations": [
        {
          "id": "band000001",
          "type": "x",
          "display": "range",
          "color": "#2980b9",
          "opacity": 12,
          "position": {
            "x0": "2014/02/01 00:00",
            "x1": "2016/12/01 00:00"
          }
        }
      ]
    }
  }
}
```

- `type`: `"x"` for a vertical band between `x0` and `x1`, `"y"` for a horizontal one between `y0` and `y1`.
- `display`: `"range"`, or `"line"` for a reference line at the first value. `strokeWidth` and `strokeType` only apply to lines.
- `opacity` goes from 0 to 100, not from 0 to 1.
- `x0`/`x1` go inside `position`.

A band without a label means nothing to the reader: always add a text annotation that names it.

```json
{
  "id": "label00001",
  "text": "Period name",
  "align": "bc",
  "size": 11,
  "italic": true,
  "bg": false,
  "color": "#1a5276",
  "dx": 0,
  "dy": 0,
  "position": { "x": "2015-07-01", "y": "0.6" },
  "connectorLine": { "enabled": false },
  "showMobile": true,
  "showDesktop": true
}
```

`x` is the middle of the band, `y` a value clear of the data: check the minimum first.

## Labels with an arrow

```json
{
  "metadata": {
    "visualize": {
      "text-annotations": [
        {
          "id": "arrow00001",
          "text": "Label with <b>bold</b>",
          "align": "tl",
          "size": 13,
          "color": "#494949",
          "bg": true,
          "bold": false,
          "italic": false,
          "underline": false,
          "dx": 40,
          "dy": -40,
          "position": {
            "x": "2014-11-01",
            "y": "11.4"
          },
          "connectorLine": {
            "enabled": true,
            "arrowHead": "triangle",
            "type": "straight",
            "stroke": 1,
            "inheritColor": false,
            "targetPadding": 6
          },
          "showMobile": true,
          "showDesktop": true
        }
      ]
    }
  }
}
```

- `position`: the data point, as strings. Dates as in the data (`"2014-11-01"`).
- `dx`, `dy`: distance of the text from the point, in pixels. With a short distance the arrow disappears under the text; near the top of the chart, a negative `dy` pushes the text out of the plot.
- `align`: vertical letter then horizontal, `tl`, `tc`, `tr`, `ml`, `mc`, `mr`, `bl`, `bc`, `br`.
- `connectorLine.type`: `straight`, `curveRight`, `curveLeft`. `arrowHead`: `lines`, `triangle`, `false`.
- `bg`: outline behind the text, so it stays readable over the marks.
- `mobileFallback` (default `true`): on narrow screens the text becomes a numbered key below the chart.

## On scatter plots

`auto-labels: true` leaves crowded points without a name; listing them all in `add-labels` prints them over each other (32 points, 2027-01-01). When every point needs its name, set `auto-labels` to `false` and add one text annotation per point, with `position` at its values and a side chosen by hand:

| Side | `align` | `dx`, `dy` |
|---|---|---|
| right | `ml` | 9, 0 |
| left | `mr` | -9, 0 |
| above | `bc` | 0, -7 |
| below | `tc` | 0, 7 |

On phones keep only the main ones (`showMobile: false` on the others).

## On bar charts

Bars use the row, not a vertical coordinate:

```json
{
  "id": "bar0000001",
  "text": "My annotation",
  "align": "tl",
  "size": 13,
  "color": "#494949",
  "bg": true,
  "dx": -5,
  "dy": -30,
  "position": {
    "x": "-1.3600",
    "yAxis": "y",
    "rowIndex": 4,
    "rowOffset": -2
  },
  "connectorLine": {
    "enabled": true,
    "arrowHead": "lines",
    "type": "straight",
    "stroke": 1,
    "inheritColor": false,
    "targetPadding": 4
  },
  "showMobile": true,
  "showDesktop": true
}
```

- `rowIndex`: row from the top, starting at 0. `rowOffset`: vertical shift in pixels.
- `x`: the value the arrow points to, as a string.
