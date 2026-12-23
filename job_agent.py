import os
from dotenv import load_dotenv
from groq import Groq

# Load the API key from the .env file
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Please add it to your .env file."
    )

client = Groq(api_key=api_key)

# Model served through the Groq API
MODEL = "openai/gpt-oss-120b"


def agent_step(step_name, prompt):
    """Send a task to the Groq model and return its response."""

    print(f"\n{'=' * 60}")
    print(f"AGENT STEP: {step_name}")
    print("=" * 60)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a practical career research and learning "
                    "roadmap assistant. Give realistic, structured and "
                    "actionable recommendations. Do not invent facts."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.4
    )

    result = response.choices[0].message.content
    if not result or not result.strip():
        raise ValueError(
            f"The model returned an empty response for: {step_name}"
        )

    print(result)

    return result


def collect_user_details():
    """Collect the user's career goal and current learning background."""

    print("\n" + "=" * 60)
    print("       AI JOB RESEARCH & CAREER ROADMAP AGENT")
    print("=" * 60)

    print("\nLet's understand your career goal first.\n")

    details = {}

    details["role"] = input(
        "1. What role are you targeting? "
    ).strip()

    details["experience"] = input(
        "2. What is your experience level? "
        "(Student / Fresher / 0-1 years / Experienced): "
    ).strip()

    details["skills"] = input(
        "3. What technical skills do you currently know? "
    ).strip()

    details["goal"] = input(
        "4. What is your main career goal? "
    ).strip()

    details["hours"] = input(
        "5. How many hours can you study per day? "
    ).strip()

    if not all(details.values()):
        raise ValueError(
            "Please provide an answer to every question."
        )

    return details


