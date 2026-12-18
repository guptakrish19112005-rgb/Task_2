from state import BlogState
from llm_config import get_llm

def agent_1_planner(state: BlogState) -> dict:
    print("--- [Agent 1] Planning Topic & Points ---")
    llm = get_llm()
    prompt = f"""
    You are a content strategist. Given the blog topic: '{state['topic']}',
    generate exactly 5 key bullet points that the blog post must cover.
    Return ONLY the 5 points, one per line, without numbering or extra text.
    """
    response = llm.invoke(prompt)
    points = [line.strip("- ").strip() for line in response.content.strip().split("\n") if line.strip()]
    return {"bullet_points": points}
