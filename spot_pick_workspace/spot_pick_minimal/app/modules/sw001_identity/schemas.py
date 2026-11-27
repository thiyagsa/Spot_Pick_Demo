from pydantic import BaseModel
from uuid import UUID

class LoginRequest(BaseModel):
    username: str
    password_plain: str
    target_trade_center_id: UUID

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "Bearer"
    role_id: str
    active_trade_center_id: UUID
