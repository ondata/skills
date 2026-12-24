# Datawrapper - Accessibility

## What Datawrapper does by itself

According to [its documentation](https://www.datawrapper.de/docs/how-we-make-sure-our-charts-maps-and-tables-are-accessible): readable label colors on light and dark marks, keyboard navigation of the data points, an automatic description for screen readers. The editor also has a colorblind check, which the API does not run: `scripts/check_chart.py` does a similar one.

## What is left to you

- **Contrast**: at least 4.5:1 for text and 3:1 for lines, bars and symbols against the background. Pale colors fail easily. Municipal maps are a special case: see [choropleth-map.md](choropleth-map.md).
- **Not only color**: label lines and bars directly instead of using a legend, when there is room.
- **Nothing essential only in the tooltip**: it is missing from a PNG and awkward on a phone. The main values go in labels, title or intro.
- **A way to the data**: the "Get the data" link in the footer. The API stores it; it does not appear in a PNG (2026-12-24), and we have not checked it on a published chart.

```json
{"metadata": {"publish": {"blocks": {"get-the-data": true}}}}
```

## Alternative text: write it well or leave it out

`describe.aria-description` **replaces** the automatic description, and the chart body, annotations included, is hidden from screen readers (from the same documentation page). A vague text such as "Unemployment chart" is therefore worse than none.

Write the chart type, the main message and the key values:

```json
{"metadata": {"describe": {"aria-description": "Line chart, 2018-2025. Unemployment fell everywhere; in the South from 17.7% to 10.9%, still more than twice the 5.0% of the Centre."}}}
```
