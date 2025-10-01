
# Claims Processing API (FastAPI)

Minimal REST API for demo purposes with endpoints to create/list/get claims.

## Run locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
# open http://127.0.0.1:8000/docs
```

## Tests
```bash
pytest -q
```

## Docker
```bash
docker build -t claims-api .
docker run -p 8000:8000 claims-api
```
