# Spec Delta

## Purpose

Expose a private, read-only inventory snapshot to the local web client through a typed HTTP contract.

## ADDED Requirements

### Requirement: Inventory contract

The API SHALL provide GET /api/inventory with a typed snapshot and no inventory mutation routes.

#### Scenario: Read one entry

- **WHEN** a caller requests an entry with a price of 12.50 and unknown image
- **THEN** the result preserves "12.50", a null image and the source status

#### Scenario: Empty worksheet

- **WHEN** the reader returns no entries with valid headers
- **THEN** the response is 200 with an empty entries list and read timestamp

### Requirement: Failure isolation

The API SHALL distinguish source and schema errors without exposing credentials or private worksheet data.

#### Scenario: Access failed

- **WHEN** the upstream request fails with a credential path in the exception
- **THEN** the response is 503 with a safe error code and no path

#### Scenario: Invalid schema

- **WHEN** the reader reports ambiguous headers
- **THEN** the response is 502 rather than a successful empty list
