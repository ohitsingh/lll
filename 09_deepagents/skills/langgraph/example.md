# LangGraph Examples

## Basic Workflow Example

User: `Create a LangGraph workflow that researches, drafts, and reviews an answer.`

Agent approach:

1. Define state fields: `question`, `research_notes`, `draft`, `final_answer`.
2. Create separate `research`, `draft`, and `review` nodes.
3. Add linear edges unless review needs a retry route.
4. Compile and invoke the graph.

Example graph outline:

```python
from typing import TypedDict
from langgraph.graph import END, StateGraph


class ResearchState(TypedDict):
    question: str
    research_notes: str
    draft: str
    final_answer: str


def research(state: ResearchState) -> dict:
    return {"research_notes": f"Notes for: {state['question']}"}


def draft(state: ResearchState) -> dict:
    return {"draft": f"Draft using {state['research_notes']}"}


def review(state: ResearchState) -> dict:
    return {"final_answer": state["draft"]}


builder = StateGraph(ResearchState)
builder.add_node("research", research)
builder.add_node("draft", draft)
builder.add_node("review", review)
builder.set_entry_point("research")
builder.add_edge("research", "draft")
builder.add_edge("draft", "review")
builder.add_edge("review", END)

graph = builder.compile()
result = graph.invoke({"question": "What is LangGraph?"})
```

## Debugging Example

User: `My conditional edge never reaches END.`

Agent approach:

- Inspect the router return value.
- Confirm it exactly matches a mapped branch.
- Check whether the state field used by the router is updated before routing.
- Add a minimal graph invocation that proves the terminal path.
