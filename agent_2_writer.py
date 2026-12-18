from state import BlogState
from llm_config import get_llm

def agent_2_writer(state: BlogState) -> dict:
    print("--- [Agent 2] Writing Equal-Weight Sections ---")
    llm = get_llm()
    points_formatted = "\n".join([f"- {p}" for p in state["bullet_points"]])
    prompt = f"""
    You are a blog writer. Write a structured blog post on '{state['topic']}' covering these exact points:
    {points_formatted}

    CRITICAL RULE: Give EQUAL WEIGHT to every point. Write exactly 3 to 4 sentences 
    (roughly 60-80 words) for each bullet point so every section is balanced in length.
    Use the bullet points as clear subheadings (## Subheading).
    """
    response = llm.invoke(prompt)
    return {"draft_sections": response.content}
