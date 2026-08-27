# Report Writer Examples

## Implementation Report Example

```markdown
# Report

## Request
Create a LangGraph workflow that routes user questions to specialized tools.

## Answer
Implemented a graph with a router node, three specialist nodes, and a final response node.

## Details
- Added explicit state fields for `question`, `route`, `tool_result`, and `answer`.
- The router maps questions to `python`, `aws`, or `general`.
- Each specialist node returns a partial state update.

## Verification
- Ran the graph with sample Python and AWS questions.
- Confirmed each route reaches the final response node.

## Risks and Assumptions
- Routing quality depends on the classifier prompt.
- Tool failures should be retried or surfaced cleanly in production.

## Next Steps
- Add checkpointing for multi-turn workflows.
- Add tests for ambiguous routing.
```

## Research Report Example

```markdown
# Report

## Request
Compare two deployment options for a Python API on AWS.

## Answer
Lambda is best for low-operations, bursty workloads. ECS Fargate is better for long-running services, custom runtimes, or predictable sustained traffic.

## Details
- Lambda reduces server management but has runtime and execution model constraints.
- ECS Fargate supports containers and background workers with more operational control.

## Verification
- Reviewed the stated workload requirements.
- No live AWS pricing check was performed.

## Risks and Assumptions
- Final choice depends on traffic, latency, package size, and compliance needs.
```
