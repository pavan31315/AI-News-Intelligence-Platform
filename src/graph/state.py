from typing import TypedDict


class NewsResearchState(TypedDict):
    question: str
    articles: list
    context: str
    answer: str
    error: str
