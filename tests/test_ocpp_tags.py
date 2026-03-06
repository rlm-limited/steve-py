import os
from base64 import b64encode

from dotenv import load_dotenv

from steve import Client
from steve.api.ocpp_tag_controller import create, get
from steve.models.api_error_response import ApiErrorResponse
from steve.models.ocpp_tag_form import OcppTagForm
from steve.models.ocpp_tag_overview import OcppTagOverview

load_dotenv()

USERNAME = os.environ["USERNAME"]
PASSWORD = os.environ["PASSWORD"]
BASE_URL = os.environ["BASE_URL"]


def test_create_tag(client: Client) -> None:
    body = OcppTagForm(
        id_tag="0783089341",
        parent_id_tag="MPRW",
        max_active_transaction_count=1,
    )
    response = create.sync_detailed(client=client, body=body).parsed
    if isinstance(response, OcppTagOverview):
        print(response.to_dict())
    elif isinstance(response, ApiErrorResponse):
        print(response.to_dict())
    else:
        print("Unexpected response type")


def test_get_specific_tag(client: Client) -> None:
    tag_id = "0783089339"
    response = get.sync_detailed(client=client, id_tag=tag_id).parsed
    if isinstance(response, list):
        print(response[0].to_dict())
    elif isinstance(response, ApiErrorResponse):
        print(response.to_dict())
    else:
        print("Unexpected response type")
    


if __name__ == "__main__":
    client = Client(base_url=BASE_URL, 
                    headers={
                        "Authorization": f"Basic {b64encode(f'{USERNAME}:{PASSWORD}'.encode()).decode()}"
                    })
    test_create_tag(client=client)
    print("\n")
    test_get_specific_tag(client=client)