from llm_client import LLMClient
from schemas import PlannerOutput, ExecutionResult, VerificationResult


class VerifierAgent:
    def __init__(self):
        self.llm = LLMClient()

    def verify(
        self,
        user_query: str,
        plan: PlannerOutput,
        execution: ExecutionResult,
    ) -> VerificationResult:
        system_prompt = """
You are the Verifier Agent in a multi-agent system.

Your job:
- Check whether the plan and execution results satisfy the user's request
- Identify missing information, logical issues, or gaps
- Decide if the result is acceptable or not

Rules:
- If everything looks good, set is_valid = true and issues = []
- If something is missing or wrong, set is_valid = false and list issues clearly
- Be strict but fair
- Output MUST be valid JSON matching the schema
- Do NOT include explanations outside JSON
"""

        user_prompt = f"""
User request:
{user_query}

Plan:
{plan.model_dump()}

Execution Result:
{execution.model_dump()}

Verify whether this satisfies the user's request.
"""

        verification: VerificationResult = self.llm.generate_structured(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            output_schema=VerificationResult,
        )

        return verification
