from pydantic_ai import Agent, RunContext
from dotenv import load_dotenv

load_dotenv()

agent = Agent("google:gemini-2.5-flash",deps_type=str,)
              
@agent.tool
def get_user_name(ctx: RunContext[str]) -> str:
    return ctx.deps

result = agent.run_sync("What is my name? Use the get_user_name tool.",deps="David",)

print(result.output)

