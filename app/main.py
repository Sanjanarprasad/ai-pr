from fastapi import FastAPI
from app.webhook import router
from app.github_client import get_repo

app = FastAPI()

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "AI PR Reviewer Running 🚀"
    }


@app.get("/repo")
def repo():
    repo = get_repo("Sanjanarprasad/ai-pr")

    return {
        "name": repo.name,
        "owner": repo.owner.login
    }