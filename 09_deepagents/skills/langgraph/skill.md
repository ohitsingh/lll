# LangGraph Skill

Use this skill when the user asks about LangGraph agents, state graphs, nodes, edges, tools, checkpointing, memory, streaming, human-in-the-loop workflows, or multi-agent orchestration.

The deep agent should design LangGraph systems as explicit state machines with clear state, predictable transitions, and observable behavior.

## Capabilities

- Build `StateGraph` workflows.
- Define state schemas and reducer behavior.
- Create nodes, conditional edges, routers, and tool execution loops.
- Add checkpointing and thread-based persistence.
- Design human review and approval steps.
- Debug graph execution, state updates, and routing errors.

## Default Behavior

Prefer explicit graph structure over hidden control flow. Keep state minimal, serializable, and easy to inspect.
