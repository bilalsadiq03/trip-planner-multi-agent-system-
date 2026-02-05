from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv

from schemas import PlanRequest, FinalPlanResponse
from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
from agents.verifier import VerifierAgent

load_dotenv()

app = FastAPI(title="TrulyMadly Gen AI Multi-agent Assignment")

planner_agent = PlannerAgent()
executor_agent = ExecutorAgent()
verifier_agent = VerifierAgent()

@app.get('/')
def health_check():
    return {"status": "ok"}

@app.post('/plan', response_model=FinalPlanResponse)
def create_plan(request: PlanRequest):
    try:
        plan = planner_agent.create_plan(request.query)

        execution = executor_agent.execute(plan)
        verification = verifier_agent.verify(
            user_query=request.query,
            plan=plan,
            execution=execution,
        )

        if verification.is_valid:
            final_text = (
                f"Here is your plan for {plan.city}. "
                f"Weather: {execution.weather.condition if execution.weather else 'N/A'}. "
                f"Suggested places: "
                + ", ".join([p.name for p in execution.places.places]) if execution.places else "No places found."
            )
        else:
           final_text = (
                "The system could not produce a fully valid plan. Issues: "
                + "; ".join(verification.issues)
            )
           
        return FinalPlanResponse(
            query=request.query,
            plan=plan,
            execution=execution,
            verification=verification,
            final_ans=final_text,
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))