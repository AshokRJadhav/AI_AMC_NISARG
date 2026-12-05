import sys
import operator
from typing import Annotated
from urllib import response

from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

sys.stdout.reconfigure(encoding="utf-8")
load_dotenv()


class SalesLeadState(BaseModel):
    sales_person_note: str = ""
    budget_assessment: str = ""
    need_assessment: str = ""
    authority_assessment: str = ""
    is_hot_lead: bool = False
    decision_reason: str = ""
    final_plan: str = ""
    messages: Annotated[list, operator.add] = []


llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.2)

def summarize_notes(state: SalesLeadState) -> dict:
    response = llm.invoke(
        f"You are a sales operations analyst. Summarize these notes from a first "
        f"conversation with a prospect in 3-4 sentences: who they are, what they want, "
        f"and any budget, timing or decision-maker hints. "
        f"Use ONLY the notes. Do not invent facts.\n\n"
        f"NOTES:\n{state.sales_person_note}"
    )
    return {
        "prospect_summary": response.content,
        "messages": ["[summarize_notes] Done"],
    }

def assess_budget_fit(state: SalesLeadState) -> dict:
    response = llm.invoke(
        f"You are a sales qualification specialist focused on BUDGET. "
        f"Judge whether the prospect can afford the product or service, "
        f"based ONLY on the notes below. Do not invent facts. "
        f"If budget is not mentioned, the rating is 'unknown'.\n\n"
        f"NOTES:\n{state.sales_person_note}\n\n"
        f"Reply in exactly this format:\n"
        f"Rating: strong / moderate / weak / unknown\n"
        f"Evidence: what in the notes supports the rating (or 'none')\n"
        f"Gap: what we still need to find out about budget"
    )
    return {
        "budget_assessment": response.content,
        "messages": ["[assess_budget_fit] Done"],
    }

def assess_need_and_urgency(state: SalesLeadState) -> dict:
    response = llm.invoke(
        f"You are a sales qualification specialist focused on NEED and urgency. "
        f"Judge how strong the prospect's problem or need is, and how urgently they need a solution, "
        f"based ONLY on the notes below. Do not invent facts. "
        f"If need is not mentioned, the rating is 'unknown'.\n\n"
        f"NOTES:\n{state.sales_person_note}\n\n"
        f"Reply in exactly this format:\n"
        f"Rating: strong / moderate / weak / unknown\n"
        f"Evidence: what in the notes supports the rating (or 'none')\n"
        f"Gap: what we still need to find out about need"
    )
    return {
        "need_assessment": response.content,
        "messages": ["[assess_need_and_urgency] Done"],
    }

def assess_decision_authority(state: SalesLeadState) -> dict:
    response = llm.invoke(
        f"You are a sales qualification specialist focused on DECISION AUTHORITY. "
        f"Judge whether the prospect has the authority to make a purchase decision, "
        f"based ONLY on the notes below. Do not invent facts. "
        f"If authority is not mentioned, the rating is 'unknown'.\n\n"
        f"NOTES:\n{state.sales_person_note}\n\n"
        f"Reply in exactly this format:\n"
        f"Rating: strong / moderate / weak / unknown\n"
        f"Evidence: what in the notes supports the rating (or 'none')\n"
        f"Gap: what we still need to find out about authority"
    )
    return {
        "authority_assessment": response.content,
        "messages": ["[assess_decision_authority] Done"],
    }
import json   # add back to your imports


def decide_lead_status(state: SalesLeadState) -> dict:
    response = llm.invoke(
        f"You are a sales manager deciding whether a lead is HOT or should be NURTURED. "
        f"Base your decision ONLY on the assessments below. Do not invent facts. "
        f"A lead is HOT if the need is real and urgent, there is a path to the decision maker, "
        f"and budget is not a clear blocker. An 'unknown' rating is a gap to follow up on, "
        f"not an automatic NURTURE, but several unknowns together should lean NURTURE.\n\n"
        f"BUDGET:\n{state.budget_assessment}\n\n"
        f"NEED AND URGENCY:\n{state.need_assessment}\n\n"
        f"DECISION AUTHORITY:\n{state.authority_assessment}\n\n"
        f"Reply STRICTLY in this JSON format (no other text):\n"
        f'{{"is_hot": true/false, "reason": "one sentence explanation"}}'
    )
    try:
        result = json.loads(response.content)
        is_hot = result["is_hot"]
        reason = result["reason"]
    except (json.JSONDecodeError, KeyError):
        is_hot = False
        reason = "Could not parse decision, defaulting to nurture."

    return {
        "is_hot_lead": is_hot,
        "decision_reason": reason,
        "messages": [f"[decide_lead_status] hot={is_hot}"],
    }

