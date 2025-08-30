from pydantic import BaseModel
from typing import List, Optional

class GenerateRequest(BaseModel):
    model: str
    prompt: str
    max_tokens: Optional[int] = 512
    temperature: Optional[float] = 0.7
    stop_sequences: Optional[List[str]] = None
    top_p: Optional[float] = 1.0
    stream: Optional[bool] = False

class Choice(BaseModel):
    text: str
    index: int
    finish_reason: str

class GenerateResponse(BaseModel):
    id: str
    model: str
    created: int
    choices: List[Choice]
