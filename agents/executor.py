from schemas import PlannerOutput, ExecutionResult
from tools.weather import get_weather
from tools.places import search_places


class ExecutorAgent:
    def execute(self, plan: PlannerOutput) -> ExecutionResult:
        result = ExecutionResult(raw_data={})

        for step in plan.steps:
            if step.tool == "weather":
                city = step.tool_input.get("city", plan.city) if step.tool_input else plan.city
                weather = get_weather(city)
                result.weather = weather
                result.raw_data["weather"] = weather.model_dump()

            elif step.tool == "places":
                city = step.tool_input.get("city", plan.city) if step.tool_input else plan.city
                query = step.tool_input.get("query", "cafe") if step.tool_input else "cafe"
                places = search_places(city, query=query)
                result.places = places
                result.raw_data["places"] = places.model_dump()

            else:
                continue

        return result
