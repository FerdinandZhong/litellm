from datetime import datetime, timedelta
from fastapi import Request
from litellm.proxy._types import UserAPIKeyAuth, LitellmUserRoles

# For situation without DB + Virtual Key

async def user_api_key_auth(request: Request, api_key: str) -> UserAPIKeyAuth:
    try:
        # Example: Comprehensive auth configuration
        if api_key.startswith("sk-admin-"):
            return UserAPIKeyAuth(
                api_key=api_key,
                user_role=LitellmUserRoles.PROXY_ADMIN,
                tpm_limit=50000,
                rpm_limit=100,
                models=["code-model", "chat-model"],
                allowed_routes=["/chat/completions"],
                expires=datetime.now() + timedelta(days=30),
                metadata={"department": "engineering", "cost_center": "ai_ops"}
            )
        elif api_key.startswith("sk-it-"):
            return UserAPIKeyAuth(
                api_key=api_key,
                user_role=LitellmUserRoles.INTERNAL_USER,
                tpm_limit=1000,
                rpm_limit=20,
                models=["code-model"],
                metadata={"project": "coding"}
            )
        elif api_key.startswith("sk-business-"):
            return UserAPIKeyAuth(
                api_key=api_key,
                user_role=LitellmUserRoles.INTERNAL_USER,
                tpm_limit=1000,
                rpm_limit=20,
                models=["chat-model"],
                metadata={"project": "chat"}
            )
        else:
            raise Exception("Invalid API key")
    except Exception:
        raise Exception("Authentication failed")