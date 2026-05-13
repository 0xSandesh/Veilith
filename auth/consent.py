import jwt
import os
from datetime import datetime, timedelta

SECRET_KEY = os.environ.get("VEILITH_SECRET", "veilith-default-dev-key-change-in-production")

class CampaignAuthorization:
    def create_authorization(self, operator: str, target_domain: str,
                              scope: list, expiry_days: int = 30) -> str:
        payload = {
            "operator": operator,
            "domain": target_domain,
            "scope": scope,
            "iat": datetime.utcnow().isoformat(),
            "exp": (datetime.utcnow() + timedelta(days=expiry_days)).isoformat(),
        }
        return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    def validate(self, token: str, target_ip: str) -> bool:
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"],
                                options={"verify_exp": False})
        except jwt.InvalidTokenError as e:
            raise PermissionError(f"Invalid token: {e}")

        if datetime.utcnow() > datetime.fromisoformat(payload["exp"]):
            raise PermissionError("Token has expired.")

        if target_ip not in payload["scope"]:
            raise PermissionError(f"{target_ip} is outside authorized scope.")

        return True

    def decode(self, token: str) -> dict:
        return jwt.decode(token, SECRET_KEY, algorithms=["HS256"],
                         options={"verify_exp": False})
