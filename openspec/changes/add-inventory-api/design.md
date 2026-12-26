# Design

## Context

The first client needs a full single-worksheet snapshot and a manual refresh. The inventory reader, not HTTP code, owns spreadsheet interpretation.

## Goals / Non-Goals

Provide a small inspectable API. Defer server-side search, pagination, persistent caching and scheduled synchronization until needed.

## Decisions

1. Return {read_at, entries, warnings}. Entries contain key, inventory_id, game, series, product_name, quantity, status, tcg_product_id, tcg_link, unit_price, total_value, image and warnings. Keep keys and IDs as strings, unknowns as null, amounts as decimal USD strings, and read_at as UTC. It is not the price timestamp.

2. Use a synchronous route for the blocking Sheets reader. One request reads one snapshot. Allow only the local development origin or a same-origin dev proxy. Bind to loopback and expose no client-selected spreadsheet or credential paths.

3. Return 200 for an empty sheet, 502 for incompatible upstream data and 503 for an inaccessible source. Return stable error codes and safe messages, not upstream exceptions. Image starts null; later enrichment can attach {url, source, kind} without changing inventory identity.

## Risks / Trade-offs

A full snapshot trades scale for simplicity. Measure payload and latency before adding pagination. Local-only is not hosted access control; authenticated deployment is a separate release gate.
