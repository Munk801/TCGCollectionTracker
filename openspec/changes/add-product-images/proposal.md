# Proposal

## Why

Names alone are unreliable for distinguishing similar cards and sealed products. The existing Qt image flow requires Selenium and produces Qt objects unsuitable for a browser inventory list.

## What Changes

- Validate candidate catalog sources against representative inventory before enabling one.
- Resolve exact matches on the server and populate the existing optional image field.
- Display thumbnails and larger previews with source labels and safe fallbacks.

## Capabilities

### New Capabilities

- `product-images`: Resolve trustworthy image references and display them without blocking inventory access.

### Modified Capabilities

None. The planned inventory API and dashboard already accept missing and populated image references.

## Impact

Milestone 1, integrated after add-inventory-api and add-inventory-dashboard. Provider evaluation can begin independently. Preserve Qt and Selenium pricing. No upload workflow, database requirement, catalog pricing replacement or direct sheet writes.
