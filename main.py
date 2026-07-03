from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from crew.agents import get_crew, fetch_web_trends_tool
from dotenv import load_dotenv
import os

load_dotenv()
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY")

app = FastAPI()

class TopicRequest(BaseModel):
    topic: str

@app.post("/research")
async def run_crew(request: TopicRequest):
    try:
        tech_crew = get_crew(request.topic)
        result = tech_crew.kickoff(inputs={'topic': request.topic})
        return {"result": str(result)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

