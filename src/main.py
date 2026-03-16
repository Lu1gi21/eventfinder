from src.query_generator import QueryGenerator
from src.searcher import EventSearcher
from src.analyzer import EventAnalyzer
from src.notifier import EventNotifier

def main():
    print("🤖 Starting Event Finder AI Agent for DFW Tech Ops...")
    
    # 1. Generate Advanced Queries
    query_gen = QueryGenerator()
    queries = query_gen.generate_queries()
    
    # 2. Search
    searcher = EventSearcher()
    results = searcher.find_events(queries)
    
    # 3. Analyze
    analyzer = EventAnalyzer()
    scored_events = analyzer.analyze_results(results)
    
    # 4. Notify
    notifier = EventNotifier()
    notifier.notify(scored_events)
    
    print("✅ All done!")

if __name__ == "__main__":
    main()
