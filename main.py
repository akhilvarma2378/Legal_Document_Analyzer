from fastapi import FastAPI

app = FastAPI(
    title="Legal Document Analyzer",
    description="AI-powered contract review and risk analysis using LangGraph",
    version="0.1.0",
)

@app.get("/health")
async def health():
    return {"status": "ok"}
