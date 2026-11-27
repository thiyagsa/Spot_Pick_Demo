from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select, and_, or_
from datetime import datetime, timezone
from spot_pick_minimal.app.database import get_db
from spot_pick_minimal.app.modules.sw001_identity.models import User
from spot_pick_minimal.app.modules.sw001_identity.schemas import LoginRequest, TokenResponse
from spot_pick_minimal.app.modules.sw001_identity.service import create_access_token
from spot_pick_minimal.app.modules.sw002_organization.models import UserTradeCenterMapping

auth_router = APIRouter(prefix="/api/v1/auth", tags=["Identity & Access"])

@auth_router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.execute(select(User).where(User.username == payload.username)).scalar_one_or_none()
    
    if not user or user.status != "ACTIVE" or user.password_hash != payload.password_plain:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="AUTHENTICATION_FAILED")
        
    if user.role_id != "R-001":
        now = datetime.now(timezone.utc).replace(tzinfo=None)
        
        mapping_stmt = select(UserTradeCenterMapping).where(
            and_(
                UserTradeCenterMapping.user_id == user.id,
                UserTradeCenterMapping.trade_center_id == payload.target_trade_center_id,
                or_(
                    UserTradeCenterMapping.mapping_type == "PRIMARY",
                    UserTradeCenterMapping.valid_until >= now
                )
            )
        )
        has_access = db.execute(mapping_stmt).scalar_one_or_none()
        if not has_access:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="UNAUTHORIZED_LOCATION_ACCESS")
            
    token = create_access_token(data={"sub": str(user.id), "role_id": user.role_id, "active_trade_center_id": str(payload.target_trade_center_id)})
    return {"access_token": token, "role_id": user.role_id, "active_trade_center_id": payload.target_trade_center_id}
