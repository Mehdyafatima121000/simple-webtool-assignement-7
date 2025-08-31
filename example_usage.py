from tavily_tool import TavilySearchTool

if __name__ == "__main__":
    tool = TavilySearchTool()
    results = tool.search("latest AI agent frameworks 2025", max_results=3)

    for i, res in enumerate(results.get("results", []), start=1):
        print(f"{i}. {res['title']} - {res['url']}")
        print(res["content"][:200], "...\n")
