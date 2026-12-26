# Tasks

## 1. Inspect and preview

- [ ] 1.1 Confirm the writer boundary and rehearse with a sanitized copy containing a formula, reordered columns and AA.
- [ ] 1.2 Implement schema checks and ID preview; demonstrate that preview sends no write requests.
- [ ] 1.3 Add explicit ID application and verify a second run proposes no further changes.

## 2. Replace whole-row writes

- [ ] 2.1 Drive a targeted update from a representative stale-row failure; revalidate identity and fields immediately before writing.
- [ ] 2.2 Preserve range selection and compare changed cells on a disposable copy, including a formula and a status edit.
- [ ] 2.3 Document the operator approval and rollback steps in the migration help; do not apply to live data as part of development.
