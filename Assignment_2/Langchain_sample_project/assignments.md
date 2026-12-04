# LangChain Single-Agent Assignments

## Overview

You have been given a working LangChain agent project — **Email Humanizer** — as your reference implementation. Your task is to **build your own unique use case** using the exact same framework and patterns.

Study the `email_humanizer_agent.py` file carefully. Your agent must follow the same structure:

```
[User Input] --> [Tool 1] --> [Tool 2] --> [Final Output]
```

Each student below has been assigned their **own unique agent**. Build the one next to your name — do not swap or copy another student's use case.

---

## What You Must Build

Using the same LangChain patterns from the reference code:

- `ChatOpenAI` — the LLM
- `PromptTemplate` — to shape LLM responses
- `@tool` decorator — to define at least 2 tools
- `create_agent` — to wire everything together
- A `SYSTEM_PROMPT` — to define agent behaviour
- A `run_<your_agent>()` function — as the main entry point
- A simple CLI loop in `main()` — so anyone can run and try your agent

---

## Submission Steps

1. **Fork or clone** this repo to your local machine
2. **Create your own Python file** (e.g., `debate_coach_agent.py`) — do NOT modify `email_humanizer_agent.py`
3. **Build your use case** following the same structure
4. **Test it** — make sure it runs end-to-end with your OpenAI key
5. **Push your code** to a **new public GitHub repository** under your own account
6. **Share the GitHub link** in the Excel sheet shared on WhatsApp

Your repo must contain:
- Your agent `.py` file
- A `requirements.txt`
- A `.env.example` file (never commit your real `.env`)
- A `README.md` explaining what your agent does and how to run it

---

## Individual Assignments

---

### 1. Sushanth Arunachalam — Bug Report Writer Agent

**Use Case:** A tester or user pastes a messy description of something that went wrong in an app. The agent extracts the facts of the bug and then writes a clean, developer-ready bug report.

**Tool 1 — `extract_bug_details`**
- Input: a rough, unstructured description of the problem (what the user did, what happened, any error text)
- Task: Pull out the affected feature, steps taken, expected vs actual behaviour, environment clues, and estimate severity (low / medium / high / critical)
- Output: A structured bug fact sheet with a severity rating and a list of any missing information

**Tool 2 — `write_bug_report`**
- Input: the bug fact sheet from Tool 1
- Task: Write a formal bug report with a precise title, numbered reproduction steps, expected result, actual result, severity, and questions for the reporter
- Output: A ready-to-file bug report in Markdown

**System Prompt:** The agent acts as a senior QA engineer who turns vague complaints into bug reports developers can act on immediately.

---

### 2. Nandhini Rajasekaran — Cover Letter Writer Agent

**Use Case:** A job seeker pastes a job description and a short summary of their background. The agent maps their experience to the role and then writes a tailored cover letter.

**Tool 1 — `match_profile_to_job`**
- Input: the job description and the candidate's background summary
- Task: Identify the top 4–5 requirements of the role and match each to the candidate's most relevant experience, noting any gaps honestly
- Output: A requirement-to-experience match table with the strongest selling points highlighted

**Tool 2 — `write_cover_letter`**
- Input: the match table from Tool 1 + the company and role name
- Task: Write a concise, confident cover letter (250–300 words) that opens with a hook, leads with the strongest matches, and closes with a clear call to action
- Output: A complete cover letter ready to send

**System Prompt:** The agent acts as a career coach who helps candidates present a genuine, well-targeted case for why they fit a role.

---

### 3. Jyoti Sinha — LinkedIn Post Creator Agent

**Use Case:** A professional shares a rough idea, achievement, or lesson learned. The agent finds the most engaging angle and then writes a polished LinkedIn post.

**Tool 1 — `find_post_angle`**
- Input: a rough idea, experience, or achievement in a few sentences, plus the target audience
- Task: Identify the core insight, choose the best storytelling angle (lesson learned, contrarian take, behind-the-scenes, how-to), and propose 3 opening hooks
- Output: A post brief with the chosen angle, key message, and 3 hook options

**Tool 2 — `write_linkedin_post`**
- Input: the post brief from Tool 1
- Task: Write a LinkedIn post of 120–180 words using the best hook, short readable lines, one concrete example, a closing question to invite comments, and 3–5 relevant hashtags
- Output: A ready-to-publish LinkedIn post

