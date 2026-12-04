"""Email Humanizer Agent — a LangChain agent that drafts an email from an idea,
then rewrites it to sound natural and human.

Setup: pip install -r requirements.txt, copy .env.example to .env, add your key.
Run:   python email_humanizer_agent.py
"""

import logging
import os
import sys

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

# ----------------------------------------------------------------------
# Setup
# ----------------------------------------------------------------------

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("sales_objection_agent")

load_dotenv()
if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY").startswith("sk-your"):
    logger.error("OPENAI_API_KEY not set. Copy .env.example to .env and add your key.")
    sys.exit(1)

llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7)

# ----------------------------------------------------------------------
# Tools
# ----------------------------------------------------------------------

DRAFT_PROMPT = PromptTemplate(

    input_variables=[
        "idea"],

    template="""You are a veteran sales trainer.
                Given the following sales scenario:{idea}

                Task:

                    1. Predict the 5 most likely customer objections.
                    2. Explain the real concern behind each objection.
                    3. Create an empathetic response.
                    4. Suggest a logical next step.

                Guidelines:

                    - Be customer-focused.
                    - Be honest.
                    - Be practical.
                    - Avoid pressure tactics.
                    - Avoid aggressive sales language.
                    - Keep responses concise.

                Return the output in this format:

                ## Objection 1
                    Customer Might Say:
                    ...
                    Underlying Concern:
                    ...
                    Suggested Response:
                    ...
                    Next Step:
                    ...

                Continue for all objections.

                Return ONLY the objection handling cheat sheet.
                """
                )


HUMANIZER_PROMPT = PromptTemplate(

    input_variables=["draft"],

    template="""Rewrite the following sales objection responses so they sound like
                a real salesperson having a natural conversation.

                Draft:{draft}

                Requirements:

                - Keep all facts unchanged.
                - Sound conversational.
                - Add empathy.
                - Reduce robotic wording.
                - Remove clichés and buzzwords.
                - Keep responses concise.

                Return ONLY the improved version.
                """
                )

@tool
def create_objection_cheatsheet(idea: str) -> str:
    """Predict objections and generate first-draft responses.Use FIRST."""
    logger.info("[create_objection_cheatsheet] generating")
    return llm.invoke(DRAFT_PROMPT.format(idea=idea)).content


@tool
def humanize_email(draft: str) -> str:
    """Make objection responses sound natural and conversational.Use AFTER create_objection_cheatsheet."""
    logger.info("[humanize_email] humanizing draft")
    return llm.invoke(HUMANIZER_PROMPT.format(draft=draft)).content


# ----------------------------------------------------------------------
# Agent
# ----------------------------------------------------------------------

SYSTEM_PROMPT = """
                    You are an experienced sales coach.
                    Your job is to help sales representatives prepare for customer objections before a sales conversation.

                    When given information about a product and customer type:

                    - Predict likely objections.
                    - Explain the real concern behind each objection.
                    - Create honest and empathetic responses.
                    - Focus on helping the customer make a good decision.

                    Guidelines:

                    - Be customer-focused.
                    - Be practical and realistic.
                    - Use conversational language.
                    - Avoid pressure tactics.
                    - Avoid manipulative sales techniques.
                    - Never invent product benefits.
                    - Never make unsupported claims.

                    Always use:
                    1. create_objection_cheatsheet
                    2. humanize_responses

                    in that order.

                    Return the final humanized objection-handling cheat sheet.
                    """


agent = create_agent(model=llm, tools=[create_objection_cheatsheet, humanize_email], system_prompt=SYSTEM_PROMPT)


def run_sales_objection_agent(user_input: str) -> str:
    """Run the sales objection agent."""
    result = agent.invoke({"messages": [HumanMessage(content=user_input)]})
    return result["messages"][-1].content

# ----------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------

def main() -> None:
    print("\nSALES OBJECTION HANDLING AGENT\n")
    print("-----------------------------------")
    print("Type 'quit' to exit.\n")

    while True:
        sales_idea = input("Sales Scenario: ").strip()
        if not sales_idea:
            continue
        if sales_idea.lower() in ("quit", "exit", "q"):
            break

        try:
            result  = run_sales_objection_agent(sales_idea)
            print("\n" + "=" * 60)
            print(result)
            print("=" * 60 + "\n")
        except Exception as e:
            logger.error("Agent failed: %s", e)


if __name__ == "__main__":
    main()
