from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter(
    "fastapi_requests_total",
    "Total API Requests",
    ["method", "endpoint"]
)

REQUEST_LATENCY = Histogram(
    "fastapi_request_duration_seconds",
    "Request Latency",
    ["endpoint"]
)