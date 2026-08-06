from requests import get
from ..utils.query_loader import get_query


def save_log(
    connection,
    http_code,
    error_code=None,
    error_message=None,
    credit_count=0,
    timestamp=None,
    records_received=None,
    records_registered=None,
    **kwargs
):
    INSERT_LOG_QUERY = get_query("insert_logs.sql")
    cursor = connection.cursor()
    cursor.execute(
        INSERT_LOG_QUERY,
        (
            timestamp,
            int(http_code),
            error_code,
            error_message,
            int(credit_count),
            records_received,
            records_registered,
        ),
    )

    connection.commit()
