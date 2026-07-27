from fastapi import APIRouter, Request

router = APIRouter()


@router.post("/webhook")
async def github_webhook(request: Request):
    payload = await request.json()

    print("=" * 60)
    print("📩 Webhook Received")
    print(payload)
    print("=" * 60)

    return {
        "status": "received"
    }