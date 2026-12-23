# Claude Certified Architect Foundations (CCAR-F) - Learning & Exam Prep App

An interactive slide-based learning application and **CCAR-F Certification Exam Simulator** built with zero external dependencies, covering all course materials in `Claude_learning/` plus official CCAR-F production scenario prep.

---

## 🌟 Key Features

1. **3-Module Verified Question Bank (144 Questions)**:
   - **Module 1: AI Fluency Framework & Foundations (60 Qs — Revalidated)**
     * Cross-checked against all 15 `.txt` and `.docx` files including `AI Fluency questions and answers.docx`.
     * Accurate 4D taxonomy: Delegation (*Problem, Platform, Task*), Description (*Product, Process, Performance*), Discernment (*Product, Process, Performance*), Diligence (*Creation, Transparency, Deployment*), GenAI mechanics, Capabilities/Limits, and Lesson 7 prompting techniques.
     * 100% verbatim course excerpt citations verified against source files.
   - **Module 2: Building with the Claude API (24 Qs — New)**
     * Extracted from `Accessing the API.docx`, `Getting an API key.docx`, `Making a request.docx`, and `Multi-Turn conversations.docx`.
     * Covers the 5-step proxy lifecycle, secret API key handling (`.env` + `.gitignore`), `client.messages.create()`, `max_tokens` safety cap, `stop_reason` & `usage`, and stateless multi-turn state helpers (`add_user_message`, `add_assistant_message`, `chat`).
   - **Module 3: CCAR-F Exam Scenarios (60 Qs — Exam Format)**
     * Production scenario-based questions weighted to the official CCAR-F blueprint:
       - *Agentic Architecture & Orchestration* (27% · 16 Qs)
       - *Claude Code Configuration & Workflows* (20% · 12 Qs)
       - *Prompt Engineering & Structured Output* (20% · 12 Qs)
       - *Tool Design & MCP Integration* (18% · 11 Qs)
       - *Context Management & Reliability* (15% · 9 Qs)

2. **Exam Simulation & Dual Study Modes**:
   - 🎯 **1-Click CCAR-F Mock Exam Preset**: 60 scenario questions, 120-minute countdown timer, 720/1000 scaled passing threshold.
   - 💡 **LEARN Mode**: Instant green/red feedback, explanation, and verbatim source citation on every question.
   - ⏱️ **TEST Mode**: Timed exam simulation with Jump Navigator, Flag/Bookmark support, domain breakdown bars, scaled score (`0–1000`), **Retry Missed Questions** drill, and printable **Certificate of Completion**.
   - 📘 **Built-in Exam Guide Modal**: Quick-reference blueprint for CCAR-F domain weights, Claude API lifecycle, and the 4D Framework.

3. **Slide Navigation & Keyboard Shortcuts**:
   - `←` / `→` : Previous / Next Question
   - `1` - `4` or `A` - `D` : Select Option
   - `B` : Flag / Bookmark Question
   - `Enter` : Advance Slide

---

## 🚀 1-Click Launch Instructions

### Option A: Windows Batch Launcher
Double-click `start_app.bat` in `Claude_learning\learning_app`.

### Option B: Command Line
```powershell
cd C:\Users\maniv\all_ide_code_ws\Claude_learning\learning_app
python server.py 8000
```
Open **`http://localhost:8000`** in your browser.

---

## 📁 Directory Structure
```
Claude_learning/
├── AI Fluency Framework & Foundations/     # Module 1 notes (.txt and .docx)
├── Building with the Claude API/           # Module 2 notes (.docx)
└── learning_app/                           # Exam Prep & Simulator App
    ├── start_app.bat                       # 1-Click Windows Launcher
    ├── server.py                           # Zero-dependency HTTP & REST API server
    ├── analyzer.py                         # Course scanner, validator & bank builder
    ├── bank_ai_fluency.py                  # Module 1 (60 revalidated questions)
    ├── bank_claude_api.py                  # Module 2 (24 Claude API questions)
    ├── bank_ccar_exam.py                   # Module 3 (60 CCAR-F scenario questions)
    ├── questions_data.json                 # Validated 144-question dataset
    ├── modules_metadata.json               # Parsed course files & word count stats
    ├── index.html                          # Single-page exam prep UI
    ├── styles.css                          # Glassmorphism & responsive themes
    ├── app.js                              # Client-side study & exam engine
    └── README.md
```

---

## 🔌 API Specification

- `GET /api/health` — Server health check
- `GET /api/modules` — Scanned course folders, module counts, topics, and CCAR-F exam blueprint
- `GET /api/questions?module=&topic=&difficulty=&exam_only=&count=&shuffle=` — Filtered question queries
- `POST /api/rescan` — Re-scans `Claude_learning/` folders and validates all citations
- `POST /api/submit_test` — Evaluates submitted answers + unanswered IDs, returning percentage, `0–1000` scaled score, domain breakdown, and citations
