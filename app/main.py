from fastapi import FastAPI, Request
from fastapi.responses import Response
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
import time
import psutil

from metrics import REQUEST_COUNT, REQUEST_LATENCY

app = FastAPI(
    title="Monitoring Assignment API"
)


@app.middleware("http")
async def metrics_middleware(request: Request, call_next):

    start = time.time()

    response = await call_next(request)

    duration = time.time() - start

    REQUEST_COUNT.labels(
        request.method,
        request.url.path
    ).inc()

    REQUEST_LATENCY.labels(
        request.url.path
    ).observe(duration)

    return response


@app.get("/")
def home():

    return {
        "message": "Monitoring Assignment Running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.get("/cpu")
def cpu():

    return {
        "cpu": psutil.cpu_percent(interval=1)
    }


@app.get("/memory")
def memory():

    return {
        "memory": psutil.virtual_memory().percent
    }


@app.get("/metrics")
def metrics():

    return Response(
        generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )