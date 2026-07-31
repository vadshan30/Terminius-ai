# 🤖 Terminus AI

> **Your Intelligent AI Productivity Assistant for Google Workspace**

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge\&logo=python\&logoColor=white)](https://www.python.org/)
[![OpenAI](https://img.shields.io/badge/OpenAI-Integrated-412991?style=for-the-badge\&logo=openai\&logoColor=white)](https://openai.com/)
[![Google Workspace](https://img.shields.io/badge/Google-Workspace-4285F4?style=for-the-badge\&logo=google\&logoColor=white)](https://workspace.google.com/)
[![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20|%20Linux%20|%20macOS-lightgrey?style=for-the-badge)]()
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen?style=for-the-badge)](http://makeapullrequest.com)
[![Made with Love](https://img.shields.io/badge/Made%20with-❤️-red?style=for-the-badge)]()

</div>

---

## 📌 Overview

**Terminus AI** is an AI-powered command-line productivity assistant that helps users manage **Google Workspace** using natural language commands.

Instead of manually opening multiple Google applications, simply type commands like:

* 📅 Create a meeting tomorrow at 3 PM
* 📧 Send an email to John
* 📄 Create a Google Doc about AI
* 📊 Add a row to my spreadsheet
* 🤖 Generate professional content
* 📝 Summarize this document

Terminus AI combines **OpenAI** with **Google Workspace APIs** to automate everyday productivity tasks through an intuitive command-line interface.

---

## ✨ Features

### 🤖 AI Features

* Natural Language Command Parsing
* OpenAI Integration
* AI Content Generation
* Smart Intent Detection
* Intelligent Prompt Understanding
* Rule-Based Fallback Parser

### 📅 Google Workspace

* Google Calendar Automation
* Gmail Management
* Google Docs Operations
* Google Sheets Automation
* Google Forms Support
* Google Drive Integration

### ⚡ Productivity

* Workflow Automation
* Rich Terminal Interface
* Performance Profiling
* Error Handling
* Modular Architecture

---

## 🏗️ Project Structure

```text
terminus-ai/
│
├── ai/
├── auth/
├── core/
├── services/
├── ui/
├── utils/
│
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Tech Stack

| Category    | Technologies                                             |
| ----------- | -------------------------------------------------------- |
| Language    | Python 3.10+                                             |
| AI          | OpenAI API, Prompt Engineering                           |
| Google APIs | Calendar, Gmail, Docs, Sheets, Drive, Forms              |
| Libraries   | Rich, Google API Client, OAuth2, Requests, python-dotenv |

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/vadshan30/Terminius-ai.git
cd Terminius-ai
```

### Create Virtual Environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

> **Never commit your `.env` file to GitHub.**

---

## 🔐 Google Authentication

1. Create a Google Cloud Project.
2. Enable the required Google APIs.
3. Create OAuth 2.0 credentials.
4. Download `credentials.json`.
5. Place it in the project root.
6. Run the application.
7. Complete the OAuth login.

`token.json` will be generated automatically after successful authentication.

---

## ▶️ Run the Application

```bash
python main.py
```

---

## 💬 Example Commands

### 📅 Calendar

```text
Create a meeting tomorrow at 4 PM
Show today's schedule
Delete tomorrow's meeting
```

### 📧 Gmail

```text
Send an email to Alice
Check my inbox
List unread emails
```

### 📄 Google Docs

```text
Create a document about Artificial Intelligence
Open project report
```

### 📊 Google Sheets

```text
Create a spreadsheet named Budget
Append sales data
```

### 🤖 AI

```text
Generate a professional email
Summarize this text
Explain Machine Learning
```

---

## 🧪 Testing

```bash
python test_chatbot.py
python test_parser.py
python test_patterns.py
```

---

## 🔒 Security

* Environment variables stored in `.env`
* OAuth Authentication
* Secure Token Storage
* `.env` excluded from Git
* `credentials.json` excluded from Git
* `token.json` excluded from Git
* `config.json` excluded from Git

---

## 🤝 Contributing

Contributions are welcome!

```bash
git checkout -b feature/amazing-feature
git commit -m "Add amazing feature"
git push origin feature/amazing-feature
```

Then open a Pull Request.

---

## 📄 License

This project is licensed under the **MIT License**.

---

## 👨‍💻 Author

**SRI VADSHAN J**

**B.Tech – Artificial Intelligence & Data Science**

* 🐙 GitHub: https://github.com/vadshan30
* 💼 LinkedIn: https://www.linkedin.com/in/sri-vadshan-47a84a327

---

## ⭐ Support

If you found this project useful:

* ⭐ Star this repository
* 🍴 Fork the repository
* 🛠️ Contribute new features
* 🐞 Report issues
* 💡 Share your feedback

---

<div align="center">

### ⭐ If you like this project, don't forget to Star the repository!

**Made with ❤️ by Sri Vadshan**

</div>
