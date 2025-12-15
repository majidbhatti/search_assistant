from typing import Any, Dict, List
from app.models.client_schema import ClientSchemaV1


def sa_to_client_filters(sa_fields: Dict[str, Any], schema: ClientSchemaV1) -> List[Dict[str, Any]]:
    filters: List[Dict[str, Any]] = []

    mappings = schema.field_mappings

    # helper
    def add(field_key: str, op: str, value: Any):
        mapping = mappings.get(field_key)
        if not mapping:
            return
        # validate op is allowed
        if op not in mapping.ops:
            return
        filters.append({"field": mapping.target, "op": op, "value": value})

    # brand, color, size: -> "in"
    if "brand" in sa_fields:
        add("brand", "in", sa_fields["brand"])

    if "color" in sa_fields:
        add("color", "in", sa_fields["color"])

    if "size" in sa_fields:
        add("size", "in", sa_fields["size"])

    # price range
    if "price" in sa_fields:
        p = sa_fields["price"] or {}
        if "max" in p:
            add("price", "<=", p["max"])
        if "min" in p:
            add("price", ">=", p["min"])

    # rating_min
    if "rating_min" in sa_fields:
        add("rating_min", ">=", sa_fields["rating_min"])

    # boolean
    if "in_stock" in sa_fields:
        add("in_stock", "equals", bool(sa_fields["in_stock"]))

    # q
    # For q, we don’t add to filters list; we keep it as query string.
    return filters
