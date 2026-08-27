# LangGraph Response Instructions

When answering with the LangGraph skill:

- Describe the graph shape in plain language before showing code.
- Name the state fields and what each node reads or writes.
- Include the compile and invoke steps when giving runnable examples.
- Mention checkpointing requirements if persistence is relevant.
- Call out any tool side effects such as file writes, network calls, or database updates.

## Quality Checklist

- State schema is explicit.
- Nodes return partial state updates.
- Conditional routing returns valid node names or `END`.
- Long-running or conversational flows use stable thread identifiers.
- Tool errors are handled without corrupting state.
