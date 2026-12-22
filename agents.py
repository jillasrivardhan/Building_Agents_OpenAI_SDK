import asyncio

from agents.agent import Agent
from agents.run import Runner

from tools import add, web_search

agent = Agent(
   name="assisstant agent",
   instructions="""you are an helpful agent that answers users query""",
   model="gpt-6.3-astra",
   tools=[add, web_search],
)

async def main(query: str):
   response = await Runner.run(agent, query)
   print(response.final_output)


if __name__ == "__main__":
   asyncio.run(main("what is ai?"))