# REST Audit

Scope:
- `app/main.py`
- `app/routers/weather.py`
- `app/core/errors.py`
- `app/schemas/meta.py`

## Findings

1. API versioning was missing from the resource path.
2. Error responses were inconsistent and returned plain strings.
3. The root and health endpoints were not described with typed response models.

## Changes Applied

- Added URL versioning with `/api/v1`.
- Standardized error payloads into a consistent envelope.
- Added typed metadata and health responses.
- Preserved the current weather resource while making the route structure more REST-friendly.

## Notes

- This is a small API, so pagination and rate limiting are not required yet.
- The weather endpoint remains read-only and uses `GET`, which is aligned with REST semantics.
