from fastapi import APIRouter, HTTPException
from app.models.parse_models import ParseRequest, ParseResponse
from app.services.schema_registry.registry import registry
from app.services.parser.parse_query import parse_user_query
from app.core.config import settings

router = APIRouter(prefix="/v1", tags=["parse"])


@router.post("/parse", response_model=ParseResponse)
def parse(req: ParseRequest):
    schema = registry.get(req.client_id)
    if not schema:
        raise HTTPException(status_code=404, detail="client schema not registered")

    result = parse_user_query(req.user_query, schema)

    resp = {
        "client_id": req.client_id,
        "original_query": req.user_query,
        "normalized": {
            "q": result["q"],
            "filters": result["filters"]
        }
    }

    if settings.DEBUG:
        resp["debug"] = {"sa_fields": result["sa_fields"]}

    return resp