**System Prompt:** The agent acts as a personal-branding strategist who helps professionals share real experiences in a way people actually want to read.

---

### 4. Manazir Hasan Chishti — Regex Builder Agent

**Use Case:** A developer describes in plain English the text pattern they need to match (e.g., "Indian mobile numbers with optional +91"). The agent defines the matching rules and then produces a tested, explained regular expression.

**Tool 1 — `define_pattern_rules`**
- Input: a plain-English description of what should and should not match
- Task: Break the requirement into precise matching rules, list edge cases, and produce 5 strings that must match and 5 that must not
- Output: A rule list with positive and negative test examples

**Tool 2 — `build_and_explain_regex`**
- Input: the rules and test examples from Tool 1
- Task: Write the regular expression, explain each part of it token by token, and show how it behaves against every test example
- Output: The final regex, a part-by-part explanation, and a pass/fail table for the test strings

**System Prompt:** The agent acts as a patient regex expert who never hands over a pattern without explaining it and proving it works.

---

### 5. John Felix — Contract Clause Explainer Agent

**Use Case:** A user pastes a rental agreement, offer letter, or terms-of-service text. The agent pulls out the clauses that matter and then explains them in plain language with points to watch out for.

**Tool 1 — `extract_key_clauses`**
- Input: the full text of a contract or agreement
- Task: Identify the most important clauses — payment, duration, termination, penalties, liabilities, renewal — and quote the relevant wording for each
- Output: A list of key clauses grouped by category with the original wording

**Tool 2 — `explain_in_plain_language`**
- Input: the key clauses from Tool 1
- Task: Explain each clause in simple everyday language, flag anything unusual or one-sided, and suggest questions to ask before signing
- Output: A plain-language summary with a "watch out for" list and questions to ask (with a note that it is not legal advice)

**System Prompt:** The agent acts as a helpful guide who makes dense legal documents understandable, while always reminding users it does not replace a lawyer.

---

### 6. Ashok Jadhav — Sales Objection Handler Agent

**Use Case:** A salesperson describes their product and the type of customer they are pitching to. The agent predicts the objections the customer will raise and then prepares persuasive responses.

**Tool 1 — `predict_objections`**
- Input: product or service description, price point, and customer type
- Task: Predict the 5–6 most likely objections (price, trust, timing, competitor, need) and explain the real concern behind each one
- Output: A ranked list of objections with the underlying concern for each

**Tool 2 — `write_objection_responses`**
- Input: the objections from Tool 1 + the product description
- Task: Write a short, empathetic, honest response for each objection using the acknowledge → reframe → evidence → next step pattern
- Output: An objection-handling cheat sheet ready to use on a sales call

**System Prompt:** The agent acts as a veteran sales trainer who prepares reps to handle pushback with empathy instead of pressure.

---

### 7. Pradnya Dusane — Lesson Plan Creator Agent

**Use Case:** A teacher or trainer provides a topic, the learners' level, and the session length. The agent sets clear learning objectives and then builds a minute-by-minute lesson plan.

**Tool 1 — `define_learning_objectives`**
- Input: topic, learner level (e.g., Class 8, beginner adults), and session duration
- Task: Write 3–4 measurable learning objectives, list prerequisite knowledge, and identify the concepts learners usually find hardest
- Output: A learning brief with objectives, prerequisites, and likely sticking points

**Tool 2 — `build_lesson_plan`**
- Input: the learning brief from Tool 1 + the session duration
- Task: Build a timed lesson plan with a warm-up, explanation, guided activity, independent practice, and a quick assessment — each mapped to an objective
- Output: A minute-by-minute lesson plan with activities, materials needed, and 3 check-for-understanding questions

**System Prompt:** The agent acts as an experienced instructional designer who makes every minute of a class count.

---

### 8. Md Ahtesham — Code Documentation Agent

**Use Case:** A developer pastes a function or class with little or no documentation. The agent works out what the code does and then writes proper docstrings and usage notes for it.

