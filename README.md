# nosedive-sandbox-backend

A minimal dependency-free Python API.

## Run

```sh
python app.py
```

Then open [http://localhost:8000/health](http://localhost:8000/health). It
returns JSON with the current UTC timestamp in ISO 8601 format:

```json
{"timestamp":"2026-09-02T00:00:00.000000Z"}
```
