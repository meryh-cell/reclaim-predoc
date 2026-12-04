
import json
import ollama
from exercise import load_data, find_best_route

MODEL = "qwen2.5:3b"


def get_route_recommendation(journey_id: str) -> str:
    """Recommend the best route using the stored user preference."""

    routes, feedback = load_data()

    max_extra_minutes = int(
        feedback.loc[0, "max_extra_minutes"]
    )

    result = find_best_route(
        routes,
        journey_id,
        max_extra_minutes
    )

    if result is None:
        return f"No routes found for {journey_id}"

    fastest, best = result

    recommendation = {
        "journey_id": journey_id,
        "fastest_route": fastest["route_id"],
        "recommended_route": best["route_id"],
        "extra_time_minutes": int(
            best["duration_min"] - fastest["duration_min"]
        ),
        "pm25_ug_m3": float(best["pm25_ug_m3"])
    }

    return json.dumps(recommendation)


def main():
    messages = [
        {
            "role": "user",
            "content": (
                "Recommend the best route for journey J01. "
                "Use the route recommendation tool."
            )
        }
    ]

    response = ollama.chat(
        model=MODEL,
        messages=messages,
        tools=[get_route_recommendation]
    )

    if not response.message.tool_calls:
        print("The model did not call a tool.")
        print(response.message.content)
        return

    messages.append(response.message)

    for tool_call in response.message.tool_calls:
        function_name = tool_call.function.name
        arguments = tool_call.function.arguments

        if function_name == "get_route_recommendation":
            result = get_route_recommendation(**arguments)
        else:
            result = "Unknown tool"

        print("Tool result:", result)

        messages.append({
            "role": "tool",
            "name": function_name,
            "content": result
        })

    print("Sending tool result back to Qwen...")

    final_response = ollama.chat(
    model=MODEL,
    messages=messages
     )

    print("Qwen responded successfully.")
    print("Final answer:")
    print(final_response.message.content)


if __name__ == "__main__":
    main()
