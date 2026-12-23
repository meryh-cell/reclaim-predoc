
import pandas as pd
from mcp.server.fastmcp import FastMCP
from agent import get_route_recommendation
import csv
from datetime import datetime
from pathlib import Path
mcp = FastMCP("RECLAIM Route Server")

def log_action(action: str, details: str):
    log_path = Path("src/action_log.csv")
    file_exists = log_path.exists() and log_path.stat().st_size > 0

    with open(log_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["timestamp", "action", "details"])

        writer.writerow([
            datetime.now().isoformat(timespec="seconds"),
            action,
            details
        ])
@mcp.tool()
def recommend_route(journey_id: str, preference: str) -> str:
    """Recommend a route based on the user's preference."""

    try:
        if journey_id not in ["J01", "J02"]:
            raise ValueError("Invalid journey ID.")

        if preference not in [
            "fastest",
            "lowest_pollution",
            "balanced"
        ]:
            raise ValueError("Invalid route preference.")

        result = get_route_recommendation(journey_id, preference)

        log_action(
            "recommend_route",
            f"Journey: {journey_id}, Preference: {preference}"
        )

        return result

    except Exception as error:
        log_action(
            "recommend_route_error",
            f"Journey: {journey_id}, Error: {error}"
        )
        raise RuntimeError(
            f"Route recommendation failed: {error}"
        ) from error


@mcp.tool()
def save_preference(
    journey_id: str,
    preference: str,
    max_extra_minutes: int
) -> str:
    """Save the user's route preference."""

    try:
        if journey_id not in ["J01", "J02"]:
            raise ValueError("Invalid journey ID.")

        if preference != "lowest_pm25_within_time_budget":
            raise ValueError("Invalid preference.")

        if max_extra_minutes < 0:
            raise ValueError("Extra minutes cannot be negative.")
        feedback_path = "src/feedback.csv"
        feedback = pd.read_csv(feedback_path)

        new_preference = {
            "after_journey_id": journey_id,
            "preference": preference,
            "max_extra_minutes": max_extra_minutes,
            "remember_for_next_journey": 1,
            "text_en": "",
            "text_fr": ""
        }

        feedback = pd.concat(
            [feedback, pd.DataFrame([new_preference])],
            ignore_index=True
        )

        feedback.to_csv(feedback_path, index=False)

        log_action(
            "save_preference",
            f"Journey: {journey_id}, Preference: {preference}, "
            f"Max extra minutes: {max_extra_minutes}"
        )

        return "User preference saved successfully."

    except Exception as error:
        log_action(
            "save_preference_error",
            f"Journey: {journey_id}, Error: {error}"
        )
        raise RuntimeError(
            f"Saving preference failed: {error}"
        ) from error



@mcp.tool()
def revoke_preference(journey_id: str) -> str:
    """Revoke a saved preference for a journey."""

    try:
        feedback_path = "src/feedback.csv"
        feedback = pd.read_csv(feedback_path)

        if journey_id not in feedback["after_journey_id"].values:
            return "No saved preference found for this journey."

        feedback = feedback[
            feedback["after_journey_id"] != journey_id
        ]

        feedback.to_csv(feedback_path, index=False)

        log_action(
            "revoke_preference",
            f"Journey: {journey_id}"
        )

        return "User preference revoked successfully."

    except Exception as error:
        log_action(
            "revoke_preference_error",
            f"Journey: {journey_id}, Error: {error}"
        )
        raise RuntimeError(
            f"Revoking preference failed: {error}"
        ) from error

if __name__ == "__main__":
    mcp.run()