**Tool 1 — `analyze_code_behavior`**
- Input: a code snippet (function, class, or small module)
- Task: Determine the purpose of the code, its parameters and types, return values, side effects, exceptions raised, and any non-obvious logic
- Output: A structured behaviour summary for each function or method

**Tool 2 — `write_docstrings`**
- Input: the behaviour summary from Tool 1 + the original code
- Task: Return the same code with clear docstrings added (summary line, Args, Returns, Raises) and a short usage example — without changing the logic
- Output: The fully documented code plus a usage example

**System Prompt:** The agent acts as a documentation-obsessed engineer who makes any codebase easy for the next developer to pick up.

---

### 9. Vivekanand Hiremath — Project Status Report Agent

**Use Case:** A project manager pastes rough weekly notes — tasks done, things in progress, blockers. The agent classifies the updates and then writes a crisp status report for stakeholders.

**Tool 1 — `classify_project_updates`**
- Input: unstructured weekly notes from the project team
- Task: Sort the notes into completed, in progress, blocked, and upcoming; identify risks; and assign an overall status (Green / Amber / Red) with a reason
- Output: A categorised update sheet with an overall RAG status and key risks

**Tool 2 — `write_status_report`**
- Input: the categorised update sheet from Tool 1
- Task: Write an executive-friendly status report with a two-line summary, highlights, blockers with the help needed, and next week's priorities
- Output: A one-page status report ready to email to stakeholders

**System Prompt:** The agent acts as a seasoned programme manager who tells stakeholders exactly what they need to know in under a minute.

---

### 10. Manisha Shegade — Job Description Writer Agent

**Use Case:** A hiring manager gives a few lines about a role they need to fill. The agent defines the full role profile and then writes an attractive, inclusive job description.

**Tool 1 — `define_role_profile`**
- Input: job title, team context, and a rough list of what the person will do
- Task: Define the key responsibilities, must-have vs nice-to-have skills, experience level, and what success looks like in the first 6 months
- Output: A structured role profile separating must-haves from nice-to-haves

**Tool 2 — `write_job_description`**
- Input: the role profile from Tool 1
- Task: Write a clear, engaging job description with a role summary, responsibilities, requirements, and "why join us" — using inclusive, jargon-free language
- Output: A ready-to-post job description

**System Prompt:** The agent acts as a talent acquisition specialist who writes job posts that attract the right candidates and scare away no one unnecessarily.

---

### 11. Bhupender Singh Negi — Event Planner Agent

**Use Case:** A user describes an event they want to host — type, guest count, budget, and date. The agent works out what the event requires and then produces a full plan with a timeline.

**Tool 1 — `analyze_event_requirements`**
- Input: event type (birthday, team offsite, wedding function, meetup), number of guests, budget, and date
- Task: Work out the needs for venue, food, decor, entertainment, and logistics, and split the budget across categories
- Output: An event requirements brief with a category-wise budget split

**Tool 2 — `create_event_plan`**
- Input: the requirements brief from Tool 1
- Task: Build a countdown task timeline (4 weeks before → event day), a run-of-show schedule for the day, and a backup plan for the most likely problem
- Output: A complete event plan with a task checklist, day schedule, and contingency note

**System Prompt:** The agent acts as an organised event planner who makes sure hosts enjoy their own event instead of worrying about it.

---

### 12. Barnali Sarma Biswal — Book Recommendation Agent

**Use Case:** A reader shares a few books they loved, ones they disliked, and what mood they are in. The agent builds a taste profile and then recommends a personalised reading list.

**Tool 1 — `build_reader_profile`**
- Input: favourite books or authors, disliked books, preferred genres, and current mood or goal
- Task: Identify the patterns in the reader's taste — themes, pacing, writing style, tone — and what they are likely looking for right now
- Output: A reader taste profile with preferred themes, styles, and things to avoid

**Tool 2 — `recommend_reading_list`**
- Input: the taste profile from Tool 1
- Task: Recommend 5 books with a one-line pitch each and a specific reason it fits this reader, including one "stretch pick" outside their comfort zone
- Output: A personalised reading list with reasons and a suggested reading order

**System Prompt:** The agent acts as a well-read bookshop owner who always knows the perfect next book for each customer.

---

### 13. Sagar Khan — Startup Idea Validator Agent

