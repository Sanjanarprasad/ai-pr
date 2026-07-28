from fastapi import APIRouter
from app.models import GitHubWebhook
from app.services.pr_service import get_pr_files

router = APIRouter()


@router.post("/webhook")
async def github_webhook(payload: GitHubWebhook):

    print("\n========== NEW PR EVENT ==========")

    print(f"Action      : {payload.action}")
    print(f"Repository  : {payload.repository.full_name}")
    print(f"PR Number   : {payload.pull_request.number}")
    print(f"PR Title    : {payload.pull_request.title}")
    print(f"Author      : {payload.pull_request.user.login}")

    # Fetch changed files from the PR
    files = get_pr_files(
        payload.repository.full_name,
        payload.pull_request.number
    )

    print("\nChanged Files:")

    for file in files:
        print(file.filename)

    print("==================================\n")

    return {
        "status": "received"
    }