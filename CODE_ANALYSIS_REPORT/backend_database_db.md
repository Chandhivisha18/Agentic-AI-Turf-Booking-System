# `backend/database/db.py`

## 1. Purpose and role
Creates the global Peewee database object used by the ORM models and database scripts. It is the connection configuration boundary for the project.

## 2. Imports and dependencies
- Line 1: standard-library `os` for environment lookup.
- Line 3: `load_dotenv` loads values from a local `.env` file.
- Line 4: `PostgresqlDatabase` is Peewee’s PostgreSQL database adapter.

`backend/database/models.py` imports `db`; initialization, seed, repository, and diagnostic scripts also use it indirectly or directly.

## 3. Line-by-line analysis
- Line 1: imports `os`.
- Line 3: imports dotenv loading.
- Line 4: imports the PostgreSQL adapter.
- Line 7: `load_dotenv()` searches for `.env` and places its values in the process environment.
- Lines 10-16: instantiate global `db` with `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and integer-converted `DB_PORT`.

The `int(os.getenv("DB_PORT"))` expression executes at import time. If the variable is missing or non-numeric, importing this module raises before the application can start.

## 4. Runtime/data flow
Importing any model or repository that imports the database constructs the connection configuration. Actual connection attempts occur later through `db.connect()` in scripts or tools.

## 5. Risks and concepts
- Missing environment validation produces an import-time `TypeError` or `ValueError`.
- The password is passed to a process-level object; logs must avoid printing it.
- A single global connection object is normal for Peewee, but connection lifecycle still must be managed per operation/request.
- The code assumes PostgreSQL even though no fallback or local SQLite configuration is present.
