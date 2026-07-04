"""
graph.py
---------
THIS IS THE CORE "AGENTIC AI" FILE.

We use LangGraph to build the agent as a WORKFLOW of steps (a graph of
"nodes"), where each node does one job and passes its output to the next
node via a shared "state" dictionary.

Workflow (matches the assignment spec):
  summarize -> extract_skills -> compare_skills -> generate_cover_letter
  -> generate_follow_up -> recommend_next_action -> build_checklist -> END

Beginner note: You can think of this like a factory assembly line.
Each station (node) receives the product-so-far (state), does its one
job, and passes the improved product to the next station.
"""

from typing import TypedDict, List
from langgraph.graph import StateGraph, END

from agent.llm import llm
from agent import prompts


# ---------- 1. Define the shared "state" that flows through the graph ----------

class AgentState(TypedDict):
    # Inputs (filled in before the graph runs)
    company_name: str
    job_title: str
    job_description: str
    status: str
    days_since_applied: int
    user_skills: List[str]

    # Outputs (filled in as the graph runs, step by step)
    summary: str
    required_skills: List[str]
    missing_skills: List[str]
    cover_letter: str
    follow_up_email: str
    next_action: str
    interview_checklist: List[str]


def _ask(prompt_text: str) -> str:
    """Small helper: sends a prompt string to the LLM and returns plain text."""
    response = llm.invoke(prompt_text)
    return response.content.strip()


def _parse_csv_list(text: str) -> List[str]:
    """Turns a comma-separated AI response into a clean Python list."""
    if not text or text.strip().lower() == "none":
        return []
    return [item.strip() for item in text.split(",") if item.strip()]


# ---------- 2. Define each node (one step of the agent) ----------

def node_summarize(state: AgentState) -> dict:
    prompt = prompts.SUMMARY_PROMPT.format(job_description=state["job_description"])
    return {"summary": _ask(prompt)}


def node_extract_skills(state: AgentState) -> dict:
    prompt = prompts.EXTRACT_SKILLS_PROMPT.format(job_description=state["job_description"])
    skills_text = _ask(prompt)
    return {"required_skills": _parse_csv_list(skills_text)}


def node_compare_skills(state: AgentState) -> dict:
    prompt = prompts.MISSING_SKILLS_PROMPT.format(
        required_skills=", ".join(state["required_skills"]) or "None",
        user_skills=", ".join(state["user_skills"]) or "None",
    )
    missing_text = _ask(prompt)
    return {"missing_skills": _parse_csv_list(missing_text)}


def node_generate_cover_letter(state: AgentState) -> dict:
    prompt = prompts.COVER_LETTER_PROMPT.format(
        tone="professional",
        user_skills=", ".join(state["user_skills"]) or "their current skills",
        required_skills=", ".join(state["required_skills"]) or "the job requirements",
        company_name=state["company_name"],
        job_title=state["job_title"],
        job_description=state["job_description"],
    )
    return {"cover_letter": _ask(prompt)}


def node_generate_follow_up(state: AgentState) -> dict:
    prompt = prompts.FOLLOW_UP_EMAIL_PROMPT.format(
        days_since_applied=state.get("days_since_applied", 5),
        job_title=state["job_title"],
        company_name=state["company_name"],
    )
    return {"follow_up_email": _ask(prompt)}


def node_recommend_next_action(state: AgentState) -> dict:
    prompt = prompts.NEXT_ACTION_PROMPT.format(
        days_since_applied=state.get("days_since_applied", 5),
        job_title=state["job_title"],
        company_name=state["company_name"],
        status=state["status"],
    )
    return {"next_action": _ask(prompt)}


def node_build_checklist(state: AgentState) -> dict:
    prompt = prompts.INTERVIEW_CHECKLIST_PROMPT.format(job_description=state["job_description"])
    checklist_text = _ask(prompt)
    return {"interview_checklist": _parse_csv_list(checklist_text)}


# ---------- 3. Wire the nodes together into a graph ----------

def build_agent_graph():
    graph = StateGraph(AgentState)

    graph.add_node("summarize", node_summarize)
    graph.add_node("extract_skills", node_extract_skills)
    graph.add_node("compare_skills", node_compare_skills)
    graph.add_node("generate_cover_letter", node_generate_cover_letter)
    graph.add_node("generate_follow_up", node_generate_follow_up)
    graph.add_node("recommend_next_action", node_recommend_next_action)
    graph.add_node("build_checklist", node_build_checklist)

    # Define the order the nodes run in (this IS the agent workflow)
    graph.set_entry_point("summarize")
    graph.add_edge("summarize", "extract_skills")
    graph.add_edge("extract_skills", "compare_skills")
    graph.add_edge("compare_skills", "generate_cover_letter")
    graph.add_edge("generate_cover_letter", "generate_follow_up")
    graph.add_edge("generate_follow_up", "recommend_next_action")
    graph.add_edge("recommend_next_action", "build_checklist")
    graph.add_edge("build_checklist", END)

    return graph.compile()


# Compile the graph once when the module loads, reuse it for every request
agent_app = build_agent_graph()


def run_full_analysis(company_name, job_title, job_description, status, days_since_applied, user_skills):
    """
    Runs the ENTIRE agent workflow from start to finish for one application.
    This is the function our FastAPI routes will call.
    """
    initial_state: AgentState = {
        "company_name": company_name,
        "job_title": job_title,
        "job_description": job_description,
        "status": status,
        "days_since_applied": days_since_applied,
        "user_skills": user_skills,
        "summary": "",
        "required_skills": [],
        "missing_skills": [],
        "cover_letter": "",
        "follow_up_email": "",
        "next_action": "",
        "interview_checklist": [],
    }
    final_state = agent_app.invoke(initial_state)
    return final_state
