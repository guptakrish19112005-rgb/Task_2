from typing import TypedDict, List

class BlogState(TypedDict):
    topic: str
    bullet_points: List[str]
    draft_sections: str
    reviewed_content: str
    file_status: str
