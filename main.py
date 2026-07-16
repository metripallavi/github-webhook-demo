from fastapi import FastAPI, Request

app = FastAPI(title="GitHub Webhook Demo")


@app.get("/")
def home():
    return {"message": "Server is running"}


@app.post("/webhook")
async def github_webhook(request: Request):
    event = request.headers.get("X-GitHub-Event")
    payload = await request.json()

    print("=" * 50)
    print(f"GitHub Event: {event}")

    if event == "ping":
        print("🏓 GitHub verified the webhook!")

    elif event == "push":
        print(f"Repository : {payload['repository']['full_name']}")
        print(f"Branch     : {payload['ref'].split('/')[-1]}")
        print(f"Pusher     : {payload['pusher']['name']}")
        print(f"Commit     : {payload['head_commit']['message']}")

    else:
        print(payload)

    print("=" * 50)

    return {
        "status": "success",
        "message": "Webhook received"
    }