import re
from typing import Dict
from app.services.llm.base import LLMProvider


class DummyLLM(LLMProvider):
    def extract_sa_fields(self, user_query: str, allowed_fields: Dict) -> Dict:
        text = user_query.lower()

        out = {"q": user_query}

        # naive price: "under 10k" or "under 10000"
        m = re.search(r"under\s+(\d+)\s*k", text)
        if m:
            out["price"] = {"max": int(m.group(1)) * 1000}
        else:
            m2 = re.search(r"under\s+(\d+)", text)
            if m2:
                out["price"] = {"max": int(m2.group(1))}

        # naive colors
        for c in ["red", "blue", "black", "white", "green"]:
            if c in text:
                out["color"] = [c]
                break

        # naive brand capture: "nike" example
        for b in ["nike", "adidas", "apple", "samsung"]:
            if b in text:
                out["brand"] = [b.title()]
                break

        # naive size: "size 42"
        m3 = re.search(r"size\s+(\d+)", text)
        if m3:
            out["size"] = [m3.group(1)]

        # naive q cleanup: remove common words
        # (later LLM will do this properly)
        out["q"] = user_query

        return out


dummy_llm = DummyLLM()
