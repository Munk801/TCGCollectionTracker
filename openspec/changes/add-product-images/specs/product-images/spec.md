# Spec Delta

## Purpose

Display product references that help distinguish inventory while preventing misleading matches.

## ADDED Requirements

### Requirement: Verified image selection

The resolver SHALL prefer an approved entry-specific image, otherwise use only an approved unambiguous catalog match and identify its source and kind.

#### Scenario: Owner photo for a graded copy

- **WHEN** an approved photo of the owned slab and generic artwork both exist
- **THEN** the entry photo is selected and identified as an actual photo

#### Scenario: Correct sealed product

- **WHEN** a box and pack have similar names but the entry matches only the box product ID
- **THEN** the box catalog image is selected and labeled as catalog artwork

#### Scenario: Uncertain variant

- **WHEN** the candidate contradicts the known printing or only the name matches
- **THEN** the resolver returns no catalog image rather than guessing

### Requirement: Independent image availability

Inventory retrieval SHALL remain usable without a live catalog response, and the client SHALL preserve layout and access to details if an image cannot load.

#### Scenario: Provider offline

- **WHEN** the metadata cache has no approved match and the provider is offline
- **THEN** inventory entries are returned without waiting for remote image lookups

#### Scenario: Broken thumbnail

- **WHEN** an image reference fails to load
- **THEN** the client shows a placeholder and the user can still inspect the entry
