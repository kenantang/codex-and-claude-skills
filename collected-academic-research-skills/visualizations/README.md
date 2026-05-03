# Skill Collection Visualizations

Open `index.html` in a browser to explore the visual dashboard.

The dashboard is generated from the local TSV analysis files. It uses coordinated views instead of a single chart:

- Selection map: quality versus breadth, with color for primary coverage area.
- Strength profile matrix: grounding, depth, validation, maintenance, adoption, specificity, and caution.
- Coverage heatmap: skill-set area distribution.
- Similarity map: nearest-neighbor overlap between skill sets.
- Style-axis heatmap: task-specific vocabulary and instruction style differences.
- Workflow and routing views: step-order/gate patterns and recommended source routing.
- Merge-risk views: name collisions and conflict classes.

The design follows patterns from document-collection visualization: overview first, filters, similarity/cluster views, heatmaps, and drill-down details. It is intentionally standalone and does not load external charting libraries.
