from pprint import pprint
from requests.exceptions import HTTPError, ConnectionError, Timeout, JSONDecodeError

from ..api.client import get_latest_quotes
from .data_manager import process_data
from .database_manager import save_data
from .log_manager import save_log


def run_cripto_collector():
    try:
        data = get_latest_quotes()
        records = process_data(data)
        pprint(records)
        save_data(records)

    except HTTPError as error:
        response = error.response

        if response is not None:
            http_code = response.status_code

            try:
                status = response.json().get("status", {})

            except JSONDecodeError:
                status = {}

            save_log(
                http_code=http_code,
                error_message=status.get(
                    "error_message", response.text or "HTTP request failed"
                ),
                **status
            )
        else:
            save_log(http_code=None, error_message=str(error))

    except Timeout:
        save_log(http_code=408, error_message="The request exceed the limit time")

    except ConnectionError:
        save_log(http_code=503, error_message="The API connection is not reachable")
