# Sales Lead Qualifier - Learn LangGraph Step by Step

A beginner-friendly LangGraph project that analyzes sales conversation notes and determines whether a prospect should be classified as a **HOT Lead** or a **NURTURE Lead**.

The project demonstrates a practical sales qualification workflow using LangGraph:

```text
          [Sales Notes]
                 |
                 v
         summarize_notes
                 |
      +----------+-----------+
      |          |           |
      v          v           v
 assess_    assess_     assess_
 budget      need &      authority
   fit       urgency
      \          |           /
       \         |          /
        +--------+---------+
                 |
                 v
      decide_lead_status
                 |
         conditional route
          /             \
         v               v
 hot_lead_action   nurture_lead_plan
       plan             |
         |              |
        END            END
```

## What This Project Does

A salesperson enters notes from an initial conversation with a prospect such as:

- We are evaluating CRM solutions for our growing sales team.
- We have budget approval for this quarter.
- Our sales director will make the final decision.
- We need a solution before next month.

The graph then:

- Summarizes the prospect conversation.
- Runs three qualification specialists in parallel:
  - Budget Assessment
  - Need & Urgency Assessment
  - Decision Authority Assessment
- Combines those assessments into a lead qualification decision.
- Determines whether the lead is:
  - HOT
  - NURTURE
- Generates a tailored follow-up action plan.
- Prints the qualification result and execution log.

## LangGraph Concepts Covered

| Concept | Where It Appears |
|----------|------------------|
| State | SalesLeadState Pydantic model |
| Nodes | summarize_notes, assess_budget_fit, assess_need_and_urgency, assess_decision_authority, decide_lead_status, hot_lead_action_plan, nurture_lead_plan |
| Parallel Execution | Budget, Need, and Authority assessments run simultaneously |
| Fan-in | Multiple assessments merge into decide_lead_status |
| Conditional Edges | route_after_decision decides HOT or NURTURE path |
| Final Output | hot_lead_action_plan or nurture_lead_plan |
| Message Accumulation | messages: Annotated[list, operator.add] |

## Project Files

```text
sales_lead_qualifier.py    Main LangGraph project
architecture.md            Architecture explanation
architecture.drawio        Diagram source file
requirements.txt           Python dependencies
.env.example               Example environment file
.gitignore                 Ignored local files
```

## Setup

### 1. Create and Activate a Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux

```bash
python -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Your OpenAI API Key

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

Never commit your real `.env` file.

### 4. Run the Project

```bash
python sales_lead_qualifier.py
```

## Expected Flow

### Example Input

```text
The prospect is evaluating CRM platforms for a team of 50 sales reps. Budget has been approved for this quarter. The sales director and operations manager are involved in the decision. They want implementation completed within two months.
```

The graph will:

- Summarize the prospect information.
- Evaluate budget strength.
- Evaluate business need and urgency.
- Evaluate decision-making authority.
- Decide whether the lead is HOT or NURTURE.
- Generate the appropriate action plan.
- Display a message log showing node execution order.

## Code Walkthrough

| Step | What Happens | File |
|--------|-------------|------|
| 1 | Define SalesLeadState | sales_lead_qualifier.py |
| 2 | Initialize ChatOpenAI | sales_lead_qualifier.py |
| 3 | Create assessment nodes | sales_lead_qualifier.py |
| 4 | Build lead decision logic | sales_lead_qualifier.py |
| 5 | Add graph nodes and edges | sales_lead_qualifier.py |
| 6 | Configure conditional routing | sales_lead_qualifier.py |
| 7 | Compile graph as app | sales_lead_qualifier.py |
| 8 | Run with run_lead_check() | sales_lead_qualifier.py |

## Lead Qualification Logic

A lead is generally considered **HOT** when:

- The prospect has a strong business need.
- The need appears time-sensitive or urgent.
- There is a path to the decision-maker.
- Budget is available or not a clear blocker.

A lead is generally classified as **NURTURE** when:

- Multiple qualification factors are unknown.
- Budget remains uncertain.
- Decision authority is unclear.
- The prospect is not actively evaluating solutions.

## Sample Output

```text
Verdict: HOT

Reason:
Prospect has a clear business need, approved budget,
and identified decision-makers.

HOT LEAD ACTION PLAN
====================================

- Schedule follow-up within 48 hours.
- Confirm implementation timeline.
- Engage the decision maker directly.
- Validate remaining purchase criteria.
```

## Important Note

This is a learning project designed to demonstrate LangGraph orchestration patterns for sales qualification workflows.

The generated assessments are AI-assisted recommendations and should not replace human sales judgment. Final qualification decisions should always be reviewed by sales professionals.

## Key Takeaways

- State carries lead information throughout the workflow.
- Nodes perform focused qualification tasks.
- Parallel execution speeds up independent assessments.
- Fan-in combines multiple qualification signals.
- Conditional edges dynamically route HOT and NURTURE leads.
- LangGraph provides a clean way to model real-world sales processes.