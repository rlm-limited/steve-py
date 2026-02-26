# Documentation

## Quickstart

### Step 1. Install the required dependencies with UV

```sh
uv sync --no-dev
```

### Step 2. Fix the OpenAPI spec (recommended — gives you typed error responses in the client)

Replace all */* with application/json in the error response sections:

```sh  
sed 's|"\*/\*"|"application/json"|g' ./docs/openapi.json > ./docs/openapi-fixed.json
```

### Step 3. Generating the client

```sh
openapi-python-client generate --path ./docs/openapi-fixed.json --config ./open-api-client-config.json --output-path ./steve
```