def main():

    try:
        user = collect_user_details()

        # STAGE 1: Research relevant skills
        research_prompt = f"""
            You are a practical career research assistant.

            Analyze the skills and requirements relevant to the user's
            target career role.

            USER PROFILE:
            Target role: {user['role']}
            Experience level: {user['experience']}
            Current skills: {user['skills']}
            Career goal: {user['goal']}

            YOUR TASK:

            Identify the skills relevant to this target role.

            Organize your findings into these categories:

            1. Core technical skills
            2. Data and analytical skills, if relevant
            3. Frameworks, libraries and tools
            4. Software development and practical engineering skills
            5. Communication and problem-solving skills

            For every skill:
            - Explain what it is used for.
            - Explain why it matters for the target role.
            - Classify it as Essential or Preferred.

            IMPORTANT RULES:

            - Focus only on the user's target role.
            - Do not assume that every AI Engineer skill is relevant
            to every other technical role.
            - Do not assume the user already knows a skill.
            - Do not create a learning roadmap at this stage.
            - Do not generate a six-month or four-week study plan.
            - Do not claim that a skill is currently in high demand
            without verified job-market evidence.
            - Avoid unnecessary advanced technologies.
            - Keep the findings clear, specific and practical.
            - Do not describe your findings as evidence-based or
            market-validated unless actual sources are provided.
            - Do not attribute statistics or claims to Indeed,
            LinkedIn, Glassdoor or other platforms without evidence.
            - Do not generate a study plan or recommend a certification.
            - Present skills as general role guidance, not verified
            employer demand.
            - Do not claim that employers commonly require a skill
            unless actual job descriptions have been researched.
            - Do not mention job-market percentages or statistics
            without supporting sources.
            - Do not recommend unnecessary tools just to make
            the skill list longer.
            - Do not describe general role guidance as verified
            employer requirements.
            - Use Foundational, Role-dependent and Optional
            classifications instead of declaring every skill
            Essential.
            - Distinguish between different types of the target role
            when requirements vary.
            - Do not recommend advanced technologies unless
            relevant to the user's target role and experience.
            - Limit the research to the most relevant skills.

            End with a concise summary of the most important
            skills for this target role.
            """

        research = agent_step(
            "Researching Relevant Career Skills",
            research_prompt
        )

        # STAGE 2: Prioritize skills
        priority_prompt = f"""
        You are a practical career skills assessment assistant.

        Analyze the user's profile using the career skill research
        provided in Stage 1.

        USER PROFILE:
        Target role: {user['role']}
        Experience: {user['experience']}
        Current skills: {user['skills']}
        Career goal: {user['goal']}

        STAGE 1 RESEARCH:
        {research}

        YOUR TASK:

        1. EXISTING SKILLS
        Identify skills explicitly mentioned by the user.
        Do not assume their proficiency level.

        2. SKILLS NEEDING IMPROVEMENT

        Only identify skills where the user has provided
        evidence of some experience but has also indicated
        a need for improvement.

        If proficiency information is unavailable,
        write "Proficiency not assessed".

        Do not assume that an unmentioned skill is weak.

        3. SKILLS NOT YET CONFIRMED
        List important skills that the user has not mentioned.
        Do not automatically label them as skills the user cannot do.

        4. PRIORITY RANKING
        Select the five most useful skills for this user's
        target role.

        For each priority, explain:
        - Why it matters for the target role.
        - What the user should learn.
        - What practical evidence would demonstrate proficiency.

        5. FOUR-WEEK FOCUS
        From the five priorities, select three or four
        realistic focus areas for the next four weeks.

        IMPORTANT RULES:

        - Base your assessment on the information provided.
        - Never invent the user's skills or experience.
        - Do not assume Power BI proficiency is basic or advanced.
        - Do not invent job-market statistics or percentages.
        - Do not claim that a skill is required by most employers
        unless verified evidence is provided.
        - Do not recommend certifications as mandatory.
        - Avoid unnecessary tools and technologies.
        - Keep long-term priorities separate from the
        four-week learning focus.
        - Never infer the user's proficiency level from a
        skill name alone.
        - If proficiency is unknown, explicitly state
        "proficiency not assessed".
        - Keep the four-week focus to a maximum of four
        connected learning areas.
        - Do not introduce datasets, tools or deliverables
        that are not relevant to the selected focus.
        - Select priorities based on the user's stated career goal.
        - Consider the user's available learning time.
        - Select no more than three main focus areas for four weeks.
        - Do not make every unconfirmed skill a learning priority.
        - Prefer skills that can be demonstrated through one
        practical project.
        - Do not prioritize advanced frameworks when foundational
        skills need attention.
        - Clearly distinguish long-term skills from the
        immediate four-week learning priorities.

        End with a concise summary of the recommended
        four-week focus areas.
        """
        priorities = agent_step(
            "Analyzing and Prioritizing Skills",
            priority_prompt
        )

        # STAGE 3: Generate four-week roadmap
        roadmap_prompt = f"""
        You are a practical career learning-roadmap assistant.

        Create a personalized four-week learning roadmap using
        the user's profile and the skill-prioritization results.

        USER PROFILE:
        Target role: {user['role']}
        Experience: {user['experience']}
        Current skills: {user['skills']}
        Career goal: {user['goal']}
        Available study time: {user['hours']} hours per day.

        STAGE 1: CAREER SKILL RESEARCH
        {research}

        STAGE 2: SKILL PRIORITIZATION
        {priorities}

        YOUR TASK:

        Create a realistic four-week learning roadmap.

        ROADMAP REQUIREMENTS:

        1. Focus on the three or four learning areas selected
        in Stage 2.

        2. Divide the roadmap into four weeks.

        3. For each week include:
        - Learning objectives
        - Topics to study
        - Practical exercises
        - A weekly deliverable
        - Expected learning outcome

        4. Provide a manageable daily schedule based on
        the user's available study hours.

        5. Include sufficient time for hands-on practice
        and revision.

        6. Build one connected practical project across
        the four weeks instead of suggesting many
        unrelated projects.

        7. Recommend relevant learning resources.
        Prefer official documentation and established
        free learning resources.

        8. Never invent URLs, course names, certifications
        or resource availability.
        If a URL cannot be verified, provide the resource
        name without inventing a link.

        9. Do not make a certification compulsory.

        10. End with a self-assessment checklist containing
            practical evidence the user should be able to show.

        IMPORTANT RULES:

        - Follow the priorities from Stage 2.
        - Do not introduce unrelated technologies.
        - Do not assume the user has advanced knowledge.
        - Explain concepts progressively.
        - Keep the workload realistic.
        - Do not promise job readiness or employment
        after four weeks.
        - Do not generate a six-month or long-term plan.
        - Do not repeat the entire skill research.
        - Keep the roadmap focused on achievable outcomes.
        - Clearly state the assumed number of study days
        and calculate weekly study hours correctly.
        - Include a rest or revision day if appropriate.
        - Never assign a proficiency level that the user
        has not provided.
        - Design one practical project relevant to the
        user's target role.
        - Use the same project throughout all four weeks.
        - Choose tools and technologies relevant to
        the selected career.
        - Do not force SQL, Excel, Power BI, Python,
        machine learning or any other technology
        into every career roadmap.
        - Build the project progressively, with a
        manageable deliverable each week.
        - Clearly distinguish existing skills from
        skills the user still needs to develop.
        - Never assume a skill proficiency level.
        - The roadmap must follow the exact focus areas selected
        in Stage 2.
        - Do not introduce a new framework, programming language,
        database or technology unless Stage 2 selected it.
        - Build one beginner-friendly project using only the
        selected focus areas.
        - Do not require multiple separate notebooks or projects
        unless genuinely necessary.
        - Do not make advanced mathematics, deep learning,
        cloud deployment or MLOps compulsory for every
        AI Engineer roadmap.
        - Do not include optional activities as mandatory
        weekly deliverables.
        - Allocate time according to the user's actual daily
        study availability.
        - Prioritize project completion and the ability to
        explain the work in an interview.
        - A four-week roadmap is a starting point, not a promise
        of job readiness.

        The final output must contain exactly four weeks
        and a practical self-assessment checklist.
        """

        roadmap = agent_step(
            "Generating Personalized Four-Week Roadmap",
            roadmap_prompt
        )

        # Save the generated roadmap
        filename = "roadmap_output.txt"

        with open(filename, "w", encoding="utf-8") as file:
            file.write("AI JOB RESEARCH & CAREER ROADMAP\n")
            file.write("=" * 60 + "\n\n")

            file.write("USER PROFILE\n")
            for key, value in user.items():
                file.write(f"{key.title()}: {value}\n")

            file.write("\n\nSTAGE 1: CAREER SKILL RESEARCH\n")
            file.write(research)

            file.write("\n\nSTAGE 2: SKILL PRIORITIZATION\n")
            file.write(priorities)

            file.write("\n\nSTAGE 3: FOUR-WEEK ROADMAP\n")
            file.write(roadmap)

        print("\n" + "=" * 60)
        print("Agent task completed successfully!")
        print(f"Roadmap saved to: {filename}")
        print("=" * 60)

    except Exception as error:
        print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    main()
