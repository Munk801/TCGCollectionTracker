# Proposal

## Why

The price updater replays a full row captured before a potentially slow Selenium lookup. That can silently restore a stale quantity or status, flatten formulas, or address the wrong column after Z.

## What Changes

- Separate read-only schema inspection, ID provisioning, and routine price updates.
- Preview an append-only Inventory ID migration; require explicit operator approval before applying it.
- **BREAKING**: once safe writes are enabled, unidentifiable entries are skipped rather than updated by row number.
- Limit updates to changed, explicitly owned cells and report conflicts without rewriting the row.

## Capabilities

### New Capabilities

- `sheet-write-safety`: Protect spreadsheet data during pricing updates and optional inventory ID assignment.

### Modified Capabilities

None.

## Impact

Independent safety track. Affects tcgplayer_tracker.py and its Sheets adapter, not the Qt order viewer. No live migration in this proposal. Required before future dashboard writes, not before read-only browsing.
