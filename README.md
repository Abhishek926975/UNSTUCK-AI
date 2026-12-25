# UNSTUCK AI ⚡
### Don't just plan it. Get it done.

A personal AI execution agent for students.

## 💡 The Idea

A student's day is full of tasks.

Checking emails for updates, searching for internships, tracking assignments, preparing resumes, and keeping up with deadlines.

Everything is scattered across different platforms. We make plans, create to-do lists, but often spend more time managing work than actually doing it.

That's where **UNSTUCK AI** comes in.

The idea is simple: bring everyday student activities into one place, turn goals into structured tasks, and automate repetitive work wherever possible.

Not just another chatbot. Not just another to-do list.

Something that actually helps get things done.

## 🎯 What We're Building

UNSTUCK AI is designed to help students move from planning to execution.

- **One Workspace:** Bring everyday student tools and information together.
- **Goal-Oriented Planning:** Break bigger goals into smaller, actionable tasks.
- **Smart Scheduling:** Organize tasks based on deadlines and priorities.
- **Task Execution:** Automate repetitive digital activities.
- **Progress Tracking:** Keep track of completed and pending work.
- **Follow-ups:** Help students stay consistent and avoid procrastination.

## 👨‍🎓 Who Is It For?

Primarily engineering and university students managing multiple responsibilities:

- Assignments and academic deadlines.
- Projects and learning goals.
- Internship and job applications.
- Resume building and placement preparation.
- Everyday repetitive digital tasks.

## 🚀 Our Vision

Imagine opening one application and knowing what needs your attention.

Your important updates are organized, your goals are broken into tasks, your schedule is prepared, and repetitive work is handled automatically.

That's the experience we want to build with UNSTUCK AI.

## 🧠 How It Works

Our planned workflow:

1. **Understand** – Understand the user's goals and incoming information.
2. **Plan** – Convert them into structured, actionable tasks.
3. **Prioritize** – Identify what matters most and when it needs to be done.
4. **Execute** – Use connected tools to perform digital actions.
5. **Verify** – Check whether the actions were completed successfully.
6. **Follow Up** – Track progress and adjust unfinished tasks.

## 🔌 Planned Integrations

We aim to connect the platforms students already use:

| Platform | Planned Use |
|---|---|
| Gmail | Find important emails and updates |
| Google Drive | Access relevant documents |
| Google Docs | Create and manage documents |
| Google Sheets | Maintain trackers and records |
| Google Calendar | Schedule tasks and deadlines |
| GitHub | Support project and coding workflows |

Integrations will be developed incrementally, with user permissions and approval for important actions.

## 🛠️ Tech Stack

**Currently using**
- Python
- Sarvam AI
- Sarvam Python SDK
- python-dotenv

**Planned**
- FastAPI
- React
- SQLite
- MCP for extensible tool integration
- Google APIs and OAuth 2.0

## 📂 Project Structure

```text
UNSTUCK-AI/
│
├── backend/
│   ├── __init__.py
│   └── planner.py
│
├── outputs/
│
├── .env.example
├── .gitignore
├── README.md
└── sarvam_test.py
```

The architecture and folder structure will evolve as development progresses.

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Abhishek926975/UNSTUCK-AI.git
cd UNSTUCK-AI
```

### 2. Install dependencies

```bash
pip install sarvamai python-dotenv
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
SARVAM_API_KEY=your_sarvam_api_key_here
```

Get your API key from the Sarvam AI platform.

### 4. Run the project

Test the Sarvam AI connection:

```bash
python sarvam_test.py
```

Run the initial AI planner:

```bash
python -m backend.planner
```

## 📍 Current Status

**Early Development — Building in Public**

- [x] Repository setup
- [x] Sarvam AI API integration
- [x] Initial AI planner
- [ ] Structured task management
- [ ] Agent execution tools
- [ ] Task verification
- [ ] Database and memory
- [ ] Google integrations
- [ ] Frontend dashboard

## 🌱 Why We're Building This

This project is inspired by everyday problems I personally face.

Searching for opportunities, checking emails, following updates, preparing resumes, and repeating the same tasks every day.

I started wondering:

**What if I could spend less time managing tasks and more time actually completing them?**

That's the idea behind UNSTUCK AI.

---

**Built with ❤️ using Sarvam AI**

*Part of the Sarvam Year-End Hackathon 2026.*