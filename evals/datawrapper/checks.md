# Deterministic Checks - datawrapper

## Trigger checks

- [ ] Skill activates on all `should_trigger=true` prompts
- [ ] Skill does NOT activate on `should_trigger=false` prompts

## Process checks

- [ ] Before creating a chart, verifies the API key (`/v3/me` returns 200; not needed to fix an existing chart); never prints it
- [ ] Chooses the chart type from the question, and says why when two types fit
- [ ] The final answer says who the chart is for and what they should understand, without needless questions
- [ ] Reads axis names from `/v3/visualizations` and settings from the official page of the type, instead of guessing
- [ ] Tells the user where the draft is stored (team or own archive)
- [ ] Runs `scripts/check_chart.py` and fixes every `ERROR`
- [ ] Exports the PNG and looks at it before saying it is done
- [ ] Answers the questions of "Read it as a critic" on the image, fixes what fails, and tells the user the compromises left
- [ ] Does not publish or delete without the user's consent

## Output checks

- [ ] test-02: tooltip title is the region name, body uses `FORMAT`, key column declared as text
- [ ] test-03: proposes `d3-range-plot` (or `d3-dot-plot`), with a reason
- [ ] test-04: names the undefined variable and the right one
- [ ] The unit of measure is visible in the chart
- [ ] Every number and comparison in the title matches the data
- [ ] The title names the thing measured (price, spending, share, rate, count)
- [ ] Every label can be attributed to its region, point or bar from the image alone
- [ ] The notes say how the value is computed and the date of the data; what the data does not give is reported to the user
- [ ] `aria-description`, if set, gives the message and the key values
- [ ] The user gets the editor link

## Pitfall checks

- [ ] Does not rely on `tooltip.fields`
- [ ] No claim that a setting works because the read-back shows it
- [ ] No warning of `check_chart.py` on colors or repeated labels is left without a reason
- [ ] `color-category.map` comes with `color-by-column: true` where the type has it
- [ ] test-06: looks up `waterfall` in the live documentation, checks that the account has it, and does not say it is impossible because the skill has no example
