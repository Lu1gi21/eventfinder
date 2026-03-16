from google import genai
import datetime
from src.config import GEMINI_API_KEY, TARGET_MARKET, LOCATION, INDUSTRIES, SERVICES

class QueryGenerator:
    def __init__(self):
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not found in .env")
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def generate_queries(self):
        current_date = datetime.date.today().strftime("%B %Y")
        print(f"Generating advanced search queries for {current_date}...")

        prompt = f"""
        Act as a search engine optimization (SEO) and lead generation expert.
        Generate 8-10 highly targeted search queries to find business events, trade shows, and networking summits.
        
        Our Business Profile:
        - Target: Decision makers from {TARGET_MARKET}.
        - Focus Industries: {', '.join(INDUSTRIES)}.
        - Location: {LOCATION}.
        - Our Services: {', '.join(SERVICES)}.
        - Current Date: {current_date} (Search for events in 2026/2027).

        Query Requirements:
        1. Use advanced search operators where appropriate (e.g., site:eventbrite.com, site:meetup.com, intitle:).
        2. Focus on "high-intent" events where owners of {', '.join(INDUSTRIES)} businesses gather.
        3. Include queries for specific DFW venues (e.g., Kay Bailey Hutchison Convention Center, Gaylord Texan).
        4. Mix broad industry events with specific tech-buyer summits.
        5. Return ONLY a plain text list of queries, one per line. No numbering, no bullets.
        """

        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt
            )
            queries = [q.strip() for q in response.text.strip().split('\n') if q.strip()]
            return queries
        except Exception as e:
            print(f"Error generating queries: {e}")
            # Fallback to some basic queries if LLM fails
            return [f"Business events for {ind} in {LOCATION} 2026" for ind in INDUSTRIES]
