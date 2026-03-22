from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from llm_client import LLMApiClient
from pipeline import AbsurdIdeaPipeline

app = FastAPI(title="Absurd Idea API")


class TopicRequest(BaseModel):
    topic: str


class PipelineResponse(BaseModel):
    topic: str
    absurd_idea: str
    critique: str


@app.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/ideas", response_model=PipelineResponse)
def generate_idea(payload: TopicRequest) -> PipelineResponse:
    try:
        client = LLMApiClient.from_env()
        pipeline = AbsurdIdeaPipeline(client)
        result = pipeline.run(payload.topic)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    return PipelineResponse(**result)
