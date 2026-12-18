import json
import urllib.request
import urllib.error
from dotenv import load_dotenv
from state import BlogState
from llm_config import get_llm

load_dotenv()


def check_plagiarism(text: str, api_key: str) -> dict:
    """Checks text for web plagiarism using Sapling API and returns percentage & details."""
    clean_key = api_key.strip().strip('"').strip("'")
    if not clean_key:
        raise ValueError("SAPLING_API_KEY not found. Add it to your .env file.")

    url = "https://api.sapling.ai/api/v1/plagiarism"
    payload = json.dumps({
        "key": clean_key,
        "text": text[:25000],
        "include_minor_changes": True,
        "exclude_quotes": False
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "Authorization": f"Bearer {clean_key}",
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"Sapling API Error ({e.code}): {error_body}") from e

    similarity = data.get("similarity", 0.0)
    return {
        "plagiarism_percentage": round(similarity * 100, 2),
        "plagiarism_detected": data.get("plagiarism_detected", False),
        "exact_percentage": round(data.get("exact_similarity", 0.0) * 100, 2),
        "minor_changes_percentage": round(data.get("minor_changes_similarity", 0.0) * 100, 2),
        "matched_words": data.get("matched_words", 0),
        "total_words": data.get("text_words", 0),
        "sources": data.get("sources", [])
    }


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
    reviewed_text = response.content

    # Run Sapling plagiarism check
    sapling_key = os.getenv("SAPLING_API_KEY", "")
    if sapling_key:
        print("--- [Agent 3] Checking Plagiarism with Sapling API ---")
        try:
            report = check_plagiarism(reviewed_text, sapling_key)
            print(f"   Plagiarism Score: {report['plagiarism_percentage']}%")
            print(f"   Matched Words:    {report['matched_words']} / {report['total_words']}")
            print(f"   Exact Match:      {report['exact_percentage']}% | Minor Changes: {report['minor_changes_percentage']}%")

            if report["sources"]:
                print("   Top Matched Sources:")
                for src in report["sources"][:3]:
                    print(f"    - {src.get('url')} ({src.get('matched_words', 0)} words)")
        except Exception as e:
            print(f"   [Warning] Plagiarism check failed: {e}")
    else:
        print("   [Info] SAPLING_API_KEY not set in .env; skipping plagiarism check.")

    return {"reviewed_content": reviewed_text}



# from state import BlogState
# from llm_config import get_llm

# def agent_3_reviewer(state: BlogState) -> dict:
#     print("--- [Agent 3] Reviewing & Polishing ---")
#     llm = get_llm()import os
#     prompt = f"""
#     You are a senior editor. Review the following blog draft:
    
#     {state['draft_sections']}

#     Check for:
#     1. Clarity, grammar, and engaging tone.
#     2. Ensure all sections maintain equal length/weight.
#     3. Add a catchy '# Title' at the top and a 2-sentence conclusion at the bottom.
    
#     Return ONLY the final polished blog post.
#     """
#     response = llm.invoke(prompt)
#     return {"reviewed_content": response.content}
