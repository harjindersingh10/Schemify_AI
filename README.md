# Schemify AI — Multi-Agent Government Scheme Discovery

Discover government schemes, scholarships, and subsidies you're eligible for using AI agents.

## Features

✨ **Multi-Agent AI System**
- 4 specialized AI agents working in parallel
- Searches 500+ government schemes instantly
- Eligibility verification with confidence scoring
- AI-powered application guide generation
- Built-in critic review for validation

🔐 **Secure & Privacy-First**
- No data stored on external servers
- All API integrations properly secured
- Environment-based configuration

🎨 **Modern Web Interface**
- Beautiful responsive design
- Real-time progress tracking
- Clean form-based profile collection

## Tech Stack

- **Backend**: FastAPI + LangGraph
- **AI Models**: Mistral API
- **Search**: Tavily API
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Database**: SQLite (optional)

## Quick Start

### Prerequisites
- Python 3.8+
- Git

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/multiAgentSystem.git
cd multiAgentSystem
```

2. **Create and activate virtual environment**
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Mac/Linux
python3 -m venv .venv
source .venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup environment variables**
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your API keys
# See SETUP_GUIDE.md for details on getting each API key
```

5. **Run the application**
```bash
python main.py
```

Visit `http://localhost:8000` in your browser.

## Project Structure

```
├── frontend/              # Web UI (HTML, CSS, JS)
├── agents.py             # Agent definitions
├── llm.py                # Mistral LLM configuration
├── tools.py              # Search and utility tools
├── main.py               # FastAPI server
├── memory.py             # Memory management
├── results.py            # Results formatting
├── schemas.py            # Data models
├── requirements.txt      # Python dependencies
├── .env.example          # Environment template
├── .gitignore            # Git ignore rules
└── SETUP_GUIDE.md        # Detailed setup instructions
```

## Environment Variables

Required environment variables (see `.env.example`):
- `TAVILY_API_KEY` — Web search API
- `MISTRAL_API_KEY` — LLM API
- `GOOGLE_CLIENT_ID` & `GOOGLE_CLIENT_SECRET` — OAuth (optional)
- `GITHUB_CLIENT_ID` & `GITHUB_CLIENT_SECRET` — OAuth (optional)
- `SECRET_KEY` — Session secret

## Security Notes

🔒 **Protecting API Keys:**
- `.env` file is in `.gitignore` — never committed
- Always use `.env.example` as template
- Never share or commit real credentials
- Use separate keys for development/production

## API Endpoints

- `GET /` — Frontend homepage
- `POST /api/find-schemes` — Find matching schemes
- `POST /api/auth/signup` — User signup
- `POST /api/auth/login` — User login

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
- Open an issue on GitHub
- Check SETUP_GUIDE.md for troubleshooting
- Review agent logs for debugging

---

**Made with ❤️ for accessible government benefits discovery**
