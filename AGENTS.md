# TCG Collection Tracker

## Working together

- Build one small, runnable behavior at a time. Before introducing a web concept, explain the problem it solves and trace the relevant data flow. Afterward, show how to inspect the result. Assume Python and pipeline engineering experience.
- Generate repetitive scaffolding sparingly. Keep the important logic visible and offer a focused hands-on step for new concepts instead of generating a whole feature at once.
- For inventory, listing, pricing, or sales changes, read CONTEXT.md first. For a planned feature, check its OpenSpec requirements and acceptance scenarios before implementation.

## Code standards

- Python: follow PEP 8, use type hints on public interfaces, and keep business rules independent of Qt, HTTP, and spreadsheet clients.
- TypeScript: use strict types, narrow unknown external data at the boundary, and avoid unchecked casts and implicit or explicit any.
- React: use function components, call Hooks at the top level of components or custom Hooks, keep rendering pure, and derive values rather than synchronizing duplicate state with Effects.
- Follow repository formatter, lint, and type-check settings. Run relevant configured checks on changed code and report any skipped checks. Avoid unrelated legacy rewrites.

## Testing and documentation

- Add a unit test only when it drives a meaningful behavior change or reproduces a real regression. Agree on the public interface and behavior with the user first.
- Work one behavior at a time: demonstrate the expected failure, implement the minimum to pass, then refactor. Assert observable outcomes, not private calls.
- Select representative cases and consequential risks such as double-counting a sale. Skip redundant permutations, trivial wiring, and tests added solely for coverage.
- Prefer clear names and structure. Add comments or documentation only for non-obvious constraints, trade-offs, or behavior. Keep teaching explanations in the conversation.

## Spreadsheet compatibility

- Preserve existing column order, formulas, status conventions, and desktop workflows. Verify headers and status semantics before changing the schema. Append approved new columns.
- For new or revised writes, resolve columns by header and entries by stable inventory ID. Stop on missing or ambiguous mappings. Support columns beyond Z.
- Write only fields owned by the operation. Never replay a cached row during a price refresh; a sale may have changed quantity or status since the read.
