from litellm.proxy._types import GenerateKeyRequest
from litellm._logging import verbose_proxy_logger

# Configuration for team-based key generation
TEAM_CONFIGS = {
    "admin": {
        "rpm_limit": 100,
        "tpm_limit": 50000,
        "models": ["code-model", "chat-model"],
        "duration": "30d",
    },
    "it": {
        "rpm_limit": 10,
        "tpm_limit": 5000,
        "models": ["code-model"],
        "duration": "30d",
    },
    "business": {
        "rpm_limit": 10,
        "tpm_limit": 5000,
        "models": ["chat-model"],
        "duration": "30d",
    },
}


async def custom_generate_key_fn(data: GenerateKeyRequest) -> dict:
    """Generate API key with team-specific rate limits and model access."""
    print("using custom key generation")

    if not data.key_alias:
        return {"decision": False, "message": "Invalid key_alias provided"}

    key_alias = data.key_alias.lower()

    # Find matching team configuration based on prefix
    config = None
    for team_prefix, team_config in TEAM_CONFIGS.items():
        if key_alias.startswith(team_prefix):
            config = team_config
            break

    if not config:
        verbose_proxy_logger.warning(f"Details: {data.model_dump()}")
        return {"decision": False, "message": "Invalid key alias provided"}

    # Apply team configuration to data object
    for key, value in config.items():
        setattr(data, key, value)

    return {"decision": True}
