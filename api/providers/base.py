# api/providers/base.py
from typing import Any, Dict

class ProviderBase:
    """
    Interfaz que debe implementar cada proveedor.
    - `name`: identificador del provider
    - `call_model`: ejecutar inferencia y devolver dict normalizado
    """
    name = "base"

    def call_model(self, model: str, prompt: str, metadata: Dict[str,Any]) -> Dict[str,Any]:
        raise NotImplementedError()
