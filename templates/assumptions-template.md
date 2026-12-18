# Assumptions

Every point where the source guide or spec did not fully specify a shape, with
the choice made and a one-line reason. Keep one numbered row per ambiguity.

## Coverage and conventions

1. **Endpoint set.** <What was included and why.> *Choice:* <...> *Why:* <...>
2. **Success status codes.** <...> *Choice:* <...> *Why:* <...>
3. **Error bodies.** <...> *Choice:* <...> *Why:* <...>
4. **Error codes per operation.** <...> *Choice:* <...> *Why:* <...>
5. **Content types and encoding.** <...> *Choice:* <...> *Why:* <...>
6. **Timestamps and identifiers.** <...> *Choice:* <...> *Why:* <...>
7. **Nullable fields.** <...> *Choice:* <...> *Why:* <...>

## Domain-specific ambiguities

8. **<Field or response>.** <Gap in the source.> *Choice:* <schema choice> *Why:* <reason.>
9. **<Field or response>.** <Gap in the source.> *Choice:* <schema choice> *Why:* <reason.>

---

Example from a settled OpenAPI 3.1 delivery (44 rows in total):

- **Error bodies.** The guide says errors are `{"error": "..."}`. *Choice:* one
  shared `Error` schema with required `error` and optional `typed_data`, because
  a bare `POST /assert` on the stablecoin rail answers 400 "with the same
  typed_data". *Why:* models the documented recovery path without a second type.
- **Endpoint set.** The guide lists 42 operations. *Choice:* model every endpoint
  named in the guide plus the `/resolve` trigger advertised by `GET /resolver`.
  *Why:* complete coverage with no invented endpoints.

Buyer feedback on this document: "Every endpoint is covered and the assumptions
list was very useful."
