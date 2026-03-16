from google import genai
import json
from src.config import GEMINI_API_KEY, TARGET_MARKET, LOCATION, INDUSTRIES, SERVICES

class EventAnalyzer:
    def __init__(self):
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not found in .env")
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def analyze_results(self, search_results):
        scored_events = []
        print(f"Analyzing {len(search_results)} search results with Gemini...")
        
        # Batch analysis is more efficient
        results_str = json.dumps(search_results, indent=2)
        
        prompt = f"""
        Act as a professional lead generation strategist.
        Analyze these search results for business events.
        
        Our goal is to find events for:
        - Target: Decision makers from {TARGET_MARKET}.
        - Focus Industries: {', '.join(INDUSTRIES)}.
        - Location: {LOCATION}.
        - Our Services: {', '.join(SERVICES)}.
        
        For each event found in the data, provide a JSON list where each object has:
        - name: The name of the event.
        - date: When it occurs (if mentioned).
        - score: 1-10 (How good is this for selling MSP/AI/Fractional CTO services?).
        - rationale: 1-sentence why it scored that way.
        - url: The event link.
        
        Only include events with a score >= 7.
        Return ONLY valid JSON. No other text.
        
        Search Results:
        {results_str}
        """

        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt
            )
            # Remove markdown code blocks if Gemini includes them
            clean_response = response.text.strip().replace('```json', '').replace('```', '')
            scored_events = json.loads(clean_response)
        except Exception as e:
            print(f"Error during Gemini analysis: {e}")
            
        return sorted(scored_events, key=lambda x: x['score'], reverse=True)
