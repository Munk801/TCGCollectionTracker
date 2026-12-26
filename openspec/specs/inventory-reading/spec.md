# inventory-reading Specification

## Purpose

Read one configured worksheet as inventory entries without scraping, writing or launching desktop tools.

## Requirements

### Requirement: Read-only snapshot

The inventory reader SHALL load the configured worksheet without invoking Selenium, Qt or any write operation.

#### Scenario: Legacy inventory

- **WHEN** two entries share a product ID but lack Inventory IDs
- **THEN** both appear with distinct snapshot keys and no ID is written

#### Scenario: Schema mismatch

- **WHEN** the selected worksheet lacks Status or has duplicate Number headers
- **THEN** the reader reports a schema error rather than returning an empty collection

### Requirement: Faithful values

The reader SHALL preserve the sheet status and quantity without calculating availability, and distinguish missing data from numeric zero.

#### Scenario: Mixed status

- **WHEN** a row shows Number 5 and Status eBay
- **THEN** the entry reports 5 and eBay without claiming five listed units

#### Scenario: Missing price

- **WHEN** one unit price is a dash and another is $0.00
- **THEN** the former is unknown and the latter is a numeric zero

#### Scenario: Bad quantity

- **WHEN** a populated row has an invalid quantity
- **THEN** the row remains visible with an unknown quantity and a warning
