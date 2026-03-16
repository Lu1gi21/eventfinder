import os.path
import datetime
import pickle

from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.pickle.
SCOPES = ['https://www.googleapis.com/auth/calendar.events']

class CalendarManager:
    def __init__(self):
        self.creds = None
        # The file token.pickle stores the user's access and refresh tokens, and is
        # created automatically when the authorization flow completes for the first
        # time.
        if os.path.exists('token.pickle'):
            with open('token.pickle', 'rb') as token:
                self.creds = pickle.load(token)
        
        # If there are no (valid) credentials available, let the user log in.
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
            else:
                if not os.path.exists('credentials.json'):
                    print("Error: 'credentials.json' not found. Please download it from Google Cloud Console.")
                    return

                flow = InstalledAppFlow.from_client_secrets_file(
                    'credentials.json', SCOPES)
                self.creds = flow.run_local_server(port=0)
            
            # Save the credentials for the next run
            with open('token.pickle', 'wb') as token:
                pickle.dump(self.creds, token)

    def create_event(self, event_data):
        if not self.creds:
            print("Skipping Google Calendar event creation: No valid credentials.")
            return

        try:
            service = build('calendar', 'v3', credentials=self.creds)

            # Attempt to parse date. Gemini might return varied formats.
            # This is a basic attempt; in a real app, we'd want more robust parsing.
            event_name = event_data.get('name', 'New Event')
            description = f"{event_data.get('rationale', '')}\n\nURL: {event_data.get('url', '')}"
            location = event_data.get('location', '')
            
            # We'll default to today if date is missing or unparseable for now, 
            # but ideally Gemini provides a good string.
            date_str = event_data.get('date', '')
            
            # Simple heuristic for "Next 3 months" - if we can't parse it, we'll just note it in description
            # and maybe set it for a default time if we must.
            # For now, let's just create it as an "all-day" event if possible.
            
            # Note: Google Calendar API requires ISO format. 
            # Since Gemini returns natural language dates, we might need to parse them.
            # For this MVP, I'll use a placeholder or try a simple parse.
            
            event = {
              'summary': event_name,
              'location': location,
              'description': description,
              'start': {
                'date': '2026-03-20', # Default placeholder for now
                'timeZone': 'America/Chicago',
              },
              'end': {
                'date': '2026-03-20',
                'timeZone': 'America/Chicago',
              },
            }

            # If Gemini gives something like "YYYY-MM-DD", we use it.
            # Let's update the prompt in analyzer.py later to ensure this.
            if len(date_str) == 10 and date_str.count('-') == 2:
                event['start']['date'] = date_str
                event['end']['date'] = date_str

            event = service.events().insert(calendarId='primary', body=event).execute()
            print(f"Event created: {event.get('htmlLink')}")

        except HttpError as error:
            print(f"An error occurred: {error}")

    def add_events(self, events):
        for event in events:
            self.create_event(event)
