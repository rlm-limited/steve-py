# Documentation

## Generating the client

```sh
openapi-python-client generate --path open-api-client.json --config ./open-api-client-config.json
```

## Fix the OpenAPI spec (recommended — gives you typed error responses in the client)

Replace all */* with application/json in the error response sections:

```sh  
sed 's|"\*/\*"|"application/json"|g' ./docs/openapi.json > ./docs/openapi.json
```
