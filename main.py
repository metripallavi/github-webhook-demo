from fastapi import FastAPI, Request

app = FastAPI(title="GitHub Webhook Demo")


@app.get("/")
def home():
    return {"message": "Server is running"}


@app.post("/webhook")
async def github_webhook(request: Request):
    payload = await request.json()

    print("=" * 50)
    print("GitHub Webhook Received!")
    print(payload)
    print("=" * 50)

    return {
        "status": "success",
        "message": "Webhook received"
    }