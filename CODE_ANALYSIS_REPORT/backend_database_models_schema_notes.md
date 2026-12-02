# Database and schema batch notes

The ORM model layer is implemented in `backend/database/models.py`; the six files under `backend/schemas/` are currently empty. This is an important architectural distinction: Peewee models provide persistence mappings, but they are not FastAPI/Pydantic request-validation schemas. The API audit must verify whether routes validate payloads directly or rely on unimplemented schema modules.
