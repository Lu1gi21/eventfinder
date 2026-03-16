import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")

# Target Profile (Personas)
TARGET_MARKET = "Small and Medium Enterprises (SMEs)"
LOCATION = "Dallas Fort Worth (DFW) area, Texas"
INDUSTRIES = ["Healthcare", "Manufacturing", "Construction", "Retail"]

# Services for search context
SERVICES = [
    "Unified Tech Operations", 
    "Managed Service Provider (MSP)", 
    "Managed Security Service Provider (MSSP)", 
    "AI Development Services", 
    "Fractional CTO", 
    "Virtual CISO"
]
