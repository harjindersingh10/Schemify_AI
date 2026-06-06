# How to Push to GitHub Safely

## Step-by-Step Guide

### 1. Initialize Git (if not already done)
```bash
cd c:\Users\Mypc\OneDrive\Desktop\mulitAgentSytem
git init
```

### 2. Verify `.gitignore` is in place
✅ The `.gitignore` file has been created and includes:
- `.env` (your actual API keys)
- `.venv/` (virtual environment)
- `__pycache__/` (Python cache)
- `.vscode/` (VS Code settings)
- Other sensitive/unnecessary files

**Your API keys in `.env` WILL NOT be committed.**

### 3. Add files to staging
```bash
git add .
```

**Double-check before committing:**
```bash
git status
```

❌ You should NOT see `.env` in the list
✅ You SHOULD see `.env.example`

### 4. Create initial commit
```bash
git commit -m "Initial commit: Schemify AI multi-agent system"
```

### 5. Create GitHub repository
1. Go to [github.com/new](https://github.com/new)
2. Repository name: `multiAgentSystem` (or your preferred name)
3. Description: "AI-powered government scheme discovery platform"
4. Choose: **Public** (for sharing) or **Private** (for personal/team)
5. Do NOT initialize with README/LICENSE (we already have them)
6. Click **Create repository**

### 6. Connect local repo to GitHub
After creating the repo on GitHub, you'll see commands. Run them:

```bash
git branch -M main
git remote add origin https://github.com/yourusername/multiAgentSystem.git
git push -u origin main
```

Replace `yourusername` with your actual GitHub username.

### 7. Verify on GitHub
1. Visit your repository: `https://github.com/yourusername/multiAgentSystem`
2. Check that `.env` is NOT present (only `.env.example`)
3. Check that all other files are there
4. Check that `.gitignore` is present

## After Push: Local Development Setup

When you clone the repo later (or on another machine):

```bash
git clone https://github.com/yourusername/multiAgentSystem.git
cd multiAgentSystem

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create your own .env file
cp .env.example .env

# Edit .env with YOUR API keys
# (Use Notepad or your editor)
```

## Updating Your Repository

To update your code on GitHub:

```bash
git add .
git commit -m "Your commit message"
git push
```

## Important Security Checklist

✅ Before pushing to GitHub:
- [ ] `.env` file exists locally but `.gitignore` prevents it from being pushed
- [ ] `.env.example` shows the template without real keys
- [ ] `.gitignore` file is present and includes `.env`
- [ ] Run `git status` — `.env` should NOT appear in the list
- [ ] No API keys, passwords, or secrets in any committed code

✅ Files that SHOULD be in GitHub:
- [ ] All Python files (`*.py`)
- [ ] Frontend files (`index.html`, `style.css`, `script.js`)
- [ ] `requirements.txt` (dependencies list)
- [ ] `.env.example` (template)
- [ ] `.gitignore` (ignore rules)
- [ ] `README.md` (documentation)
- [ ] `SETUP_GUIDE.md` (setup instructions)

❌ Files that should NOT be in GitHub:
- [ ] `.env` (your real API keys)
- [ ] `.venv/` (virtual environment)
- [ ] `__pycache__/` (Python cache)
- [ ] `.vscode/` (IDE settings)
- [ ] `*.log` (log files)

## Troubleshooting

### If you accidentally committed `.env`:

1. Remove it from history:
```bash
git rm --cached .env
git commit -m "Remove .env from tracking"
git push
```

2. Change all your API keys immediately (they may be exposed!)

### If you see `.env` in git status after removing it:

```bash
git rm --cached .env
git status
```

### To remove already pushed sensitive data:

See GitHub docs: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

## Need Help?

- Check `.gitignore` is in the project root
- Verify `.env` is NOT in git: `git ls-files | grep .env`
- Check GitHub repo to confirm `.env` wasn't pushed
- Review `.gitignore` syntax at https://gitignore.io/
