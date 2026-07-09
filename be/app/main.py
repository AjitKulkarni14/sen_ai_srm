from fastapi import FastAPI

from app.api.email_api import router as email_router

from app.rag.load_knowledge import load_knowledge_base
from app.rag.faiss_store import build_vector_store

from app.api.thread_api import router as thread_router
from app.api.stats_api import router as stats_router
from app.api.analytics_api import router as analytics_router
from app.api.agent_api import router as agent_router
from app.api.status_api import router as status_router


app = FastAPI(title="SenAI CRM Intelligence System")

knowledge_chunks = load_knowledge_base()

build_vector_store(knowledge_chunks)

app.include_router(email_router)
app.include_router(thread_router)
app.include_router(stats_router)
app.include_router(analytics_router)
app.include_router(agent_router)
app.include_router(status_router)


@app.get("/")
def root():
    return {"message": "CRM System Running"}