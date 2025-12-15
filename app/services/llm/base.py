from abc import ABC, abstractmethod
from typing import Dict


class LLMProvider(ABC):
    @abstractmethod
    def extract_sa_fields(self, user_query: str, allowed_fields: Dict) -> Dict:
        """
        Convert user text into SA standard fields (brand, price.max, color, etc).
        Return dict like:
        {
          "q": "...",
          "brand": ["..."],
          "price": {"max": 1000},
          ...
        }
        """
        raise NotImplementedError
