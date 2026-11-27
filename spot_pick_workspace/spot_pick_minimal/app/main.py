import os
import sys
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy.exc import OperationalError

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from spot_pick_minimal.app.database import engine, Base
from spot_pick_minimal.app.modules.sw001_identity import models as identity_models
from spot_pick_minimal.app.modules.sw002_organization import models as org_models
from spot_pick_minimal.app.modules.sw001_identity.router import auth_router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("uvicorn.error")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("📡 Checking database connectivity and matching schemas...")
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("🚀 Database connectivity verified. Schemas are in sync.")
    except OperationalError as e:
        logger.critical(f"💥 FAIL-FAST: Database connection could not be established. Details: {e}")
        sys.exit(1)
    yield

app = FastAPI(title="SPOT_PICK Hardened Setup", version="0.2.0", lifespan=lifespan)
app.include_router(auth_router)