def hot_lead_action_plan(state: SalesLeadState) -> dict:
    response = llm.invoke(
        f"You are a sales coach. This lead is HOT. Write a short action plan "
        f"for the salesperson with: next 48 hours, questions to ask to close the gaps, "
        f"how to reach the decision maker, and one risk to watch. "
        f"Be practical and honest. No pressure tactics. Do not invent product benefits.\n\n"
        f"Why hot: {state.decision_reason}\n\n"
        f"BUDGET:\n{state.budget_assessment}\n\n"
        f"NEED:\n{state.need_assessment}\n\n"
        f"AUTHORITY:\n{state.authority_assessment}"
    )
    return {
        "final_plan": f"HOT LEAD ACTION PLAN\n{'='*45}\n{response.content}",
        "messages": ["[hot_lead_action_plan] Generated"],
    }

def nurture_lead_plan(state: SalesLeadState) -> dict:
    response = llm.invoke(
        f"You are a sales coach. This lead is not ready yet and should be nurtured. "
        f"Write a short plan with: why we are not pushing now, a 30-60-90 day follow-up "
        f"schedule, the signal that would turn this lead hot, and one helpful low-pressure "
        f"touchpoint. Respect the prospect's time. No pressure tactics.\n\n"
        f"Why nurture: {state.decision_reason}\n\n"
        f"BUDGET:\n{state.budget_assessment}\n\n"
        f"NEED:\n{state.need_assessment}\n\n"
        f"AUTHORITY:\n{state.authority_assessment}"
    )
    return {
        "final_plan": f"NURTURE LEAD PLAN\n{'='*45}\n{response.content}",
        "messages": ["[nurture_lead_plan] Generated"],
    }

def route_after_decision(state: SalesLeadState) -> str:
    if state.is_hot_lead:
        return "Hot"
    else:
        return "Nurture"

graph = StateGraph(SalesLeadState)

graph.add_node("summarize_notes", summarize_notes)
graph.add_node("assess_budget_fit", assess_budget_fit)
graph.add_node("assess_need_and_urgency", assess_need_and_urgency)
graph.add_node("assess_decision_authority", assess_decision_authority)
graph.add_node("decide_lead_status", decide_lead_status)
graph.add_node("hot_lead_action_plan", hot_lead_action_plan)
graph.add_node("nurture_lead_plan", nurture_lead_plan)


graph.add_edge(START, "summarize_notes")

graph.add_edge("summarize_notes", "assess_budget_fit")
graph.add_edge("summarize_notes", "assess_need_and_urgency")
graph.add_edge("summarize_notes", "assess_decision_authority")
graph.add_edge("assess_decision_authority", "decide_lead_status")

graph.add_edge("assess_budget_fit", "decide_lead_status")
graph.add_edge("assess_need_and_urgency", "decide_lead_status")
graph.add_edge("assess_decision_authority", "decide_lead_status")

graph.add_conditional_edges(
    "decide_lead_status",
    route_after_decision,
    {
        "Hot": "hot_lead_action_plan",
        "Nurture": "nurture_lead_plan",
    }
)

graph.add_edge("hot_lead_action_plan", END)
graph.add_edge("nurture_lead_plan", END)

app = graph.compile()

def run_lead_check(note: str):
    print("=" * 55)
    print("  SALES LEAD QUALIFIER")
    print(f"  Your Sales note: \"{note}\"")
    print("=" * 55)

    result = app.invoke({
        "sales_person_note": note,
        "messages": [],
    })

    print("\n" + "=" * 55)
    print("  LEAD QUALIFICATION RESULTS")
    print("=" * 55)
    print(f"\n  Verdict: {'HOT' if result['is_hot_lead'] else 'NURTURE'}")
    print(f"  Reason:  {result['decision_reason']}")
    print(f"\n{result['final_plan']}")

    print("  MESSAGE LOG")
    for msg in result["messages"]:
        print(f"  {msg}")

    return result


if __name__ == "__main__":
    print("\n" + "=" * 55)
    print("SALES LEAD QUALIFIER")
    print("=" * 55)
    print("\n  Write your notes from the first conversation with a prospect.")
    print("  I'll decide if the lead is HOT or should be NURTURED, and suggest an action plan.\n")
    print("  Type 'quit' to exit.\n")

    while True:
        note = input("  Enter the sales lead details: > ").strip()

        if note.lower() in ("quit", "exit", "q"):
            print("\n  Good luck with your sales calls. Goodbye!\n")
            break

        if not note:
            continue

        run_lead_check(note)
        print("\n")