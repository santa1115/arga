# ARGA: Autonomous Revenue-Generating Agent

ARGA is a fully autonomous AI agent designed to research, write, and publish revenue-generating content for WordPress websites.

## 🚀 Features

*   **Autonomous Strategy**: "Brain" module (`niche_explorer.py`) uses Gemini 2.0 to identify Blue Ocean niches.
*   **Market Research & SEO**: Scrapes "People Also Ask" questions using Serper.dev to find low-competition topics.
*   **Production Engine**: Writes full HTML articles with `mermaid.js` diagrams.
*   **Risk Management**: Enforces daily limits and operating hours (Daytime EST) to prevent spam detection.
*   **Silo Management**: Automatically organizes content into Parent/Child topic clusters.

## 🛠️ Stack

*   **Core**: Python 3.10+
*   **AI**: Gemini 2.0 Flash
*   **Search**: Serper.dev API
*   **CMS**: WordPress (REST API)
*   **Database**: SQLite

## 📦 Installation & Setup

### 1. Clone & Install
```bash
git clone https://github.com/yourusername/arga.git
pip install -r requirements.txt
```

### 2. Configure Credentials
⚠️ **IMPORTANT**: Never commit your real keys to GitHub!

1.  **Rename the Config**:
    Rename `src/config_example.py` to `src/config.py`.

2.  **Get Your Keys**:

    *   **🔑 Gemini API (AI Brain)**
        *   Go to [Google AI Studio](https://aistudio.google.com/app/apikey).
        *   Create a free API key.
        *   Paste into `GEMINI_API_KEY`.

    *   **🔍 Serper.dev (Market Research)**
        *   Go to [Serper.dev](https://serper.dev/).
        *   Sign up (First 2,500 queries are free).
        *   Paste into `SERPER_API_KEY`.

    *   **📝 WordPress (Publishing)**
        *   **URL**: Your homepage (e.g., `https://example.com`).
        *   **User**: Your WP Admin username.
        *   **Password**: DO NOT use your login password.
        *   Go to **WP Admin > Users > Profile**.
        *   Scroll down to **Application Passwords**, name it "Agent", and copy the generated key.

3.  **Strategies**:
    (Optional) Update `NICHE_SEED_KEYWORDS` in `config.py` with your initial ideas.

## 🤖 Customizing the AI Model
By default, ARGA uses **Gemini 2.0 Flash** (Free & Fast). If you prefer **OpenAI (GPT-4)** or **Anthropic (Claude)**, you must modify the following files:

1.  **`src/content_generator.py`**:
    *   Locate: `self.url` in `__init__`.
    *   Change: Update the API endpoint and `requests.post` payload structure to match your provider (e.g., `https://api.openai.com/v1/chat/completions`).

2.  **`src/niche_explorer.py`**:
    *   Locate: `generate_profitable_seeds` method.
    *   Change: Update the API call to use your preferred model for brainstorming.

## 🏃 Usage

Run the autonomous daemon:
```bash
python main.py
```
The agent will enter an infinite loop, monitoring time and volume limits, and publishing content automatically.

## 📦 Releases (For Non-Coders)
You don't need to install Python to run ARGA.

1.  **Download**: Get the latest `ARGA.exe` from the [Releases Page](../../releases).
2.  **Setup**:
    *   Create a folder (e.g., `ARGA`).
    *   Put `ARGA.exe` inside.
    *   Create a file named `config.json` next to it.
3.  **Config**:
    Copy the content below into `config.json` and fill in your keys:
    ```json
    {
      "GEMINI_API_KEY": "YOUR_KEY",
      "SERPER_API_KEY": "YOUR_KEY",
      "WORDPRESS_URL": "https://yoursite.com",
      "WORDPRESS_USER": "your_user",
      "WORDPRESS_APP_PASSWORD": "your_password"
    }
    ```
4.  **Run**: Double-click `ARGA.exe`. It will open a black window and start working!

## ⚠️ Disclaimer
This tool is for educational purposes. Use responsibly.
