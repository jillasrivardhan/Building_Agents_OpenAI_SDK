import asyncio

from agents import Agent, Runner
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX

history_tutor = Agent(
    name="History tutor",
    handoff_description="Specialist for history questions.",
    instructions="Answer history questions clearly and concisely.",
)

math_tutor = Agent(
    name="Math tutor",
    handoff_description="Specialist for math questions.",
    instructions="Explain math step by step and include worked examples.",
)

triage_agent = Agent(
    name="Homework triage",
    instructions=f" {RECOMMENDED_PROMPT_PREFIX}Route each homework question to the right specialist.",
    handoffs=[history_tutor, math_tutor],
)

async def main(query: str) -> None:
    result = await Runner.run(
        triage_agent,
        query,
    )
    print(result.final_output)
    print(result.last_agent.name)


if __name__ == "__main__":
    asyncio.run(main("Who was the first president of the United States?"))