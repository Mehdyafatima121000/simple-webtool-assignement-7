import os
import requests
from dotenv import load_dotenv

load_dotenv()

class TavilySearchTool:
    def __init__(self):
        self.api_key = os.getenv("TAVILY_API_KEY")
        self.base_url = "https://api.tavily.com/search"

    def search(self, query: str, max_results: int = 3):
        headers = {"Authorization": f"Bearer {self.api_key}"}
        payload = {"query": query, "max_results": max_results}
        response = requests.post(self.base_url, headers=headers, json=payload)
        return response.json()
