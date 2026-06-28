from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes.tasks import router as tasks_router

app = FastAPI(title="TaskFlow API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(tasks_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
