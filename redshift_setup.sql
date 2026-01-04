CREATE TABLE log_metrics (
    window_start TIMESTAMP,
    window_end TIMESTAMP,
    service VARCHAR(50),
    level VARCHAR(10),
    avg_response_time FLOAT
);