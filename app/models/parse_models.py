from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class ParseRequest(BaseModel):
    client_id: str = Field(..., min_length=2)
    user_query: str = Field(..., min_length=1)


class ClientFilter(BaseModel):
    field: str
    op: str
    value: Any


class ParseResponse(BaseModel):
    client_id: str
    original_query: str
    normalized: Dict[str, Any]
    debug: Optional[Dict[str, Any]] = None
