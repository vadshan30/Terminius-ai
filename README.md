# 🤖 Terminus AI

> **Your Intelligent AI Productivity Assistant for Google Workspace**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()
[![OpenAI](https://img.shields.io/badge/OpenAI-Integrated-412991.svg)](https://openai.com/)
[![Google Workspace](https://img.shields.io/badge/Google-Workspace-4285F4.svg)](https://workspace.google.com/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)
[![Made with Love](https://img.shields.io/badge/Made%20with-❤️-red.svg)]()

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-project-architecture)
- [Tech Stack](#-tech-stack)
- [Installation](#-installation)
- [Environment Variables](#-environment-variables)
- [Google Authentication](#-google-authentication)
- [Running the Application](#-running-the-application)
- [Example Commands](#-example-commands)
- [Project Modules](#-project-modules)
- [Testing](#-testing)
- [Future Improvements](#-future-improvements)
- [Security](#-security)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)
- [Support](#-support)

---

## 📌 Overview

**Terminus AI** is an AI-powered command-line productivity assistant that enables users to interact with Google Workspace services using natural language.

Instead of navigating through multiple applications manually, users can simply type commands such as:

- ✨ "Create a meeting tomorrow at 3 PM."
- 📧 "Send an email to John."
- 📄 "Create a Google Doc about AI."
- 📊 "Add a row to my spreadsheet."
- 🤖 "Generate professional content."
- 📝 "Summarize this document."

Terminus AI understands user intent using AI-powered language processing while also supporting rule-based parsing for reliable offline execution.

The project combines AI capabilities with Google APIs to provide an intelligent personal productivity assistant.

---

## ✨ Features

### 🤖 AI Features
- Natural Language Command Parsing
- OpenAI Integration
- Intelligent Prompt Understanding
- AI Content Generation
- Smart Intent Detection
- Context-Based Responses
- Fallback Rule-Based Parser
- Future Ready Architecture

### 📅 Google Calendar
- Create Events
- Update Events
- Delete Events
- List Upcoming Events
- Check Schedule
- Search Events

### 📧 Gmail
- Send Emails
- Read Emails
- Search Inbox
- List Recent Emails
- Email Automation

### 📄 Google Docs
- Create Documents
- Edit Documents
- Read Documents
- Search Documents

### 📊 Google Sheets
- Create Spreadsheet
- Append Rows
- Read Data
- Update Spreadsheet

### 📋 Google Forms
- Create Forms
- Manage Forms
- AI Assisted Form Generation

### ☁️ Google Drive
- Search Files
- List Files
- Manage Documents

### 🧠 Productivity
- Workflow Automation
- Command History
- AI Assisted Responses
- Rich Terminal UI
- Error Handling
- Intelligent Parsing
- Performance Profiling

---

## 🏗️ Project Architecture
terminus-ai/
│
├── ai/
│   ├── chatbot.py          # Conversational AI handler
│   ├── generator.py        # Content generation
│   ├── openai_parser.py    # OpenAI integration
│   └── parser.py           # Rule-based parser
│
├── auth/
│   └── auth.py             # Google OAuth authentication
│
├── core/
│   ├── config.py           # Configuration management
│   └── state.py            # Application state
│
├── services/
│   ├── calendar.py         # Google Calendar operations
│   ├── docs.py             # Google Docs operations
│   ├── drive.py            # Google Drive operations
│   ├── forms.py            # Google Forms operations
│   ├── gmail.py            # Gmail operations
│   ├── sheets.py           # Google Sheets operations
│   └── workflow.py         # Workflow automation
│
├── ui/
│   └── theme.py            # Terminal UI theme
│
├── utils/
│   └── profiler.py         # Performance monitoring
│
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
└── README.md              # Project documentation

---

## ⚙️ Tech Stack

### Programming Language
- Python 3.10+

### AI & Machine Learning
- OpenAI API
- Prompt Engineering
- Natural Language Processing

### Google APIs
- Google Calendar API
- Gmail API
- Google Docs API
- Google Sheets API
- Google Drive API
- Google Forms API

### Libraries & Tools
- Rich - Terminal UI enhancement
- Google API Python Client
- Google Auth OAuth
- Requests
- Python Dotenv

---

## 🚀 Installation

### Step 1: Clone Repository

```bash
git clone https://github.com/vadshan30/Terminius-ai.git
cd Terminius-ai

Step 2: Create Virtual Environment
Windows

python -m venv venv
venv\Scripts\activate

Linux/macOS

python3 -m venv venv
source venv/bin/activate

Step 3: Install Requirements

pip install -r requirements.txt

🔑 Environment Variables
Create a .env file in the project root:
OPENAI_API_KEY=your_openai_api_key_here

🔐 Google Authentication
Go to Google Cloud Console

Create a new project or select existing

Enable required Google APIs:

Google Calendar API

Gmail API

Google Docs API

Google Sheets API

Google Drive API

Google Forms API

Create OAuth 2.0 credentials

Download credentials.json

Place it in the project root

Run the application

Complete OAuth authentication

A token.json file will be generated automatically after successful login.

🔒 Note: credentials.json, token.json, and config.json are excluded from Git for security.

▶️ Running the Application
python main.py

💬 Example Commands
📅 Calendar Commands
Create a meeting tomorrow at 4 PM
Show today's schedule
Delete tomorrow's meeting
List upcoming events
Schedule a team meeting on Friday at 2 PM

📧 Gmail Commands
Send an email to Alice
Check my inbox
List unread emails
Search for emails from John
Read latest email

📄 Google Docs Commands
Create a document about Artificial Intelligence
Open project report
Edit my document
Search for documents about AI

📊 Google Sheets Commands
Create a spreadsheet named Budget
Append sales data
Read spreadsheet data
Update inventory sheet

🤖 AI Commands
Generate a professional email
Summarize this text
Explain Machine Learning
Write a blog post about AI
Brainstorm project ideas

🧪 Testing
Run individual test files:
python test_chatbot.py
python test_parser.py
python test_patterns.py

🤝 Contributing
Contributions are welcome! Here's how you can help:

Fork the repository
Create a new branch (git checkout -b feature/amazing-feature)
Commit your changes (git commit -m 'Add amazing feature')
Push to the branch (git push origin feature/amazing-feature)
Open a Pull Request
Contribution Guidelines
Follow PEP 8 style guide
Write descriptive commit messages
Add tests for new features
Update documentation
Ensure all tests pass
📄 License
This project is licensed under the MIT License - see the LICENSE file for details.
👨‍💻 Author
SRI VADSHAN J
B.Tech – Artificial Intelligence & Data Science

GitHub:[ @vadshan30](https://github.com/vadshan30)
LinkedIn:https://www.linkedin.com/in/sri-vadshan-47a84a327

⭐ Support
If you found this project useful, please consider:

⭐ Star the repository
🍴 Fork the repository
🛠️ Contribute new features
🐞 Report issues
📝 Share your feedback
