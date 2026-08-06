INSERT INTO records_log(
    collected_at,
    http_status,
    error_code,
    error_message,
    credit_count,
    records_received,
    records_inserted
)
VALUES(?,?,?,?,?,?,?);
