1. Fixed case-insensitive city normalization and city aliases.
2. Fixed minimum experience parsing by selecting the lowest numeric value.
3. Fixed duplicate detection using case-insensitive fields and normalized URLs without UTM tracking parameters.
4. Added search() with city, role and fresher filters.
5. Added a FastAPI GET /jobs endpoint with query parameters.
6. Results are sorted by posting date, newest first.
7. Added API tests for listing jobs, combined filtering and including non-fresher jobs.
8. Preserved the original test suite without modifying its tests.
9. No existing functionality was intentionally discarded.