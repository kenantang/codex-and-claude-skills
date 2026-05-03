# Skill Collection Visualizations

Open `index.html` in a browser to explore the visual dashboard.

Read `DESIGN_AUDIT.md` for the current structure audit, external design references, and rationale for the guided layout.

The dashboard is generated from the local TSV analysis files. It uses a linear guided-reading design:

- Start with one task and a simple collection overview.
- Use a true landing screen first: promise, visible statistics, and one primary action.
- Then move through a fixed progress bar: lane choice, shortlist, map, quality evidence, coverage, wording, workflow order, and merge safety.
- Keep 3-5 primary collection statistics visible on the first screen.
- Keep expert tables, routing cards, and workflow edges behind expandable panels.
- Use hover definitions for metric labels and score values, including scale and caveat notes.
- Use legend-hover highlighting on Step 3 and Step 8 to make similar blue dots distinguishable without adding extra colors.
- Use "Start again" on the final step to return to the landing screen.

The design follows patterns from document-collection visualization and HCI research: progressive disclosure, linear onboarding, overview plus details-on-demand, and the ability to hide irrelevant information. The visual theme intentionally stays within blue and grey so color does not imply unearned success/failure judgments. It is intentionally standalone and does not load external charting libraries.
