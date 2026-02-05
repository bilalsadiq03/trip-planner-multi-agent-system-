import os
import json
from typing import Type, TypeVar
from pydantic import BaseModel
from openai import OpenAI

T = TypeVar("T", bound=BaseModel)

class LLMClient:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        self.client = OpenAI(api_key=api_key)
        self.model = model
        
    def generate_structured(self, system_prompt: str, user_prompt: str, output_schema: Type[T]) -> T:
        schema_json = output_schema.model_json_schema()

        full_system_prompt = f"""You are a helpful AI that MUST output JSON strictly following this schema:
         {json.dumps(schema_json, indent=2)}

        Rules:
        - Output only valid JSON
        - Do not add explanations
        - Do not add extra fields
        - Do not wrap in markdown
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": full_system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2
        )

        content = response.choices[0].message.content

        try:
            data = json.loads(content)
        except json.JSONDecodeError as e:
            raise ValueError(f"Model did not return JSON: {content}") from e
        
        try:
            return output_schema.model_validate(data)
        except Exception as e:
            raise ValueError(f"Model output did not match schema: {data}") from e
    