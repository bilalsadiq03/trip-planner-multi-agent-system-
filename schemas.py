from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any


# ---- API Request -----
class PlanRequest(BaseModel):
    query: str = Field(..., description="User request, e.g., 'Plan a 1-day date in Delhi under 2000 INR'")

# ---- Palnner Output -----
class PlanStep(BaseModel):
    step_id: int
    description: str
    tool: Optional[str] = Field(None, description="Which tool to use: 'weather' or 'places' or None")
    tool_input: Optional[Dict[str, Any]] = Field(None, description="Input for the tool, if any")

class PlannerOutput(BaseModel):
    city: str
    budget: Optional[int] 
    steps: List[PlanStep]

# ---- Tool Outputs -----
class WeatherResult(BaseModel):
    city: str
    temperature: float
    condition: str

class Place(BaseModel):
    name: str
    category: str
    address: Optional[str]
    rating: Optional[float]

class PlacesResult(BaseModel):
    city: str
    places: List[Place]


# ---- Executor Output -----
class ExecutionResult(BaseModel):
    weather: Optional[WeatherResult] = None
    places: Optional[PlacesResult] = None
    raw_data: Dict[str, Any] = Field(default_factory=dict)


# ---- Verifier Output -----
class VerificationResult(BaseModel):
    is_valid: bool
    issues: Optional[List[str]] = Field(default_factory=list)
    notes: Optional[str] = None


# ---- Final Response ----
class FinalPlanResponse(BaseModel):
    quer: str
    plan: PlannerOutput
    execution: ExecutionResult
    verification: VerificationResult
    final_ans: str