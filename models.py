from pydantic import BaseModel
from typing import List, Dict, Any

class PromptRequest(BaseModel):
    prompt: str

class PromptResponse(BaseModel):
    id: int
    prompt: str
    response: str
    timestamp: str

class SimilarRequest(BaseModel):
    prompt: str