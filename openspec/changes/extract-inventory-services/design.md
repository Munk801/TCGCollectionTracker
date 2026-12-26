# Design

## Context

The legacy defaults are TCG track and worksheet index 1, not worksheet ID 1. Headers include Game, Series, Product Name, Number, TCG Product ID, TCG Link, Current Price (per unit), Total Value and user-confirmed Status.

## Goals / Non-Goals

Return a snapshot usable by Python and HTTP callers. Exclude pricing refresh, persistence, stock deductions and multi-source aggregation.

## Decisions

1. Select one worksheet by configuration, preferring stable sheet identifiers. Keep legacy selection explicit and fail on a missing target. Read raw headers and share header validation with the writer when available.

2. Require Product Name, Number and Status headers for this view. Map optional fields by header. Ignore blank rows, retain incomplete entries with field warnings, and fail on ambiguous recognized headers. Preserve raw Status and Number semantics; never infer held or listed quantities from a label.

3. Use decimals for USD amounts and distinguish a missing price from zero. Preserve the sheet total separately. Emit a snapshot-local key for every row plus a nullable inventory ID. Duplicate IDs generate warnings, never merged rows. Snapshot keys cannot authorize writes.

## Risks / Trade-offs

Legacy rows may lack IDs or use inconsistent formats. Selection must reset on refresh if stable identity cannot be established. Confirm headers against a sanitized sample before connecting a real sheet.
