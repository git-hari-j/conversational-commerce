from fastapi import FastAPI
from app.api.routers import chat, cart
from app.agents.orchestrator import create_graph

app = FastAPI(
    title="Conversational Web Shopper API",
    description="API for the Conversational Web Shopper application.",
    version="0.1.0",
)

@app.on_event("startup")
async def startup_event():
    app.state.graph = create_graph()

app.include_router(chat.router, prefix="/api")
app.include_router(cart.router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Welcome to the Conversational Web Shopper API"}
