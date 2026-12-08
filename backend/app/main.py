from fastapi import FastAPI

app = FastAPI()

@app.post("/test")
def test_api():
    return {
        "message": "API is working successfully"
    }

