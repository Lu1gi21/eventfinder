import requests
import json
from src.config import DISCORD_WEBHOOK_URL

class EventNotifier:
    def __init__(self):
        self.webhook_url = DISCORD_WEBHOOK_URL
        if not self.webhook_url:
            print("Warning: DISCORD_WEBHOOK_URL not found. Will print to console only.")

    def notify(self, events):
        if not events:
            print("No events found to notify.")
            return

        print(f"Notifying {len(events)} events...")
        
        # Prepare the Discord message payload
        embeds = []
        for event in events[:10]: # Limit to top 10 per message
            embed = {
                "title": f"{event['name']} (Score: {event['score']}/10)",
                "description": f"**Date:** {event['date']}\n**Rationale:** {event['rationale']}",
                "url": event['url'],
                "color": 3447003 # Nice blue color
            }
            embeds.append(embed)

        payload = {
            "content": "🚀 **New DFW Events Found for Your Tech Ops Business!**",
            "embeds": embeds
        }

        if self.webhook_url:
            try:
                response = requests.post(self.webhook_url, json=payload)
                if response.status_code == 204:
                    print("Successfully sent notifications to Discord.")
                else:
                    print(f"Failed to send Discord notification: {response.status_code}")
            except Exception as e:
                print(f"Error during Discord notification: {e}")
        else:
            # Fallback to console print if no webhook is set up
            print(json.dumps(events, indent=2))
