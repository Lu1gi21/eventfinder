from tavily import TavilyClient
from src.config import TAVILY_API_KEY

class EventSearcher:
    def __init__(self):
        if not TAVILY_API_KEY:
            raise ValueError("TAVILY_API_KEY not found in .env")
        self.client = TavilyClient(api_key=TAVILY_API_KEY)

    def find_events(self, queries):
        all_results = []
        print(f"Searching for events using {len(queries)} LLM-generated queries...")
        
        for query in queries:
            print(f"Searching: {query}")
            try:
                # 'advanced' search provides better snippets for our LLM to analyze
                response = self.client.search(query=query, search_depth="advanced", max_results=5)
                all_results.extend(response.get('results', []))
            except Exception as e:
                print(f"Error during search for {query}: {e}")
        
        # De-duplicate results by URL
        unique_results = {res['url']: res for res in all_results}.values()
        print(f"Found {len(unique_results)} unique search results.")
        return list(unique_results)
