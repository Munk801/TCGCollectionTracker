# Proposal

## Why

Finding the right product currently requires scanning spreadsheet rows. A searchable list with a detail panel should make it possible to distinguish similar entries without losing one's place.

## What Changes

- Add a local React and TypeScript inventory view with compact summary counts, thumbnail slots, prices and source status.
- Search and filter entries locally, inspect a selected entry and refresh from Sheets.
- Provide loading, empty, missing-data and recoverable failure states.

## Capabilities

### New Capabilities

- `inventory-dashboard`: Read-only browsing, filtering, refresh and product inspection.

### Modified Capabilities

None.

## Impact

Milestone 1, after add-inventory-api. Introduces a Vite frontend and a small set of existing UI components. Works with placeholders before add-product-images. No edits, sale recording, analytics, gallery or public hosting.
