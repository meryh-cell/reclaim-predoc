
import json
import ollama
try:
    from .exercise import load_data, find_best_route
except ImportError:
    from exercise import load_data, find_best_route

MODEL = "qwen2.5:3b"

def select_route(routes, journey_id, preference):
    journey_routes = routes[
        routes["journey_id"] == journey_id
    ]

    if journey_routes.empty:
        return None

    fastest = journey_routes.loc[
        journey_routes["duration_min"].idxmin()
    ]

    if preference == "fastest":
        return fastest

    if preference == "lowest_pollution":
        limit = fastest["duration_min"] + 5
    elif preference == "balanced":
        limit = fastest["duration_min"] + 3
    else:
        return None

    eligible = journey_routes[
        journey_routes["duration_min"] <= limit
    ]

    return eligible.sort_values(
        by=["pm25_ug_m3", "duration_min"]
    ).iloc[0]
def ask_user_preference():
    print("\nWhat matters most to you?")
    print("1. Fastest route")
    print("2. Lowest pollution")
    print("3. Balanced route")

    choices = {
        "1": "fastest",
        "2": "lowest_pollution",
        "3": "balanced"
    }

    while True:
        choice = input("Your choice (1, 2, or 3): ")

        if choice in choices:
            return choices[choice]

        print("Invalid choice. Please choose 1, 2, or 3.")
def get_route_recommendation(
    journey_id: str,
    preference: str
) -> str:
    """Recommend a route based on the user's preference."""

    routes, feedback = load_data()

    fastest = routes[
        routes["journey_id"] == journey_id
    ]

    if fastest.empty:
        return f"No routes found for {journey_id}"

    fastest_route = fastest.loc[
        fastest["duration_min"].idxmin()
    ]

    best = select_route(
        routes,
        journey_id,
        preference
    )

    if best is None:
        return "Invalid preference or no route found."

    recommendation = {
        "journey_id": journey_id,
        "preference": preference,
        "fastest_route": fastest_route["route_id"],
        "recommended_route": best["route_id"],
        "extra_time_minutes": int(
            best["duration_min"] - fastest_route["duration_min"]
        ),
        "pm25_ug_m3": float(best["pm25_ug_m3"])
    }

    return json.dumps(recommendation)

def main():
    journey_id = input("Enter journey ID (J01 or J02): ")

    user_request = input("What kind of route do you want? ")

    request = user_request.lower()

    if "fast" in request or "quick" in request:
        preference = "fastest"

    elif "pollution" in request or "clean" in request:
        preference = "lowest_pollution"

    elif "balanced" in request:
        preference = "balanced"

    else:
        print("\nYour preference is unclear.")
        preference = ask_user_preference()

    messages = [
    {
        "role": "system",
        "content": (
            "You are a route recommendation assistant for RECLAIM. "
            "Explain the tool results using only the exact information returned by the tool. "
            "Never describe the recommended route as the fastest unless it is explicitly "
            "the fastest route. "
            "Do not mention cost, safety, or health effects because these data are not provided. "
            "Explain that extra_time_minutes is the additional time compared with the fastest route. "
            "Do not make assumptions about whether PM2.5 values are safe or unsafe. "
            "If information is missing, clearly say it is not available."
        )
    },
    {
        "role": "user",
        "content": (
            f"The user wants a route for {journey_id}. "
            f"The selected preference is {preference}. "
            "Use the route recommendation tool and explain the result."
        )
    }
]

    try:
        response = ollama.chat(
        model=MODEL,
        messages=messages,
        tools=[get_route_recommendation]
    )
    except Exception as error:
        print(f"Agent stopped safely: {error}")
        return

    if not response.message.tool_calls:
        print("The model did not call a tool.")
        print(response.message.content)
        return

    messages.append(response.message)

    for tool_call in response.message.tool_calls:
        function_name = tool_call.function.name
        arguments = tool_call.function.arguments

        if function_name == "get_route_recommendation":
            arguments["journey_id"] = journey_id
            arguments["preference"] = preference
            result = get_route_recommendation(**arguments)
        else:
            result = "Unknown tool"

        print("Tool result:", result)

        messages.append({
            "role": "tool",
            "name": function_name,
            "content": result
        })

    print("\nSending tool result back to Qwen...")

    try:
        final_response = ollama.chat(
        model=MODEL,
        messages=messages
    )
    except Exception as error:
        print(f"Agent stopped safely: {error}")
        return

    print("\nFinal answer:")
    print(final_response.message.content)


if __name__ == "__main__":
    main()
