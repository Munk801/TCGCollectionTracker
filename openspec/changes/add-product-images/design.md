# Design

## Context

The source has TCG Product ID and TCG Link but may lack images and variant metadata. An inventory ID identifies an owned entry, not catalog artwork. See [provider research](../../../docs/research/product-images.md).

## Goals / Non-Goals

Show useful, correctly identified images without making the inventory list depend on a remote provider. Do not promise universal coverage or treat catalog artwork as proof of a specific signed or graded copy.

## Decisions

1. Compare representative singles, a variant pair, sealed box versus pack, graded item and missing-ID item. Evaluate [TCGCSV](https://tcgcsv.com/docs), [TCGdex](https://tcgdex.dev/reference/card) or [Scryfall](https://scryfall.com/docs/api/cards/tcgplayer) as applicable. Record exact matches, mismatches, unknowns, terms, attribution and caching constraints. Enable only an approved source. If none qualifies, deliver owner-approved references and placeholders and flag the catalog goal as blocked.
2. Prefer an approved entry-specific photo when available. Otherwise resolve a unique, compatible catalog ID and verify known variant details. Reject conflicting IDs and ambiguous matches rather than matching on title alone. Label catalog images separately from actual photos.
3. Populate image as {url, source, kind} or null. Use trusted HTTPS sources only. Keep the provider adapter behind the Python API, not in React or Qt. Build a bounded metadata cache outside the inventory request, respecting provider limits and expiry. Never make a synchronous provider request per list row. No persistent image copies without permission.
4. Lazy-load full-aspect thumbnails and detail previews with descriptive alternative text. Render a stable placeholder for absent, blocked or failed images. Provide no arbitrary URL proxy.

## Risks / Trade-offs

Exact matching sacrifices coverage for accuracy. Stale or unavailable metadata can reduce the number of images but must not prevent browsing. Verify rights for the actual deployment before enabling external display.
