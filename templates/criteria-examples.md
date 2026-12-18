# Acceptance criteria examples

Write 1-20 positive, measurable statements (10-500 chars each). They are exactly
what the resolver judges from your uploaded evidence. Weights are integer basis
points summing to 10000.

## Strategy: keep the job's criteria + add 2 gap-covering criteria

If the job publishes its own `acceptance_criteria`, mirror them first, then add
1-2 criteria that cover requirements sitting in the description but not in the
list (exported types, file manifests, error schemas, saved evidence pages, raw
logs). The winning Kept proposal carried 6 criteria for a 4-criterion job.

## OpenAPI 3.1 spec

- "`openapi.yaml` is OpenAPI 3.1 and defines every endpoint documented in the guide, each with request and response schemas."
- "`lint.log` shows `npx @redocly/cli lint openapi.yaml` completing with zero errors; any warnings are listed and explained."
- "The bearer auth scheme is applied to every authenticated endpoint, while public endpoints are explicitly marked with an empty security array."
- "`assumptions.md` lists every point where the guide did not fully specify a shape, with the choice made and a one-line reason."
- "Every operation documents its error responses (400, 401, 403, 404, 409 as applicable) using the JSON error schema."
- "`openapi.yaml` declares `openapi: 3.1.0`, parses as valid YAML, and every `$ref` resolves to a component defined inside the same file."

## Typed API client (TypeScript)

- "`src/` exposes typed methods for all requested endpoints and `package.json` lists no runtime dependencies."
- "A test suite of at least 15 tests runs against a mocked fetch and all pass; `test-output.log` shows the run with test count and 0 failures."
- "`tsc --noEmit` in strict mode completes with no errors; `typecheck.log` shows the command and its output."
- "`README.md` includes install steps, a ~20-line example, and an error-handling example; the code carries an MIT licence."
- "Every method's error path throws a typed error carrying the HTTP status and the API's message; at least one test asserts both fields."
- "The delivery includes `LICENSE` (MIT), `package.json.txt` (byte-identical copy), and every source and test file referenced by `package.json`."

## Primary-source datasets

- "`data.csv` has 40 distinct rows with every requested column filled, using 'not published' wherever the source states no figure."
- "Every figure cites a source URL on the source's own site in the same row."
- "`summary.md` is 300 to 600 words, groups the rows by type, and states the median published figure with the count it was computed from."
- "No figure is estimated; saved evidence pages are included for at least 10 rows."
