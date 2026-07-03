# 🌌 Gemini Chatbot Workspace

A premium, state-of-the-art web application workspace that interfaces with the **Google Gemini API**. Built using **Flask** for a lightweight backend proxy and styled with a custom, high-fidelity **glassmorphism** frontend design.

---

## ✨ Features

* **🎨 Sleek Glassmorphism UI:** Responsive layout with custom deep-space dark theme and polished ceramic light theme toggle.
* **📝 Markdown & Syntax Highlighting:** Responses render rich text markdown with beautifully styled code blocks (Tokyo Night theme) and individual **Copy Code** buttons.
* **💬 Persistent Chat Sessions:** Local storage integration saves your conversations and parameters so they persist across page refreshes.
* **📷 Multimodal Capabilities:** Attach images directly inside the chat interface to analyze diagrams, layouts, or designs with Gemini's vision capability.
* **⚙️ Advanced Configuration:** Set system prompts (custom instructions), temperature, and select from multiple models (`gemini-2.5-flash`, `gemini-2.5-pro`, `gemini-1.5-flash`, etc.) on the fly.
* **🔑 Flexible API Configuration:** Run the server with a system-wide environment key or inject your custom API key directly from the browser's settings panel.
* **🎙️ Voice Dictation & Text-to-Speech:** Speak your prompts via Speech-to-Text and listen to Gemini's responses spoken back to you.

---

## 🚀 Setup & Execution

### 1. Prerequisites
Ensure you have **Python 3.10+** installed on your system.

### 2. Environment Setup & Installation
Initialize a virtual environment to keep dependencies isolated, activate it, and install required libraries:

**Windows (PowerShell):**
```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

**macOS / Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Set your Gemini API Key
Obtain an API key from the [Google AI Studio](https://aistudio.google.com/).

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

**Windows (CMD):**
```cmd
set GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

**macOS / Linux:**
```bash
export GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

*Note: You can also leave this environment variable unset and enter your key directly inside the chatbot's Settings panel.*

### 4. Run the Application
Launch the Flask development server:
```bash
python app.py
```
Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your web browser to explore the workspace!

---

## 📦 Version Control (Git)

To initialize, commit, and push this project to your GitHub repository:

```bash
# Initialize local repository
git init

# Add all project files
git add .

# Create initial commit
git commit -m "Initial commit - Upgraded Premium Workspace"

# Set branch name to main
git branch -M main

# Link remote origin
git remote add origin https://github.com/DiwaS23/Gemini-API_Chatbot.git

# Push changes to remote origin
git push -u origin main
```
