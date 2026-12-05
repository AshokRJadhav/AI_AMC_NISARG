# Sales Objection Handling Agent - LangChain Single Agent Project

A beginner-friendly project that teaches you how to build a **tool-calling agent** using **LangChain + OpenAI**. The agent takes a sales scenario, predicts likely customer objections, generates empathetic responses, and then rewrites those responses so they sound natural and conversational.

## What You'll Learn

- How LangChain agents work
- How to create custom tools using the `@tool` decorator
- How an agent chooses and executes tools
- How PromptTemplate controls LLM behavior
- How multi-step tool calling works
- How to chain AI-generated outputs through multiple tools
- How to build practical sales enablement applications with AI

## How It Works

```text
User Sales Scenario
        |
        v
[Agent thinks: "I need to identify objections"]
        |
        v
[Tool: create_objection_cheatsheet]
        |
        |--> Predict likely customer objections
        |--> Explain underlying concerns
        |--> Create empathetic responses
        |--> Suggest next steps
        |
        v
[Agent thinks: "Now I should make these sound natural"]
        |
        v
[Tool: humanize_email]
        |
        |--> Adds conversational language
        |--> Improves empathy
        |--> Removes robotic wording
        |
        v
Final Humanized Objection Handling Cheat Sheet
```

## What This Project Does

A sales representative enters a sales scenario such as:

- Selling CRM software to a growing sales team
- Proposing a premium consulting package
- Introducing an AI automation solution
- Offering a new SaaS platform

The agent then:

- Predicts the five most likely customer objections
- Identifies the real concern behind each objection
- Creates honest, empathetic responses
- Suggests practical next steps
- Humanizes the responses to sound more natural
- Returns a ready-to-use objection handling guide

## LangChain Concepts Covered

| Concept | Where It Appears |
|----------|------------------|
| LLM | ChatOpenAI |
| Prompt Templates | DRAFT_PROMPT and HUMANIZER_PROMPT |
| Tools | create_objection_cheatsheet, humanize_email |
| Agent | create_agent() |
| Tool Calling | Agent invokes both tools automatically |
| HumanMessage | User input passed to the agent |
| Environment Variables | OPENAI_API_KEY from .env |
| Logging | Tool execution tracking |

## Project Files

```text
sales_objection_agent.py      Main LangChain Agent
requirements.txt             Python dependencies
.env.example                 Example environment variables
.gitignore                   Ignored local files
README.md                    Project documentation
```

## Prerequisites

- Python 3.10 or higher
- OpenAI API Key
- Basic understanding of sales conversations

## Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd sales_objection_agent
```

### 2. Create a Virtual Environment

Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Your OpenAI API Key

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
```

Never commit your actual API key to GitHub.

## Run the Project

```bash
python sales_objection_agent.py
```

You will see:

```text
SALES OBJECTION HANDLING AGENT

-----------------------------------
Type 'quit' to exit.

Sales Scenario:
```

Enter a sales situation and the agent will generate a complete objection handling cheat sheet.

## Example

### Input

```text
Selling an AI-powered CRM platform to a mid-sized company with a limited technology budget.
```

### Output

```text
## Objection 1

Customer Might Say:
"We don't have enough budget for this right now."

Underlying Concern:
They are unsure whether the ROI justifies the cost.

Suggested Response:
"I completely understand. Many companies want to make sure the investment delivers measurable value before moving forward. Would it help if we looked at the specific areas where you hope to improve efficiency?"

Next Step:
Discuss business outcomes and expected ROI.
```

(The agent continues with additional likely objections.)

## Agent Workflow

### Step 1: Generate Objection Cheat Sheet

The first tool:

```python
create_objection_cheatsheet()
```

Creates:

- Likely objections
- Hidden concerns
- Suggested responses
- Recommended next steps

### Step 2: Humanize Responses

The second tool:

```python
humanize_email()
```

Improves:

- Conversational tone
- Empathy
- Readability
- Natural sales language

### Step 3: Return Final Output

The agent returns a polished objection-handling guide ready for use during customer conversations.

## Code Walkthrough

| Step | What Happens |
|--------|-------------|
| 1 | Load environment variables |
| 2 | Initialize GPT-4.1-mini |
| 3 | Create Prompt Templates |
| 4 | Build objection generation tool |
| 5 | Build response humanization tool |
| 6 | Configure system prompt |
| 7 | Create LangChain agent |
| 8 | Run user interaction loop |
| 9 | Display final objection handling guide |

## Tech Stack

- LangChain
- OpenAI GPT-4.1-mini
- Python
- python-dotenv
- PromptTemplate
- LangChain Agents

## Important Note

This project is intended for educational purposes and sales training.

The generated responses are AI suggestions and should be reviewed before use in real customer conversations. Always ensure claims about products, pricing, or benefits are accurate and supported.

## Key Takeaways

- Agents can automatically decide which tools to call.
- Prompt templates help structure LLM output.
- Tool chaining enables multi-step reasoning workflows.
- AI can assist sales preparation without using pressure tactics.
- Humanized responses create more natural customer conversations.
- LangChain makes it easy to build practical business-focused AI agents.