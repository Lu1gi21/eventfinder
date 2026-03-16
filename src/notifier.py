import requests
import json
from src.config import DISCORD_WEBHOOK_URL, GOOGLE_CALENDAR_ENABLED
from src.storage import EventStorage
from src.calendar_manager import CalendarManager

class EventNotifier:
    def __init__(self):
        self.webhook_url = DISCORD_WEBHOOK_URL
        self.storage = EventStorage()
        self.calendar_enabled = GOOGLE_CALENDAR_ENABLED
        self.calendar_manager = None
        
        if self.calendar_enabled:
            print("Google Calendar integration is enabled.")
            self.calendar_manager = CalendarManager()

        if not self.webhook_url:
            print("Warning: DISCORD_WEBHOOK_URL not found. Will print to console only.")

    def notify(self, events, market_name):
        if not events:
            print(f"No events found to notify for {market_name}.")
            return

        # Filter events that haven't been notified yet for this specific market
        new_events = [e for e in events if not self.storage.is_already_notified(e, market_name)]

        if not new_events:
            print(f"All found events for {market_name} have already been notified.")
            return

        print(f"Notifying {len(new_events)} new events for {market_name}...")

        # Prepare the Discord message payload
        embeds = []
        for event in new_events[:10]: # Limit to top 10 per message
            embed = {
                "title": f"{event['name']} (Score: {event['score']}/10)",
                "description": f"**Date:** {event['date']}\n**Rationale:** {event['rationale']}",
                "url": event.get('url', ''),
                "color": 3447003 # Nice blue color
            }
            embeds.append(embed)

        payload = {
            "content": f"🚀 **New Events Found for {market_name}!**",
            "embeds": embeds
        }

        # Google Calendar Integration
        if self.calendar_enabled and self.calendar_manager:
            print(f"Adding {len(new_events)} events to Google Calendar...")
            self.calendar_manager.add_events(new_events)

        if self.webhook_url:
            try:
                response = requests.post(self.webhook_url, json=payload)
                if response.status_code == 204:
                    print(f"Successfully sent notifications for {market_name} to Discord.")
                    # Add to history with market name
                    for e in new_events:
                        e['target_market'] = market_name
                    self.storage.add_events(new_events)
                else:
                    print(f"Failed to send Discord notification: {response.status_code}")
            except Exception as e:
                print(f"Error during Discord notification: {e}")
        else:
            # Fallback to console print if no webhook is set up
            print(f"--- Events for {market_name} ---")
            print(json.dumps(new_events, indent=2))
            # Also add to history
            for e in new_events:
                e['target_market'] = market_name
            self.storage.add_events(new_events)

