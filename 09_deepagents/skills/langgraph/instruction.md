# LangGraph Instructions

Follow these instructions when using the LangGraph skill:

1. Clarify the graph's purpose, inputs, outputs, and stopping condition.
2. Define the state schema before writing nodes.
3. Keep each node responsible for one meaningful action.
4. Use conditional edges for routing decisions instead of burying branching logic in large nodes.
5. Use checkpointing when conversations, long-running workflows, or recovery matter.
6. Treat tools as side-effect boundaries and validate tool outputs before updating state.
7. Make graph execution observable with useful logs, streamed events, or state inspection.
8. For agent loops, include a clear termination rule.
9. Avoid storing secrets, clients, or unserializable objects in graph state.
10. Test nodes independently before testing the compiled graph.
