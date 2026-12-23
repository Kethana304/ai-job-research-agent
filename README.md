# 🤖 AI Job Research Agent

An AI-powered, multi-step career research agent that helps users turn their career goals into a personalized four-week learning roadmap.

The project uses Python and the Groq API to research role-related skills, prioritize learning areas based on the user's current knowledge, and generate a structured learning plan.

## How It Works

Instead of asking an LLM to generate an entire roadmap in one prompt, the agent divides the task into three stages:

1. **Research:** Identify relevant skills and technologies for the user's target career role.
2. **Prioritize:** Analyze the user's existing skills, identify learning gaps, and select the most relevant focus areas.
3. **Generate:** Create a personalized four-week learning roadmap with weekly goals, practical exercises, project work, and learning resources.

Each stage has a separate prompt and builds on the previous stage's output.

## Features

- Collects the user's target role, experience level, current skills, career goal, and available study hours.
- Uses a structured three-stage workflow.
- Separates stated skills from skills that have not yet been confirmed.
- Prioritizes learning areas based on the user's profile.
- Generates a four-week learning roadmap.
- Saves the generated results to `roadmap_output.txt`.

## Tech Stack

- **Python** – Workflow orchestration
- **Groq API** – LLM inference
- **GPT-OSS 120B** – Model accessed through the Groq API
- **python-dotenv** – Environment variable management

## Project Structure

```text
ai-job-research-agent/
├── SKILL.md
├── README.md
├── job_agent.py
├── .gitignore
└── output.txt
```

`roadmap_output.txt` is generated when the Python agent runs.

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Kethana304/ai-job-research-agent.git
cd ai-job-research-agent
```

### 2. Install dependencies

```bash
pip install groq python-dotenv
```

### 3. Configure the Groq API key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. Do not commit your `.env` file to GitHub.

### 4. Run the agent

```bash
python job_agent.py
```

Follow the prompts to enter your career goal and learning preferences.

## Output

The agent generates:

- Role-specific skill research
- Prioritized learning areas
- A personalized four-week learning roadmap
- Practical exercises and project suggestions
- Recommended learning resources

The generated output is saved in `roadmap_output.txt`.

## Current Scope

The current Python implementation generates career guidance using the Groq API and a structured three-stage workflow.

It does not yet verify live job openings or employer requirements through live job-market searches.

Agensi marketplace integration and live job research are planned extensions.

## Author

**Kethana Harshitha**

GitHub: [Kethana304](https://github.com/Kethana304)