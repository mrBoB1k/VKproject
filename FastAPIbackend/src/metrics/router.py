from fastapi import APIRouter, Response
from prometheus_client import generate_latest


router = APIRouter(
    prefix="/api/metrics",
    tags=["/api/metrics"]
)

@router.get("/metrics")
def metrics():
    return Response(
        generate_latest(),
        media_type="text/plain"
    )