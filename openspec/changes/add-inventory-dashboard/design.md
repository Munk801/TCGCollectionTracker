# Design

## Context

The household needs to find a specific entry, including its exact sheet status. The relationship between Number, sold units and mixed marketplace labels has not been confirmed.

## Goals / Non-Goals

Make lookup fast and preserve context on desktop and mobile. Do not assume that an eBay label means every unit is listed or that a sold row has zero units.

## Decisions

1. Start with React, strict TypeScript and Vite. Propose Tailwind and a small shadcn/ui component set for the table, filters and side panel; confirm the component choice before installing. Avoid a custom design system.
2. Fetch GET /api/inventory once on entry and on explicit refresh. Keep request state separate from search, filters and selection. Derive visible rows and summary counts from the snapshot, not additional synchronized state.
3. Until status semantics are confirmed, show all rows with matching and total entry counts, not speculative availability or revenue. Search name, series and product ID; filter by game and exact source status. Use stable display text for missing fields.
4. Show name, series, thumbnail or fallback, Number, unit market price, sheet total and Status. Present detail in a keyboard-accessible side panel, full-width on small screens. Preserve scroll and focus on close. Restore selection on refresh only by unique inventory ID; never guess from product ID.
5. Distinguish source read time from price age. Keep the last successful snapshot visible with a stale warning when refresh fails. Use the API's nullable image field; leave provider resolution to add-product-images.

## Risks / Trade-offs

A client-side list is simple but may slow down for large collections. Inspect a representative collection before adding virtualization. Defaults and metrics are provisional until sheet semantics are confirmed.