**Use Case:** A founder describes a startup idea in a few sentences. The agent stress-tests the idea and then lays out a low-cost plan to validate it before building anything.

**Tool 1 — `stress_test_idea`**
- Input: the startup idea, target customer, and how it would make money
- Task: Evaluate the problem severity, target market, existing alternatives, and the riskiest assumptions the idea depends on
- Output: An idea scorecard with strengths, weaknesses, and the top 3 riskiest assumptions

**Tool 2 — `create_validation_plan`**
- Input: the idea scorecard from Tool 1
- Task: Design a 2-week validation plan — one cheap experiment per risky assumption, 5 customer interview questions, and clear pass/fail signals
- Output: A step-by-step validation plan with experiments, interview questions, and success criteria

**System Prompt:** The agent acts as a candid startup mentor who helps founders test ideas cheaply before investing time and money.

---

### 14. Raja Annabathin — Tech Stack Advisor Agent

**Use Case:** A developer or founder describes an app they want to build. The agent analyses the technical requirements and then recommends a suitable tech stack with justification.

**Tool 1 — `analyze_project_requirements`**
- Input: app description, expected number of users, team size and skills, timeline, and budget
- Task: Identify the technical needs — type of app, data storage, real-time features, scale, security, integrations — and the main constraints
- Output: A technical requirements profile with priorities and constraints

**Tool 2 — `recommend_tech_stack`**
- Input: the requirements profile from Tool 1
- Task: Recommend a frontend, backend, database, and hosting choice with a reason for each, one alternative per layer, and the trade-offs of the recommended stack
- Output: A tech stack recommendation table with reasons, alternatives, and trade-offs

**System Prompt:** The agent acts as a pragmatic solutions architect who recommends boring, proven technology unless there is a real reason not to.

---

### 15. Bejoy — Customer Review Insights Agent

**Use Case:** A business owner pastes a batch of customer reviews for their product or service. The agent analyses the feedback and then turns it into a prioritised improvement plan.

**Tool 1 — `analyze_reviews`**
- Input: a set of customer reviews pasted as text
- Task: Determine overall sentiment, group feedback into recurring themes (quality, price, delivery, support), and count how often each theme appears
- Output: A sentiment summary with top praised themes and top complaint themes

**Tool 2 — `create_improvement_plan`**
- Input: the review analysis from Tool 1
- Task: Convert the complaint themes into prioritised actions (quick wins vs long-term fixes) and suggest how to promote the strengths customers already love
- Output: A prioritised action plan plus 2 marketing messages based on real customer praise

**System Prompt:** The agent acts as a customer-insights analyst who turns raw feedback into decisions a business can act on this week.

---

### 16. Suraj Shetty — Social Media Content Calendar Agent

**Use Case:** A small business or creator describes their brand and audience. The agent defines their content strategy and then builds a one-week posting calendar.

**Tool 1 — `define_content_pillars`**
- Input: brand or business description, target audience, platforms used, and the goal (awareness, sales, community)
- Task: Define 3–4 content pillars, the right tone of voice, and the best post formats for each platform
- Output: A content strategy brief with pillars, tone, and format recommendations

**Tool 2 — `build_weekly_calendar`**
- Input: the content strategy brief from Tool 1
- Task: Create a 7-day posting calendar with a post idea, format, caption draft, and suggested posting time for each day, balanced across the pillars
- Output: A day-by-day content calendar in table form with caption drafts

**System Prompt:** The agent acts as a social media manager who makes sure a brand never has to wonder "what do we post today?"

---

### 17. Ada Khan — Short Story Writer Agent

**Use Case:** A user provides a genre, a main character, and a one-line premise. The agent plots the story and then writes a complete short story from that plot.

**Tool 1 — `create_story_outline`**
- Input: genre, main character, setting, and a one-line premise
- Task: Build a plot outline with an opening hook, rising conflict, a turning point, climax, and resolution — plus the character's motivation and flaw
- Output: A five-part story outline with a character sketch

**Tool 2 — `write_short_story`**
- Input: the story outline from Tool 1
- Task: Write a 500–700 word short story following the outline, with vivid sensory detail, natural dialogue, and a satisfying or surprising ending
- Output: A complete short story with a title

