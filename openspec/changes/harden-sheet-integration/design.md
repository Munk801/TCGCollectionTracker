# Design

## Context

TCGPlayerSheetManager.batchUpdatePricing constructs A-to-end ranges from record.values() and a single character. The updater also fills missing catalog references and refreshes names, series and prices. Status is user-managed.

## Goals / Non-Goals

Protect existing workflows, including range-limited refreshes. Do not reinterpret Status, replace Selenium, or add sales.

## Decisions

1. Inspect raw headers before dictionary conversion. Resolve the configured worksheet explicitly, reject ambiguous headers and use a range helper that supports AA and beyond. Share the header reader with inventory reads, not write permissions.

2. For a reviewed migration, preview counts and conflicts against a copy, preserve valid IDs, append Inventory ID only if missing and assign opaque UUIDs only to populated entries lacking one. Never identify entries by catalog ID. Re-read before applying during an exclusive editing window. Re-running must be safe.

3. At write time resolve the current entry by ID, recheck the catalog reference, quantity, target values and formulas. Skip conflicting entries. Batch only changed price and total cells, refreshed Product Name and Series, and missing TCG Link or TCG Product ID. Preserve formulas, use literal values, and skip both valuation fields if a reliable price or quantity is absent. Do not write Number, Status or Inventory ID during pricing.

## Risks / Trade-offs

Checks reduce stale writes but are not atomic with external edits. Avoid simultaneous sorts during write runs. Back up the worksheet before migration, verify on a copy and pause writes on mismatches. Roll back by disabling writes, not restoring an old whole row or removing IDs already in use.
