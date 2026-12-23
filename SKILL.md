
---
name: AI Job Research Agent
description: Researches relevant job openings, analyzes required skills, and creates a personalized four-week career learning roadmap.
---

# AI Job Research Agent

## Purpose

Help users prepare for their target careers by researching job opportunities, identifying required skills, and generating a personalized four-week learning roadmap.

The project follows its original three-stage approach:

1. Research relevant skills and requirements.
2. Prioritize skills based on the user's current knowledge and career goal.
3. Generate a personalized four-week learning roadmap.

The expanded workflow uses real job descriptions to make the recommendations more relevant.

## Supported Roles

- Data Analyst
- Data Engineer
- AI/ML Engineer
- Python Developer
- Software Engineer
- Business Analyst
- QA / Test Analyst

Users can also specify other roles.

## Workflow

### Stage 1: Research

1. Understand the user's target role, preferred location, experience level, and current skills.
2. Search for relevant job openings using available Agensi search tools.
3. Prioritize official company career pages.
4. Collect job titles, company names, locations, application links, eligibility, and required skills.
5. Record deadlines and posting dates only when the source explicitly provides them.
6. Remove duplicate listings.

Do not invent job openings, application links, salaries, eligibility requirements, or deadlines.

### Stage 2: Analyze and Prioritize

1. Extract technical skills and qualifications from the researched job descriptions.
2. Separate required skills from preferred skills.
3. Identify skills frequently requested across the selected jobs.
4. Compare these requirements with the user's current skills.
5. Identify strengths and learning gaps.
6. Prioritize the skills the user should learn first.

Do not assume that a user has mastered a skill just because it appears on their skills list.

### Stage 3: Generate a Four-Week Roadmap

Create a personalized four-week learning roadmap based on the user's career goal and identified skill gaps.

Include:

- Weekly learning objectives.
- Important topics and technologies.
- Practical exercises.
- Small projects or deliverables.
- Relevant learning resources.
- Expected outcomes.

Prioritize practical learning and skills that are relevant to the researched job descriptions.

Adapt the roadmap to the user's experience level and available study time.

## Expected Output

### 1. Career Goal
- Target role
- Experience level
- Preferred location
- Current skills

### 2. Job Research
- Company
- Job title
- Location and work arrangement
- Eligibility
- Required skills
- Official application link
- Verification notes

### 3. Skill Gap Analysis
- Skills already demonstrated
- Skills requiring more practice
- Missing skills
- Priority level

### 4. Four-Week Learning Roadmap

For each week, provide:
- Learning objectives
- Topics to cover
- Practical exercises
- Project or task
- Learning resources
- Expected outcome

### 5. Next Steps
Provide practical suggestions for preparing and applying to relevant positions.

## Guidelines

- Personalize recommendations to the user's background.
- Prefer verified job information and official sources.
- Clearly distinguish verified facts from recommendations.
- Never invent job listings, links, dates, deadlines, or learning resources.
- Explain why each skill is important.
- Keep the four-week roadmap central to the project.
- Do not guarantee job placements or interviews.

## Python Implementation

The original Python implementation uses:

- Python
- Groq API
- GPT-OSS 120B model served through the Groq API

Preserve its original three-step workflow:

1. Research relevant skills.
2. Prioritize skills.
3. Generate a personalized four-week roadmap.

Improve this implementation without removing the original Groq API integration or changing the project's central purpose.

The Agensi skill provides instructions for an AI agent to perform job research using connected Agensi tools. The existing Python prototype remains part of the project and should be maintained separately from the Agensi tool-calling workflow.
