# 🚀 AI Event Finder Agent

An intelligent lead generation agent that autonomously finds, scores, and schedules high-value business events for specific target markets.

## 🌟 Features

*   **Persona-Driven Search**: Automatically generates advanced search queries based on your target industries and locations.
*   **AI-Powered Analysis**: Uses Google Gemini to analyze search results and score events based on their relevance to your business services.
*   **Smart Filtering**: Only notifies you about events that meet your quality threshold (Score 7+).
*   **Discord Integration**: Sends rich notifications to your Discord server via webhooks.
*   **Google Calendar Sync**: Automatically creates calendar events for newly discovered opportunities.
*   **Recurring Discovery**: Can be set to run at regular intervals to keep your pipeline fresh.

---

## 🛠️ Setup Instructions

### 1. Prerequisites
- Python 3.9 or higher
- A [Tavily API Key](https://tavily.com/) (for high-quality search results)
- A [Google Gemini API Key](https://aistudio.google.com/app/apikey)
- (Optional) Discord Webhook URL
- (Optional) Google Cloud Project with Calendar API enabled

### 2. Installation
1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd eventfinder
    ```

2.  **Set up a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### 3. Configuration
1.  **Environment Variables**:
    Create a `.env` file in the root directory by copying the example:
    ```bash
    cp .env.example .env
    ```
    Fill in your API keys:
    ```env
    TAVILY_API_KEY=your_tavily_key
    GEMINI_API_KEY=your_gemini_key
    DISCORD_WEBHOOK_URL=your_discord_webhook_url
    GOOGLE_CALENDAR_ENABLED=True
    ```

2.  **Target Markets & Services**:
    Modify `src/config.py` to define who you are looking for:
    - **`TARGET_MARKETS`**: Define locations and industries (e.g., "Healthcare in Dallas").
    - **`SERVICES`**: List your offerings (e.g., "Managed Security Services", "AI Development") so Gemini can score events based on how well they fit your services.

### 4. Google Calendar Integration (Optional)
To enable automatic scheduling:
1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
2.  Create a project and enable the **Google Calendar API**.
3.  Configure the **OAuth Consent Screen** (Internal or External with your email as a test user).
4.  Create **OAuth 2.0 Client ID** credentials (Application type: Desktop App).
5.  Download the JSON file, rename it to `credentials.json`, and place it in the project root.
6.  The first time you run the agent, a browser window will open for you to authorize access. This creates a `token.pickle` file for future runs.

---

## 🚀 Usage

Run the agent once or on a schedule:
```bash
python src/main.py
```

- **One-time run**: Set `RECURRING_ENABLED = False` in `src/config.py`.
- **Scheduled run**: Set `RECURRING_ENABLED = True` and adjust `RECURRING_INTERVAL_HOURS`.

---

## 📂 Project Structure

- `src/main.py`: The entry point and orchestration logic.
- `src/query_generator.py`: Generates persona-specific search strings using AI context.
- `src/searcher.py`: Connects to Tavily API to find the latest event listings.
- `src/analyzer.py`: Uses Gemini to score events (1-10) and provide rationales.
- `src/notifier.py`: Handles Discord notifications.
- `src/calendar_manager.py`: Manages Google Calendar API and event creation.
- `src/storage.py`: Local tracking of notified events in `history.json` to prevent duplicates.
- `src/config.py`: Central configuration for keys, markets, and services.

---

## 🛡️ License
[MIT](LICENSE)
