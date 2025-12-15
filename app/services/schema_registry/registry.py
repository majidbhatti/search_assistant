import json
import os
from typing import Optional
from app.core.config import settings
from app.models.client_schema import ClientSchemaV1


class SchemaRegistry:
    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)

    def _path(self, client_id: str) -> str:
        safe = client_id.strip()
        return os.path.join(self.data_dir, f"{safe}.json")

    def save(self, schema: ClientSchemaV1) -> None:
        path = self._path(schema.client_id)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(schema.model_dump(), f, ensure_ascii=False, indent=2)

    def get(self, client_id: str) -> Optional[ClientSchemaV1]:
        path = self._path(client_id)
        if not os.path.exists(path):
            return None
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return ClientSchemaV1(**data)


registry = SchemaRegistry(settings.DATA_DIR)
