from fastapi import APIRouter, HTTPException
from app.models.client_schema import ClientSchemaV1
from app.services.schema_registry.registry import registry

router = APIRouter(prefix="/v1/clients", tags=["clients"])


@router.post("/register")
def register_client_schema(schema: ClientSchemaV1):
    # basic check: must include at least q mapping
    if "q" not in schema.field_mappings:
        raise HTTPException(status_code=400, detail="field_mappings must include 'q'")

    registry.save(schema)
    return {"ok": True, "client_id": schema.client_id, "schema_version": schema.schema_version}


@router.get("/{client_id}")
def get_client_schema(client_id: str):
    s = registry.get(client_id)
    if not s:
        raise HTTPException(status_code=404, detail="client not found")
    return s
