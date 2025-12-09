# api/providers/openai_provider.py
import os
from typing import Any, Dict
from .base import ProviderBase

from openai import OpenAI


class OpenAIProvider(ProviderBase):
    name = "openai"

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise RuntimeError("OPENAI_API_KEY not set")

        # 🚀 Crear cliente correctamente
        self.client = OpenAI(
            api_key=self.api_key,
            organization=os.getenv("OPENAI_ORG_ID"),
            project=os.getenv("OPENAI_PROJECT_ID"),
        )

    def call_model(self, model: str, prompt: str, metadata: Dict[str, Any]) -> Dict[str, Any]:

        print("📌 Llamando modelo:", model)

        # ⚙️ Opciones extras de metadata
        options = metadata.get("openai_options", {}) or {}

        # ❌ NO uses organization aquí
        # if model.startswith("ft:"):
        #     options.setdefault("organization", org)

        # 🚀 Llamada a completion
        resp = self.client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            **options,
        )

        # 📄 Extraer output
        msg = resp.choices[0].message
        text = getattr(msg, "content", None) or str(msg)

        return {
            "provider": "openai",
            "model": model,
            "output": text,
            "raw": resp,
        }
