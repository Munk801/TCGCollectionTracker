# Proposal

## Why

The existing sheet manager couples inventory access to the pricing script. A dashboard needs the same inventory without invoking the updater or requiring a desktop session.

## What Changes

- Extract a read-only inventory snapshot and a Sheets adapter with explicit configuration.
- Preserve source values and report incomplete data without inventing status or stock semantics.
- Support existing rows before and after stable inventory IDs are provisioned.

## Capabilities

### New Capabilities

- `inventory-reading`: Read one configured worksheet as inventory entries without scraping, writing or launching desktop tools.

### Modified Capabilities

None.

## Impact

Milestone 1 entry point. No dependency on a sheet migration. Reuse existing Google access patterns behind a read-only interface; keep the pricing CLI and Qt entry points available.
