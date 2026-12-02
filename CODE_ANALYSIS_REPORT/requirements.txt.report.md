# `requirements.txt`

## Current contents
The file contains only `chromadb`.

## Role and risk
The source imports packages including Peewee, python-dotenv, FastAPI, Pydantic, Streamlit, Requests, Sentence Transformers, Ollama, and pytest-related tooling, but they are not declared in this manifest. A clean environment built only from this file is unlikely to run the complete project. Version pins are absent, so dependency resolution is not reproducible.

The existing virtual environment and local installation state were excluded from source analysis. The manifest itself does not define Python version, database driver, Ollama requirements, or model-download prerequisites.
