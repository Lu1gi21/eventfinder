import time
from src.config import RECURRING_INTERVAL_HOURS, RECURRING_ENABLED, TARGET_MARKETS
from src.query_generator import QueryGenerator
from src.searcher import EventSearcher
from src.analyzer import EventAnalyzer
from src.notifier import EventNotifier

def run_agent():
    print(f"🤖 Starting Event Finder AI Agent at {time.ctime()}...")
    
    query_gen = QueryGenerator()
    searcher = EventSearcher()
    analyzer = EventAnalyzer()
    notifier = EventNotifier()

    for market in TARGET_MARKETS:
        market_name = market.get('name', 'Unknown Market')
        print(f"\n--- Processing Market: {market_name} ---")
        
        # 1. Generate Advanced Queries
        queries = query_gen.generate_queries(market)
        
        # 2. Search
        results = searcher.find_events(queries)
        
        # 3. Analyze
        scored_events = analyzer.analyze_results(results, market)
        
        # 4. Notify
        notifier.notify(scored_events, market_name)

def main():
    if RECURRING_ENABLED:
        while True:
            run_agent()
            print(f"✅ Run complete. Sleeping for {RECURRING_INTERVAL_HOURS} hours...")
            time.sleep(RECURRING_INTERVAL_HOURS * 3600)
    else:
        run_agent()
        print("✅ Finished one-time run.")

if __name__ == "__main__":
    main()
