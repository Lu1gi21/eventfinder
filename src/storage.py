import json
import os
from src.config import HISTORY_FILE_PATH

class EventStorage:
    def __init__(self, file_path=HISTORY_FILE_PATH):
        self.file_path = file_path
        self._load_history()

    def _load_history(self):
        """Loads history from the JSON file."""
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r') as f:
                    self.history = json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading history file: {e}. Starting fresh.")
                self.history = []
        else:
            self.history = []

    def save_history(self):
        """Saves current history to the JSON file."""
        try:
            with open(self.file_path, 'w') as f:
                json.dump(self.history, f, indent=2)
        except IOError as e:
            print(f"Error saving history file: {e}")

    def is_already_notified(self, event, market_name=None):
        """Checks if an event has already been notified based on URL or name, date, and optionally market name."""
        event_url = event.get('url')
        event_name = event.get('name')
        event_date = event.get('date')

        for stored_event in self.history:
            # Check by URL first (most reliable if it exists)
            url_match = event_url and stored_event.get('url') == event_url
            name_date_match = (stored_event.get('name') == event_name and 
                              stored_event.get('date') == event_date)
            
            if url_match or name_date_match:
                # If market_name is provided, also check for market match
                if market_name:
                    if stored_event.get('target_market') == market_name:
                        return True
                    # If the stored event doesn't have a target_market (legacy), 
                    # we treat it as a general match and consider it already notified 
                    # to avoid spamming existing users after the upgrade.
                    elif 'target_market' not in stored_event:
                        return True
                else:
                    return True
        
        return False

    def add_event(self, event):
        """Adds an event to the history if it's not already there."""
        market_name = event.get('target_market')
        if not self.is_already_notified(event, market_name):
            self.history.append(event)
            return True
        return False

    def add_events(self, events):
        """Adds multiple events to the history and saves."""
        new_added = False
        for event in events:
            if self.add_event(event):
                new_added = True
        
        if new_added:
            self.save_history()
        return new_added
