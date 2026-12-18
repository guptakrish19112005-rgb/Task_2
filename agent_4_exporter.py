import os
import re
from docx import Document
from state import BlogState

def agent_4_exporter(state: BlogState) -> dict:
    print("--- [Agent 4] Saving to .docx and .txt ---")
    content = state["reviewed_content"]
    
    safe_name = re.sub(r'[^a-zA-Z0-9]+', '_', state["topic"]).strip("_") or "final_blog"
    os.makedirs("outputs", exist_ok=True)
    
    txt_filename = f"outputs/{safe_name}.txt"
    docx_filename = f"outputs/{safe_name}.docx"
    
    with open(txt_filename, "w", encoding="utf-8") as f:
        f.write(content)
        
    doc = Document()
    for line in content.split("\n"):
        if line.strip():
            if line.startswith("# "):
                doc.add_heading(line.replace("# ", ""), level=1)
            elif line.startswith("## ") or line.startswith("### "):
                doc.add_heading(line.lstrip("# "), level=2)
            else:
                doc.add_paragraph(line)
    doc.save(docx_filename)
    
    return {"file_status": f"Successfully saved to '{txt_filename}' and '{docx_filename}'"}
