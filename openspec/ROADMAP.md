# Roadmap

OpenSpec does not track ordering between changes. This file is the source of truth for sequence; keep it in sync with each proposal's Impact section.

## Milestone 1: Read-only inventory browsing

Changes run in this order. Each depends on the one before it.

1. `extract-inventory-services` — Read-only inventory interface over the existing Sheets access. No sheet migration required.
2. `add-inventory-api` — Local FastAPI snapshot endpoint over the inventory reader. No write routes.
3. `add-inventory-dashboard` — Vite/React list with search and detail panel. Uses image placeholders.
4. `add-product-images` — Catalog images in the list. Provider evaluation may start anytime; integration waits for 2 and 3.

## Independent: Sheet write safety

- `harden-sheet-integration` — Safe, targeted price updates and an optional Inventory ID migration. Not required for Milestone 1. Must be complete before any dashboard write feature.
