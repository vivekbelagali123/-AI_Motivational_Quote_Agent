import os
import sys
from pathlib import Path
from datetime import datetime

from OpenRouterClient import OpenRouterChatClient
from AI_Motivational_Agent import AIMotivationalQuoteAgent

HEADER = """\
=========================
AI Motivational Quote Agent
Timestamp: {ts}
=========================

"""

def main(argv: list[str]) -> int:
    if not os.getenv("OPENROUTER_API_KEY"):
        print("ERROR: OPENROUTER_API_KEY is not set in your environment.", file=sys.stderr)
        return 1

    student_name = argv[1] if len(argv) >= 2 else "student"
    focus_area   = argv[2] if len(argv) >= 3 else "DSA and System Design"

    try:
        # Create OpenRouter-backed client
        client = OpenRouterChatClient(model="gpt-4o-mini")

        # Create the motivational agent
        agent = AIMotivationalQuoteAgent(client)

        # Generate advice
        advice = agent.generate_advice(student_name, focus_area)

        # Write to file
        out_path = Path("openrouter_output.txt")
        out_path.write_text(HEADER.format(ts=datetime.now()) + advice + "\n", encoding="utf-8")

        print(f"SUCCESS: Wrote advice to {out_path.resolve()}")
        print("Response received is ... ")
        print(advice)
        return 0

    except Exception as ex:
        print(f"ERROR: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
