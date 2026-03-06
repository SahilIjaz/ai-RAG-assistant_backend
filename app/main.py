from fastapi import FastAPI
from app.routes.ai_routes import router as ai_router
from app.routes.document_routes import router as doc_router

app = FastAPI()

app.include_router(ai_router)
app.include_router(doc_router)


@app.get("/")
def home():
    return {"message": "AI Backend Running 🚀"}