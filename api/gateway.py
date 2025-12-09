from typing import Dict, Any
from .providers.openai_provider import OpenAIProvider


CUN_MODEL_ID = "ft:gpt-4.1-mini-2025-04-14:cun-ia::CBqqNzuY"

ROUTING_RULES = [

    {
        "match": lambda text: "cun" in text.lower(),
        "provider": "openai",
        "model": CUN_MODEL_ID
    },


    {
        "match": lambda text: "summarize" in text.lower(),
        "provider": "openai",
        "model": "ft-summarizer-v1"
    },

    {
        "match": lambda text: any(w in text.lower() for w in ["code", "function", "python", "js"]),
        "provider": "openai",
        "model": "gpt-4o-code"
    },

    {
        "match": lambda text: True,
        "provider": "openai",
        "model": "gpt-4o-mini"
    },
]

PROVIDERS = {
    "openai": OpenAIProvider(),
}

def select_route(prompt: str, metadata: Dict[str, Any]) -> Dict[str, Any]:
    for rule in ROUTING_RULES:
        try:
            if rule["match"](prompt):
                return {"provider": rule["provider"], "model": rule["model"]}
        except Exception:
            continue
    return {"provider": "openai", "model": "gpt-4o-mini"}

def call_gateway(prompt: str, metadata: Dict[str, Any]) -> Dict[str, Any]:
    sel = select_route(prompt, metadata)
    provider = PROVIDERS.get(sel["provider"])
    if not provider:
        raise RuntimeError(f"Provider {sel['provider']} not registered")

    result = provider.call_model(
        model=sel["model"],
        prompt=prompt,
        metadata=metadata
    )

    return {
        "route": sel,
        "result": result
    }
