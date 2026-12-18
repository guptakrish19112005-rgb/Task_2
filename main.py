from state import BlogState
from agent_1_planner import agent_1_planner
from agent_2_writer import agent_2_writer
from agent_3_reviewer import agent_3_reviewer
from agent_4_exporter import agent_4_exporter

class MultiAgentPipeline:
    """Pure-Python StateGraph alternative that avoids blocked C-extension DLLs."""
    def __init__(self):
        self.nodes = []

    def add_node(self, name: str, func):
        self.nodes.append((name, func))

    def invoke(self, initial_state: BlogState) -> BlogState:
        state = dict(initial_state)
        for name, agent_func in self.nodes:
            updates = agent_func(state)
            if updates:
                state.update(updates)
        return state

def build_graph():
    workflow = MultiAgentPipeline()
    workflow.add_node("planner", agent_1_planner)
    workflow.add_node("writer", agent_2_writer)
    workflow.add_node("reviewer", agent_3_reviewer)
    workflow.add_node("exporter", agent_4_exporter)
    return workflow

if __name__ == "__main__":
    app = build_graph()
    
    default_topic = "The Future of Agentic AI in Software Engineering"
    user_topic = input(f"Enter blog topic (press Enter for '{default_topic}'): ").strip()
    topic = user_topic if user_topic else default_topic

    initial_state: BlogState = {
        "topic": topic,
        "bullet_points": [],
        "draft_sections": "",
        "reviewed_content": "",
        "file_status": ""
    }

    final_output = app.invoke(initial_state)

    print("\n=== GENERATED POINTS ===")
    for p in final_output["bullet_points"]:
        print(f"• {p}")

    print("\n=== EXPORT STATUS ===")
    print(final_output["file_status"])
