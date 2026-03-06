import datetime
import os
from base64 import b64encode

from dotenv import load_dotenv

from steve import Client
from steve.api.ocpp_operations_controller import remote_start_transaction, remote_stop_transaction
from steve.api.transaction_controller import get_1
from steve.models.api_error_response import ApiErrorResponse
from steve.models.ocpp_operation_response_remote_start_stop_status import OcppOperationResponseRemoteStartStopStatus
from steve.models.remote_start_transaction_params import RemoteStartTransactionParams
from steve.models.remote_stop_transaction_params import RemoteStopTransactionParams

load_dotenv()

USERNAME = os.environ["USERNAME"]
PASSWORD = os.environ["PASSWORD"]
CHARGEBOX_ID = os.environ["CHARGEBOX_ID"]
BASE_URL = os.environ["BASE_URL"]

TAG_ID = "0783089339"
CONNECTOR_ID = 1


def test_remote_start_transaction(client: Client) -> None:
    body = RemoteStartTransactionParams(
        charge_box_id_list=[CHARGEBOX_ID],
        id_tag=TAG_ID,
        connector_id=CONNECTOR_ID,
    )
    response = remote_start_transaction.sync_detailed(client=client, body=body).parsed

    if isinstance(response, OcppOperationResponseRemoteStartStopStatus):
        print("Start response:", response.to_dict())

        # Verify the task was accepted
        success = response.success_responses
        if success:
            print("Task accepted:", success[0].to_dict() if hasattr(success[0], "to_dict") else success[0])
        elif response.error_responses:
            print("Task error:", response.error_responses)
        elif response.exceptions:
            print("Task exception:", response.exceptions)

        # Query for the active transaction to get the transaction id
        now = datetime.datetime.now(tz=datetime.timezone.utc)
        transactions = get_1.sync_detailed(
            client=client,
            charge_box_id=[CHARGEBOX_ID],
            connector_id=CONNECTOR_ID,
            ocpp_id_tag=[TAG_ID],
            type_="ACTIVE",
            from_=now - datetime.timedelta(minutes=5),
        ).parsed

        if isinstance(transactions, list) and transactions:
            tx = transactions[0]
            print("Active transaction:", tx.to_dict())
            print("Transaction ID:", tx.id)
        elif isinstance(transactions, ApiErrorResponse):
            print("Query error:", transactions.to_dict())
        else:
            print("No active transaction found")

    elif isinstance(response, ApiErrorResponse):
        print("API error:", response.to_dict())
    elif response is None:
        print("No response parsed (unexpected status code)")


def test_remote_stop_transaction(client: Client, transaction_id: int) -> None:
    body = RemoteStopTransactionParams(
        charge_box_id_list=[CHARGEBOX_ID],
        transaction_id=transaction_id,
    )
    response = remote_stop_transaction.sync_detailed(client=client, body=body).parsed

    if isinstance(response, OcppOperationResponseRemoteStartStopStatus):
        print("Stop response:", response.to_dict())

        # Verify the task was accepted
        success = response.success_responses
        if success:
            print("Task accepted:", success[0].to_dict() if hasattr(success[0], "to_dict") else success[0])
        elif response.error_responses:
            print("Task error:", response.error_responses)
        elif response.exceptions:
            print("Task exception:", response.exceptions)

    elif isinstance(response, ApiErrorResponse):
        print("API error:", response.to_dict())
    elif response is None:
        print("No response parsed (unexpected status code)")

    # Query the transaction to verify it is stopped
    transactions = get_1.sync_detailed(
        client=client,
        transaction_pk=[transaction_id],
    ).parsed

    if isinstance(transactions, list) and transactions:
        tx = transactions[0]
        print("Transaction details:", tx.to_dict())
        if isinstance(tx.stop_timestamp, datetime.datetime):
            print("Transaction stopped at:", tx.stop_timestamp)
        else:
            print("Transaction does not have a stop timestamp yet")
    elif isinstance(transactions, ApiErrorResponse):
        print("Query error:", transactions.to_dict())
    else:
        print("Transaction not found")


if __name__ == "__main__":
    client = Client(
        base_url=BASE_URL,
        headers={
            "Authorization": f"Basic {b64encode(f'{USERNAME}:{PASSWORD}'.encode()).decode()}"
        },
    )

    # Step 1: Start the transaction and retrieve the transaction ID
    # print("=== Remote Start Transaction ===")
    # test_remote_start_transaction(client=client)

    # Step 2: Provide the transaction ID from the output above, then stop it
    transaction_id = 5
    print("\n=== Remote Stop Transaction ===")
    test_remote_stop_transaction(client=client, transaction_id=transaction_id)
