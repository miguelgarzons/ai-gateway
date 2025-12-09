from ninja import NinjaAPI, Schema
from typing import Optional, Dict, Any
from .gateway import call_gateway

api = NinjaAPI()

class GatewayIn(Schema):
    prompt: str
    metadata: Dict[str, Any] = {}
    provider_hint: Optional[str] = None   

class GatewayOut(Schema):
    route: Dict[str, str]
    result: Dict[str, Any]

@api.post("/gateway/", response=GatewayOut)
def gateway(request, payload: GatewayIn):

    if payload.provider_hint:
        parts = payload.provider_hint.split(":", 1)
        if len(parts) == 2:
            provider, model = parts
            res = call_gateway(payload.prompt, {**payload.metadata, "force": {"provider": provider, "model": model}})
            return res
    return call_gateway(payload.prompt, payload.metadata)
