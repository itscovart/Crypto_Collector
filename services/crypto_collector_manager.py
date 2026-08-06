import time
from requests.exceptions import HTTPError, ConnectionError, Timeout, JSONDecodeError

from ..database.config import get_connection
from ..api.client import get_latest_quotes
from .data_manager import process_data
from .database_manager import save_records
from .log_manager import save_log


def run_crypto_collector():
    connection = get_connection()
    while True:
        try:
            data = get_latest_quotes()
            records_registered = len(data["data"])
            records, records_received = process_data(data)
            save_records(connection, records)
            status = data["status"]
            save_log(
                connection,
                http_code=200,
                **status,
                records_received=records_received,
                records_registered=records_registered
            )
            print("Information saved correctly")

        except HTTPError as error:
            response = error.response

            if response is not None:

                try:
                    status = response.json().get("status", {})

                except JSONDecodeError:
                    status = {}

                status.setdefault(
                    "error_message",
                    response.text or "HTTP request failed",
                )

                save_log(http_code=response.status_code, **status)

            else:
                save_log(connection, http_code=None, error_message=str(error))

        except Timeout:
            save_log(
                connection,
                http_code=408,
                error_message="The request exceed the limit time",
            )

        except ConnectionError:
            save_log(
                connection,
                http_code=503,
                error_message="The API connection is not reachable",
            )

        time.sleep(240)

    connection.close()
