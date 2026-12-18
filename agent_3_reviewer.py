from state import BlogState
from llm_config import get_llm

def agent_3_reviewer(state: BlogState) -> dict:
    print("--- [Agent 3] Reviewing & Polishing ---")
    llm = get_llm()
    prompt = f"""
    You are a senior editor. Review the following blog draft:
    
    {state['draft_sections']}

    Check for:
    1. Clarity, grammar, and engaging tone.
    2. Ensure all sections maintain equal length/weight.
    3. Add a catchy '# Title' at the top and a 2-sentence conclusion at the bottom.
    
    Return ONLY the final polished blog post.
    """
    response = llm.invoke(prompt)
    return {"reviewed_content": response.content}
