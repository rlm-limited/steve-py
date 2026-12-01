# steve-py

Python SDK for SteVe. It has three packages:

| Package | What | Written by |
|---|---|---|
| `steve` | REST API client: commands such as remote stop, plus tags | **generated** from `docs/openapi.json` (see Quickstart below) |
| `steve_db` | read-only access to SteVe's database: chargers, connector status, heartbeats, transactions, meter readings | hand-written |
| `steve_sdk` | one entry point that uses both: reads from the database, commands through REST | hand-written |

Rule: nothing writes to SteVe's database. A database write never reaches a charger, because SteVe holds the charger's websocket and has to send the command itself.

```python
from steve_sdk import SteveSDK
from steve_db import TransactionQuery, TransactionStatus

sdk = SteveSDK(
    base_url="https://steve.example.com",
    username="api-user", password="api-password",          # a SteVe web user and its API password
    db_url="mysql+pymysql://ev_ro:...@replica:3306/stevedb", # a SELECT-only user, ideally on a replica
)
sdk.db.chargers(["CP-1", "CP-2"])                         # None = every charger, [] = none
sdk.db.transactions(["CP-1"], TransactionQuery(status=TransactionStatus.active))
sdk.db.latest_readings([1201, 1202])                      # many transactions in one query
sdk.commands.remote_stop("CP-1", 1201)                    # returns once the charger answers; never sleeps
```

Install the database extra with `pip install steve-py[db]` (it adds `sqlalchemy` and `pymysql`).

The SQL is written against steve_mp's schema (`src/main/resources/db/migration`, up to `V1_1_1`). A SteVe upgrade can break it, so run `tests/test_steve_db_live.py` against the new schema before rolling one out:

```sh
STEVE_TEST_DB_URL=mysql+pymysql://ev_ro:ev_ro@127.0.0.1:3307/stevedb uv run pytest tests/test_steve_db_*.py tests/test_steve_sdk_*.py
```

**Regenerating `steve/`** overwrites the project folder. The post-hook restores `README.md`, `pyproject.toml`, `.gitignore`, `steve_db/`, `steve_sdk/` and `tests/` from git, so **commit those first**: uncommitted changes to them are lost.

# REST client (`steve`) documentation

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
cd .. && openapi-python-client generate --path ./steve-py/docs/openapi-fixed.json --config ./steve-py/open-api-client-config.json --output-path ./steve-py --overwrite && cd steve-py
```

## Usage

First, create a client:

```python
from steve import Client

client = Client(base_url="https://api.example.com")
```

If the endpoints you're going to hit require authentication, use `AuthenticatedClient` instead:

```python
from steve import AuthenticatedClient

client = AuthenticatedClient(base_url="https://api.example.com", token="SuperSecretToken")
```

Now call your endpoint and use your models:

```python
from steve.models import MyDataModel
from steve.api.my_tag import get_my_data_model
from steve.types import Response

with client as client:
    my_data: MyDataModel = get_my_data_model.sync(client=client)
    # or if you need more info (e.g. status_code)
    response: Response[MyDataModel] = get_my_data_model.sync_detailed(client=client)
```

Or do the same thing with an async version:

```python
from steve.models import MyDataModel
from steve.api.my_tag import get_my_data_model
from steve.types import Response

async with client as client:
    my_data: MyDataModel = await get_my_data_model.asyncio(client=client)
    response: Response[MyDataModel] = await get_my_data_model.asyncio_detailed(client=client)
```

By default, when you're calling an HTTPS API it will attempt to verify that SSL is working correctly. Using certificate verification is highly recommended most of the time, but sometimes you may need to authenticate to a server (especially an internal server) using a custom certificate bundle.

```python
client = AuthenticatedClient(
    base_url="https://internal_api.example.com",
    token="SuperSecretToken",
    verify_ssl="/path/to/certificate_bundle.pem",
)
```

You can also disable certificate validation altogether, but beware that **this is a security risk**.

```python
client = AuthenticatedClient(
    base_url="https://internal_api.example.com",
    token="SuperSecretToken",
    verify_ssl=False
)
```

Things to know:

1. Every path/method combo becomes a Python module with four functions:
    1. `sync`: Blocking request that returns parsed data (if successful) or `None`
    1. `sync_detailed`: Blocking request that always returns a `Request`, optionally with `parsed` set if the request was successful.
    1. `asyncio`: Like `sync` but async instead of blocking
    1. `asyncio_detailed`: Like `sync_detailed` but async instead of blocking

1. All path/query params, and bodies become method arguments.
1. If your endpoint had any tags on it, the first tag will be used as a module name for the function (my_tag above)
1. Any endpoint which did not have a tag will be in `steve.api.default`

## Advanced customizations

There are more settings on the generated `Client` class which let you control more runtime behavior, check out the docstring on that class for more info. You can also customize the underlying `httpx.Client` or `httpx.AsyncClient` (depending on your use-case):

```python
from steve import Client

def log_request(request):
    print(f"Request event hook: {request.method} {request.url} - Waiting for response")

def log_response(response):
    request = response.request
    print(f"Response event hook: {request.method} {request.url} - Status {response.status_code}")

client = Client(
    base_url="https://api.example.com",
    httpx_args={"event_hooks": {"request": [log_request], "response": [log_response]}},
)

# Or get the underlying httpx client to modify directly with client.get_httpx_client() or client.get_async_httpx_client()
```

You can even set the httpx client directly, but beware that this will override any existing settings (e.g., base_url):

```python
import httpx
from steve import Client

client = Client(
    base_url="https://api.example.com",
)
# Note that base_url needs to be re-set, as would any shared cookies, headers, etc.
client.set_httpx_client(httpx.Client(base_url="https://api.example.com", proxies="http://localhost:8030"))
```
