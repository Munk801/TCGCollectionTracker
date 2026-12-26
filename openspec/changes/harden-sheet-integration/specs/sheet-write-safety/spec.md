# Spec Delta

## Purpose

Protect spreadsheet data during pricing updates and optional inventory ID assignment.

## ADDED Requirements

### Requirement: Identity provisioning

The system SHALL separate a non-mutating ID preview from explicit application and preserve assigned IDs.

#### Scenario: Preview only

- **WHEN** an operator previews a worksheet without Inventory ID
- **THEN** the report shows the proposed appended column and eligible row count without writing

#### Scenario: Repeat application

- **WHEN** an approved migration runs again after a successful pass
- **THEN** no existing ID changes and no duplicate column is added

#### Scenario: Conflicting identity

- **WHEN** two populated entries have the same Inventory ID
- **THEN** application stops before writing and reports the conflict

### Requirement: Safe price updates

The updater SHALL resolve entries by unique inventory ID and target only owned cells by current header, preserving formulas and unrelated edits.

#### Scenario: Moved entry and wide sheet

- **WHEN** an entry moves before revalidation and its price header is now in AA
- **THEN** only the revalidated entry receives the new price in AA and unrelated cells stay intact

#### Scenario: Concurrent edit

- **WHEN** Number changes between lookup and revalidation
- **THEN** the updater skips that entry and reports a conflict

#### Scenario: Protected data

- **WHEN** Status changed and Total Value contains a formula
- **THEN** neither is included in the price write

#### Scenario: Unsafe mapping

- **WHEN** an ID is missing or ambiguous or a required header is duplicated
- **THEN** no affected write occurs and the operator receives an actionable diagnostic
