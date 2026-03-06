import os
from base64 import b64encode

from dotenv import load_dotenv

from steve import Client
from steve.api.chargepoint_controller import get_connector_status
from steve.models.api_error_response import ApiErrorResponse
from steve.models.connector_status_response import ConnectorStatusResponse

load_dotenv()

USERNAME = os.environ["USERNAME"]
PASSWORD = os.environ["PASSWORD"]
CHARGEBOX_ID = os.environ["CHARGEBOX_ID"]
BASE_URL = os.environ["BASE_URL"]


def test_get_connector_status(client: Client) -> None:
    response = get_connector_status.sync_detailed(CHARGEBOX_ID, client=client).parsed

    if isinstance(response, list) and response:
        print(response[0].to_dict())
    elif isinstance(response, ApiErrorResponse):
        print(f"API error: {response.to_dict()}")
    elif response is None:
        print("No response parsed (unexpected status code)")


if __name__ == "__main__":
    client = Client(
        base_url=BASE_URL,
        headers={
            "Authorization": f"Basic {b64encode(f'{USERNAME}:{PASSWORD}'.encode()).decode()}"
        },
    )
    test_get_connector_status(client=client)
