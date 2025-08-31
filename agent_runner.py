import asyncio
import os
from agents import Agent, Runner, function_tool
from tavily_tool import TavilySearchTool  # 🔧 Custom Tavily tool
from dotenv import load_dotenv

# 🔹 Load environment variables from .env
load_dotenv()

# 🔹 Check and set OpenAI API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not set in .env")
os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY

# 🔹 Initialize Tavily tool
tavily_tool = TavilySearchTool()

@function_tool
def web_search(query: str) -> str:
    """Search the web using Tavily API and return summarized results."""
    results = tavily_tool.search(query, max_results=3)
    formatted = "\n".join([f"- {r['title']}: {r['url']}" for r in results["results"]])
    return formatted

# 🤖 Define Agent (description/role removed for compatibility)
agent = Agent(
    name="SearchAgent",
    tools=[web_search]
)

# 🚀 Main async function
async def main():
    runner = Runner()  # ⚡ Runner now initialized without arguments
    response = await runner.run(agent, "Find me the top AI news today")
    print(response)

# ▶️ Entry point
if __name__ == "__main__":
    asyncio.run(main())
