import asyncio
from dataclasses import field
from xml.parsers.expat import model

from agents.agent import Agent
from agents.run import Runner

from pydantic import BaseModel,Field

# from tools import add, web_search

class structured_output(BaseModel):
    content: str = Field(description="The content of the output.")
    keywords: list[str] = Field(description="A list of keywords extracted from the content that are relevant to the user's query.")
    real_world_examples: str = Field(description="A real-world examples that illustrate the content and keywords.")


agent = Agent(
   name="assisstant agent",
   instructions="""you are an helpful agent that answers users query""",
   model="gpt-6.3-astra",
   output_type=structured_output,
   # tools=[add, web_search],
)

async def main(query: str):
    response = await Runner.run(agent,query)
    print(response.final_output)

if __name__ == "__main__":
    asyncio.run(main("tell me about the impact of artificial intelligence on society."))
    