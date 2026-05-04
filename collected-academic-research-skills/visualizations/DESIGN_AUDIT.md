# Visual Atlas And Metric Guide Design Audit

This audit was created after the main visualization moved from a broad exploratory dashboard to a linear guided Visual Atlas, with a separate step-wise Metric Guide for score definitions and worked examples. The current goal is not to expose every view immediately; it is to help a new reader enter the collection calmly while preserving expert drill-down.

## External Design References

- [GOV.UK Design System, "Start using a service"](https://design-system.service.gov.uk/patterns/start-using-a-service/): a start point should give just enough information to know whether the service meets the user's need, then provide a clear action.
- [GOV.UK Design System, "Question pages"](https://design-system.service.gov.uk/patterns/question-pages/): start with one question per page, make the current question specific, and include a clear way to continue.
- [GOV.UK Service Manual, "Structuring forms"](https://www.gov.uk/service-manual/design/form-structure): one thing per page helps users focus, find their way through unfamiliar processes, and recover easily.
- [Arc42 Quality Model, "Progressive Disclosure"](https://quality.arc42.org/approaches/progressive-disclosure): show only information needed now, with additional complexity available through explicit user actions.
- [Datapad, "Dashboard Best Practices"](https://datapad.io/docs/guides/dashboard-best-practices): primary KPIs should remain visible near the top, with detailed tables and drill-downs lower in the hierarchy.
- [Material Design, "Progress & activity"](https://m1.material.io/components/progress-activity.html): progress indicators should represent the overall sequence without multiplying indicators for every sub-operation.

## Audit Of The Previous Structure

### What Worked

- The linear path gives the page a clear route: task, shortlist, map, evidence, coverage, wording, workflow order, merge safety.
- Expert content was no longer all visible at once; full score matrices, routing cards, and workflow edges were behind expandable panels.
- Metric definitions and caveats were available on hover, which improved transparency without adding paragraphs to every card.

### What Still Felt Heavy

- The first screen had been over-corrected: the metrics were hidden in an optional panel, making the page less visually rewarding and less credible at first glance.
- The header and first-screen copy still competed with the user's first action.
- The progress labels were informative but too visually active for a gentle onboarding surface.
- Optional controls were available too early; they are useful, but they should not be framed as part of the first required task.

## Design Decisions Applied

### 1. Restore First-Screen Statistics

The first screen now shows a compact "Collection snapshot" with four primary KPIs:

- visible skill sets
- standard `SKILL.md` files
- average quality
- number of 80+ quality sources, plus broad collections as context

This follows dashboard hierarchy guidance: a few primary numbers should be visible above the fold, while detailed tables remain secondary. These numbers are presented as an integrated data strip rather than a row of same-looking cards, so the opening screen does not feel like a stack of generic panels.

### 2. Keep The First Question Simple

The opening screen no longer asks for a task immediately. It states the promise, shows a small evidence snapshot, and provides one primary action: "Start guide." The actual task choice appears on the next step as plain-language lanes rather than an expert filter form. This better matches impatient first-time users who need confidence before they are asked to decide.

### 3. Fold Tuning Controls

Detail level, search, area filters, tier filters, and quality filters remain available under "Use the exact task list or advanced filters" on the second step. They are useful for expert users, but they should not appear on the landing screen.

### 4. Quiet The Progress Indicator

The progress bar is hidden on the landing screen. Once the user starts the guide, it keeps the current step title and step count, while the full list of step names is represented as small dots. This keeps orientation without turning navigation into another reading task.

### 5. Keep Definitions Close But Not Visible By Default

Metric labels and values still expose definitions and caveats on hover. This keeps the scoring model accountable without adding permanent explanatory text to the page.

### 6. Remove Early Card Stacks

The first decision step now uses a vertical route list rather than five equal cards. Only the active lane shows explanatory text, which gives the user a default path without hiding alternatives. The shortlist step also keeps metric comparison folded until requested.

### 7. Label Only What The Current Step Needs

The collection map now labels only the current shortlist and leaves the remaining points as tooltip-driven context. This prevents label collisions and keeps the map aligned with its purpose: orient the shortlist inside the broader collection.

### 8. Separate Wording From Workflow Order

Wording and workflow order now occupy separate guide steps. The wording step starts with a compact style-axis heatmap; detailed examples are folded. The workflow step then focuses on sequence, gates, and parallelism without competing with the wording table.

### 9. Keep The Palette Calm But Interactive

The Visual Atlas and Metric Guide now use only blue and grey tones. This avoids success/failure color judgments that can make formula scores feel more certain than they are. Because blue clusters can become hard to distinguish, Step 3 and Step 8 add legend-hover highlighting: hovering a legend item emphasizes matching dots while fading unrelated marks.

### 10. Close The Loop

The final step now uses "Start again" instead of a dead-end finish button. This makes the guide reusable for a second task, a different lane, or a filtered shortlist.

### 11. Keep Cross-Page Chrome Consistent

The Visual Atlas and Metric Guide now share the same top-level site title, top-right navigation button style, landing title scale, copy style, primary/secondary button treatment, snapshot statistics, and mobile wrapping rules. Page-specific naming lives in the hero text and navigation target, not in a split brand label.

### 12. Reset Reading Position Between Metric Steps

The Metric Guide is also linear. Its `Next` button advances one layer of the metric explanation and scrolls the new step back to the top of the page, so readers do not land halfway down a newly revealed section after reading a long previous card.

## Remaining Risks

- Hover definitions are less discoverable on touch devices; a future pass should add a tap-friendly metric glossary button.
- The quality score is still a triage formula and must not be visually treated as a definitive ranking or benchmark result.
- The landing KPIs update when filters change, which is useful but may be surprising if users forget they changed optional filters.
- The collection includes mirrors and overlapping repositories, so source counts can overstate independent design diversity.
- The page is standalone and resilient, but it does not yet preserve a chosen shortlist in the URL or export a reader's comparison state.
- The Visual Atlas and Metric Guide intentionally duplicate a small amount of landing-page structure so they can remain standalone HTML files; future CSS extraction would reduce drift risk if the project grows.

## Next Recommended Improvements

- Add a compact "metric glossary" modal for mobile and keyboard users.
- Add a "Why this shortlist?" explanation drawer that summarizes only the selected task's top three recommendations.
- Add a final "recommended next action" panel at the end of the guide so the reader leaves with a concrete decision before optionally starting again.
- Add a small reset button for optional filters after a user changes them.
- Add a share/export state feature for readers who want to save the chosen lane, filters, and shortlist.
