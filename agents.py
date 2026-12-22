import asyncio

from agents import Agent, Runner

agent = Agent(
   name="assisstant agent",
   instructions="you are an helpful agent that answers users query",
   model="gpt-4o-mini",
)

async def main(query:str) -> str:
   response = await Runner.run(Agent,query)
   print(response.final_output)

main("what is ai?")