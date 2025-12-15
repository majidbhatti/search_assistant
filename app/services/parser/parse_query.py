from typing import Dict, Any
from app.models.client_schema import ClientSchemaV1
from app.services.llm.dummy import dummy_llm
from app.services.translator.to_client_filters import sa_to_client_filters


def parse_user_query(user_query: str, schema: ClientSchemaV1) -> Dict[str, Any]:
    # allowed fields are schema.field_mappings keys
    allowed_fields = schema.field_mappings

    sa_fields = dummy_llm.extract_sa_fields(user_query, allowed_fields)
    client_filters = sa_to_client_filters(sa_fields, schema)

    # choose q
    q = sa_fields.get("q", user_query)

    return {
        "q": q,
        "filters": client_filters,
        "sa_fields": sa_fields
    }
