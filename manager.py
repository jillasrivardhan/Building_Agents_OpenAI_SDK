
# Giving other agents to a central agent as tools is the Manager Pattern (also called Agents-as-Tools).

import asyncio

from agents import Agent, Runner
from agents.tool import function_tool

history_agent = Agent(
    name="History Specialist",
    instructions="Answer history questions accurately."
)

math_agent = Agent(
    name="Math Specialist",
    instructions="Solve math problems step by step."
)

@function_tool
async def ask_history_expert(question: str) -> str:
    """Ask the history specialist a question."""

    result = await Runner.run(
        history_agent,
        question
    )

    return result.final_output


@function_tool
async def ask_math_expert(question: str) -> str:
    """Ask the math specialist a question."""

    result = await Runner.run(
        math_agent,
        question
    )

    return result.final_output


# Manager agent
manager_agent = Agent(
    name="Homework Manager",
    instructions="""
    You are a homework manager.

    - For history questions, use ask_history_expert.
    - For math questions, use ask_math_expert.
    - You are responsible for the final response.
    - You can combine specialist outputs when necessary.
    """,
    tools=[ask_history_expert, ask_math_expert],
)


# Run manager
async def main(query: str) -> None:
    result = await Runner.run(
        manager_agent,
        query
    )

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main("Who was the first president of the United States?"))
