from google import genai
import datetime
from src.config import GEMINI_API_KEY, SERVICES

class QueryGenerator:
    def __init__(self):
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not found in .env")
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def generate_queries(self, market):
        current_date = datetime.date.today().strftime("%B %Y")
        
        market_name = market.get('name', 'General Market')
        location = market.get('location', 'USA')
        industries = market.get('industries', [])
        
        print(f"Generating advanced search queries for {market_name} in {location} ({current_date})...")

        prompt = f"""
        Act as a search engine optimization (SEO) and lead generation expert.
        Generate 8-10 highly targeted search queries to find business events, trade shows, and networking summits.
        
        Our Business Profile:
        - Target: Decision makers from {market_name}.
        - Focus Industries: {', '.join(industries)}.
        - Location: {location}.
        - Our Services: {', '.join(SERVICES)}.
        - Current Date: {current_date} (Search for events in current month and year, and the next 2 months).

        search sites like: eventbrite, meetup, 10times, local chamber of commerce, industry association websites, and search.
        
        Query Requirements:
        1. Use advanced search operators where appropriate.
        2. Focus on "high-intent" events where owners of {', '.join(industries)} businesses gather.
        3. Include queries for specific {location} venues.
        4. Mix broad industry events with specific tech-buyer summits.
        5. Return ONLY a plain text list of queries, one per line. No numbering, no bullets.

        """

        try:
            response = self.client.models.generate_content(
                model='gemini-3.1-flash-lite-preview',
                contents=prompt
            )
            queries = [q.strip() for q in response.text.strip().split('\n') if q.strip()]
            return queries
        except Exception as e:
            print(f"Error generating queries: {e}")
            # Fallback to some basic queries if LLM fails
            return [f"Business events for {ind} in {location} 2026" for ind in industries]
