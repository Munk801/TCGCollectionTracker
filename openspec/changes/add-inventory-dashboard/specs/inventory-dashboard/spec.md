# Spec Delta

## Purpose

Help a household find and inspect inventory without changing the source worksheet.

## ADDED Requirements

### Requirement: Searchable inventory list

The dashboard SHALL display inventory entries with a thumbnail slot, identifying information, quantity, unit price, sheet total and original status. Search and filters SHALL operate on the loaded snapshot.

#### Scenario: Similar entries

- **WHEN** two rows have the same product ID but one has Status Hold and the other eBay
- **THEN** filtering by Hold shows only the matching row and reports one of two entries without another source request

#### Scenario: Missing valuation

- **WHEN** a price is unknown and another entry has a zero price
- **THEN** the first shows an unavailable value and the second shows $0.00

### Requirement: Inspect an entry without losing context

The dashboard SHALL open read-only details for the selected entry and preserve the user's search, filters and position when closed.

#### Scenario: Keyboard inspection

- **WHEN** a user opens details from a filtered row with the keyboard and closes with Escape
- **THEN** focus returns to that row with the same filters and scroll position

#### Scenario: Legacy selection after refresh

- **WHEN** a refreshed snapshot cannot uniquely identify the selected entry
- **THEN** the panel closes rather than displaying a different copy

### Requirement: Honest refresh feedback

The dashboard SHALL distinguish loading, an empty worksheet, no matching results and a failed read.

#### Scenario: Refresh fails

- **WHEN** a prior snapshot exists and the next request fails
- **THEN** the previous list and read timestamp remain visible with a stale warning and retry action

#### Scenario: No matching rows

- **WHEN** filters exclude all entries from a non-empty snapshot
- **THEN** the user can clear filters without being told the worksheet is empty
