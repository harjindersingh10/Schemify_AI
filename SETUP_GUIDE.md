# Setup Guide - Schemify AI

## Installation Steps

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/multiAgentSystem.git
cd multiAgentSystem
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Mac/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
Copy `.env.example` to `.env` and fill in your API keys:
```bash
cp .env.example .env
```

Then edit `.env` and add your actual API keys:
- **TAVILY_API_KEY**: Get from [Tavily](https://tavily.com/)
- **MISTRAL_API_KEY**: Get from [Mistral Console](https://console.mistral.ai/)
- **GOOGLE_CLIENT_ID & GOOGLE_CLIENT_SECRET**: Get from [Google Cloud Console](https://console.cloud.google.com/)
- **GITHUB_CLIENT_ID & GITHUB_CLIENT_SECRET**: Get from [GitHub Developer Settings](https://github.com/settings/developers)
- **SECRET_KEY**: Change to a strong random value

### 5. Run the Application
```bash
python main.py
```

The app will be available at `http://localhost:8000`

## Important Security Notes

⚠️ **Never commit `.env` file to Git!**
- The `.gitignore` file already prevents this
- Always use `.env.example` for template

✅ **Always keep API keys private:**
- Never share your `.env` file
- Never push real credentials to repositories
- Use GitHub Secrets for CI/CD pipelines

## Getting API Keys

### Tavily API
1. Visit [tavily.com](https://tavily.com/)
2. Sign up and create a project
3. Copy your API key

### Mistral API
1. Visit [console.mistral.ai](https://console.mistral.ai/)
2. Create an account
3. Generate API key from dashboard

### Google OAuth
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable Google+ API
4. Create OAuth 2.0 credentials
5. Copy Client ID and Secret

### GitHub OAuth
1. Go to [GitHub Settings > Developer Settings](https://github.com/settings/developers)
2. Create a new OAuth App
3. Copy Client ID and Secret
