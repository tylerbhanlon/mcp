from fastapi import FastAPI
from application.routers import mcp_router

app = FastAPI()

app.include_router(mcp_router.router)