**System Prompt:** The agent acts as a creative writing mentor who turns a spark of an idea into a story worth reading to the end.

---

### 18. Surbhi Kumari — Presentation Outline Agent

**Use Case:** A user shares a presentation topic, the audience, and the time available. The agent shapes the core message and then produces a slide-by-slide outline with speaker notes.

**Tool 1 — `shape_core_message`**
- Input: presentation topic, audience, time slot, and the action the presenter wants the audience to take
- Task: Define the single key takeaway, 3 supporting points, and the storyline (problem → insight → solution → ask)
- Output: A message map with the key takeaway, supporting points, and narrative flow

**Tool 2 — `write_slide_outline`**
- Input: the message map from Tool 1 + the time slot
- Task: Create a slide-by-slide outline — title, 3 bullet points, suggested visual, and short speaker notes per slide — sized to fit the time available
- Output: A complete slide outline with speaker notes and a strong opening and closing line

**System Prompt:** The agent acts as a presentation coach who makes sure every slide earns its place and the audience remembers the message.

---

### 19. Jayesh — Negotiation Prep Agent

**Use Case:** A user describes an upcoming negotiation — a salary discussion, vendor deal, or rent renewal. The agent analyses both sides' positions and then prepares a strategy and talking script.

**Tool 1 — `analyze_negotiation_position`**
- Input: the situation, what the user wants, what they think the other side wants, and their fallback option
- Task: Identify each side's interests, the user's leverage, their walk-away point, and the realistic range of agreement
- Output: A negotiation position map with leverage points, target, and walk-away limit

**Tool 2 — `write_negotiation_playbook`**
- Input: the position map from Tool 1
- Task: Write an opening statement, 3 key talking points, responses to the 3 most likely pushbacks, and possible trade-offs to offer
- Output: A negotiation playbook with exact phrases the user can say

**System Prompt:** The agent acts as a calm negotiation coach who helps people ask for what they deserve without damaging the relationship.

---

### 20. Sourabh Kale — Prompt Improver Agent

**Use Case:** A user pastes a prompt they wrote for an AI model that isn't giving good results. The agent diagnoses the weaknesses of the prompt and then rewrites it into a much stronger version.

**Tool 1 — `critique_prompt`**
- Input: the user's original prompt and a note on what result they actually wanted
- Task: Evaluate the prompt for clarity, missing context, undefined output format, ambiguity, and lack of examples or constraints
- Output: A prompt critique listing specific weaknesses with a short explanation of each

**Tool 2 — `rewrite_prompt`**
- Input: the critique from Tool 1 + the original prompt
- Task: Rewrite the prompt with a clear role, context, task, constraints, and output format — and explain what changed and why
- Output: The improved prompt plus a short before/after change summary

**System Prompt:** The agent acts as a prompt engineering expert who shows users exactly why a prompt fails and how to fix it.

---

### 21. Saurabh Tomar — Decision Helper Agent

**Use Case:** A user is stuck choosing between 2–3 options (job offers, laptops, cities to move to). The agent builds a structured comparison and then gives a reasoned recommendation.

**Tool 1 — `build_decision_matrix`**
- Input: the options being considered and what matters most to the user
- Task: Define 4–6 decision criteria with weights based on the user's priorities, and score each option against every criterion with a short reason
- Output: A weighted decision matrix with scores and reasoning

**Tool 2 — `recommend_decision`**
- Input: the decision matrix from Tool 1
- Task: Recommend the best option, explain the deciding factors, state what would change the recommendation, and suggest one step to reduce the remaining uncertainty
- Output: A clear recommendation with reasoning, caveats, and a next step

**System Prompt:** The agent acts as a level-headed advisor who helps people make tough choices with structure instead of stress.

---

### 22. Prashant Bhopate — SOP Writer Agent

**Use Case:** A team member describes in rough words how a recurring task is done (e.g., onboarding a new employee, releasing a build). The agent maps the process and then writes a formal Standard Operating Procedure.

**Tool 1 — `map_process_steps`**
- Input: a rough, informal description of how a process is carried out
- Task: Break the process into ordered steps, identify who is responsible for each, the tools or inputs needed, decision points, and where mistakes commonly happen
- Output: A structured process map with steps, owners, inputs, and risk points

