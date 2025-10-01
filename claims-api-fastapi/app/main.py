
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Dict
from uuid import uuid4

app = FastAPI(title="Claims Processing API", version="0.1.0")

class Claim(BaseModel):
    member_id: str = Field(..., description="Member identifier")
    amount: float = Field(..., ge=0, description="Claim amount in USD")
    status: str = Field(default="submitted", description="Claim status")

DB: Dict[str, Claim] = {}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/claims", response_model=dict)
def create_claim(claim: Claim):
    claim_id = str(uuid4())
    DB[claim_id] = claim
    return {"id": claim_id, "claim": DB[claim_id].dict()}

@app.get("/claims", response_model=List[dict])
def list_claims():
    return [{"id": k, **v.dict()} for k, v in DB.items()]

@app.get("/claims/{claim_id}", response_model=dict)
def get_claim(claim_id: str):
    if claim_id not in DB:
        raise HTTPException(status_code=404, detail="Not found")
    return {"id": claim_id, **DB[claim_id].dict()}
