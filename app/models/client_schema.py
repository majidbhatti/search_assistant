from typing import Dict, List, Optional, Literal, Any
from pydantic import BaseModel, Field


FieldType = Literal["text", "number", "enum", "boolean"]
OpType = Literal["contains", "equals", "in", "<=", ">=", "between"]


class FieldMapping(BaseModel):
    target: str
    type: FieldType
    ops: List[OpType]


class ClientSchemaV1(BaseModel):
    schema_version: Literal["v1"] = "v1"
    client_id: str = Field(..., min_length=2)
    display_name: Optional[str] = None

    field_mappings: Dict[str, FieldMapping]
    enums: Dict[str, List[str]] = Field(default_factory=dict)
    synonyms: Dict[str, Any] = Field(default_factory=dict)  # keep flexible for V1