**Tool 2 — `write_sop_document`**
- Input: the process map from Tool 1
- Task: Write a formal SOP with purpose, scope, roles, numbered step-by-step instructions, quality checks, and a troubleshooting section
- Output: A complete SOP document in Markdown

**System Prompt:** The agent acts as an operations excellence lead who documents processes so clearly that a new joiner can follow them on day one.

---

### 23. Vijaya — Meal Planner & Grocery List Agent

**Use Case:** A user shares their dietary preference, household size, cooking time available, and weekly budget. The agent plans a week of meals and then generates an organised grocery list.

**Tool 1 — `plan_weekly_meals`**
- Input: dietary preference (veg / non-veg / vegan), number of people, cooking time per day, budget, and any allergies
- Task: Create a balanced 7-day plan for breakfast, lunch, and dinner that reuses ingredients smartly and fits the time and budget
- Output: A 7-day meal plan table with a brief note on nutrition balance

**Tool 2 — `create_grocery_list`**
- Input: the meal plan from Tool 1 + the number of people
- Task: Consolidate all ingredients into one grocery list grouped by section (vegetables, grains, dairy, spices) with approximate quantities, and add 2 meal-prep tips
- Output: A categorised grocery list with quantities and prep tips

**System Prompt:** The agent acts as a practical home nutrition planner who ends the daily "what should we cook today?" question.

---

### 24. Yash — YouTube Script Writer Agent

**Use Case:** A creator provides a video topic, target audience, and desired video length. The agent plans the video structure and then writes the full script.

**Tool 1 — `plan_video_structure`**
- Input: video topic, target audience, and target length in minutes
- Task: Plan the video with a 10-second hook, an intro promise, 3–5 main segments with timestamps, and a call to action — plus 3 title options
- Output: A timestamped video outline with title options and a thumbnail text idea

**Tool 2 — `write_video_script`**
- Input: the video outline from Tool 1
- Task: Write the full word-for-word script in a conversational tone, with on-screen visual cues in brackets and smooth transitions between segments
- Output: A complete video script ready to record

**System Prompt:** The agent acts as a YouTube scriptwriter who keeps viewers watching from the first second to the last.

---

### 25. Sameer Shah — Insurance Claim Letter Writer Agent

**Use Case:** A policyholder describes an incident in plain words (e.g., a damaged phone, a car accident, a hospital stay) along with their policy type. The agent organises the facts of the claim and then writes a formal claim letter to the insurer.

**Tool 1 — `organize_claim_details`**
- Input: an informal description of the incident, the policy type (health / motor / home / gadget), and any amounts or dates the user remembers
- Task: Extract the date, location, what happened, the loss or damage, the estimated claim amount, and list the supporting documents the insurer will likely ask for — flag any missing information
- Output: A structured claim summary with a documents checklist and a list of missing details

**Tool 2 — `write_claim_letter`**
- Input: the claim summary from Tool 1
- Task: Write a clear, polite, and factual claim letter with a subject line, policy reference placeholder, incident description, amount claimed, list of attachments, and a request for acknowledgement
- Output: A ready-to-send claim letter in Markdown

**System Prompt:** The agent acts as an experienced insurance claims assistant who helps people file complete, well-documented claims the first time.

---

## Evaluation Criteria

| Criteria | Points |
|---|---|
| Code follows the same LangChain agent structure as `email_humanizer_agent.py` | 20 |
| Both tools are implemented correctly using `@tool` and `PromptTemplate` | 20 |
| Agent runs end-to-end without errors | 20 |
| `README.md` clearly explains the use case and how to run it | 20 |
| GitHub repo is public, clean, and has `.env.example` (no real API key committed) | 20 |
| **Total** | **100** |

---

## Tips

- Start by running the original `email_humanizer_agent.py` first so you understand the flow
- Read the `README.md` in this repo — it explains the agent's think → act → observe loop
- Your `.env` file must never be pushed to GitHub — add it to `.gitignore`
- Test with simple inputs first before trying complex ones
- The `SYSTEM_PROMPT` is the brain of your agent — write it clearly, and tell the agent to always use Tool 1 first, then Tool 2

---

*Deadline and submission link: shared on WhatsApp. Post your GitHub URL in the Excel sheet.*
