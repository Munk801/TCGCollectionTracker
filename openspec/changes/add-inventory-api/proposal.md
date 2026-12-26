# Proposal

## Why

The browser needs a narrow contract rather than spreadsheet credentials or knowledge of column names. A separate endpoint makes the Python-to-browser boundary observable.

## What Changes

- Add a loopback-only FastAPI application and GET /api/inventory.
- Return a typed snapshot with row warnings, source read time and optional image metadata.
- Separate empty results from source failures and sanitize error responses.

## Capabilities

### New Capabilities

- `inventory-api`: Expose a private, read-only inventory snapshot to the local web client through a typed HTTP contract.

### Modified Capabilities

None.

## Impact

Milestone 1, after extract-inventory-services. Introduces FastAPI, Pydantic and a local ASGI runner. No PostgreSQL, public deployment, authentication system or write routes.
