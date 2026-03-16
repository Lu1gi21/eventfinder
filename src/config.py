import os
from dotenv import load_dotenv

load_dotenv()

# File paths
HISTORY_FILE_PATH = "history.json"

# Frequency settings
RECURRING_ENABLED = False # Set to False for a one-time run
RECURRING_INTERVAL_HOURS = 24

# API Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
GOOGLE_CALENDAR_ENABLED = os.getenv("GOOGLE_CALENDAR_ENABLED", "False").lower() == "true"

# Target Markets (Personas)
TARGET_MARKETS = [
    {
        "name": "Small and Medium Businesses (SMBs)",
        "location": "Dallas Fort Worth (DFW) area, Texas",
        "industries": ["Healthcare", "Manufacturing", "Construction", "Retail","Legal", "Financial Services", "Education","logistics"]
    },
    {
        "name": "Small and Medium Enterprises (SMEs)",
        "location": "Dallas Fort Worth (DFW) area, Texas",
        "industries": ["Healthcare", "Manufacturing", "Construction", "Retail","Legal", "Financial Services", "Education","logistics"]
    }
]

# Default values for backward compatibility or as defaults
DEFAULT_LOCATION = "Dallas Fort Worth (DFW) area, Texas"

# Services for search context
SERVICES = [
    "Unified Tech Operations", 
    "Managed Service Provider (MSP)", 
    "Managed Security Service Provider (MSSP)", 
    "AI Development Services", 
    "Fractional CTO", 
    "Virtual CISO",
    "compliance consulting",
    "data backup and disaster recovery",
]
