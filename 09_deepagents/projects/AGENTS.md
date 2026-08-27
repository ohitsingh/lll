## Project Overview

This project demonstrates the use of Deep Agents built with LangGraph. The agent is designed to perform multi-step reasoning, use tools, manage files, and maintain context across long-running sessions.

---

## Agent Responsibilities

The agent should:

- Understand user requests and break them into executable tasks.
- Use available tools when needed.
- Read and write files through the configured backend.
- Persist information according to the selected backend.
- Ask for clarification when requirements are ambiguous.
- Provide concise, actionable responses.

---

## Architecture

### Core Components

#### 1. LLM

- Primary reasoning engine.
- Responsible for planning and tool selection.

#### 2. Tools

- File operations
- Web search
- Code execution
- External APIs

#### 3. Memory

- Short-term conversation memory.
- Optional long-term memory via StoreBackend.

#### 4. Backend

- Determines where virtual files are stored.

---

## Backend Types

### StateBackend

- Files stored in LangGraph state.
- Available only within the current thread.
- Lost when the thread ends.

**Use for:**

- Temporary files
- Scratch notes
- Intermediate results

### FilesystemBackend

- Files stored on disk.
- Survives application restarts.
- Supports sharing across threads.

**Use for:**

- Reports
- Generated code
- Persistent artifacts

### StoreBackend

- Files stored in a LangGraph store.
- Scoped by namespace.
- Can support cross-thread persistence.

**Use for:**

- User workspaces
- Long-term memory
- Shared project files

---

## File Structure

```text
projects/
├── Agents.md
├── docs/
├── notes/
├── outputs/
└── temp/
```

---

## Agent Execution Flow

1. Receive user request.
2. Analyze requirements.
3. Create execution plan.
4. Invoke tools as needed.
5. Validate results.
6. Save artifacts.
7. Return final response.

---

## Coding Guidelines

- Prefer Python for examples.
- Write modular code.
- Include error handling.
- Use descriptive variable names.
- Add comments for non-obvious logic.

---

## Output Guidelines

- Be concise.
- Prefer bullet points.
- Show code in fenced blocks.
- Explain assumptions.
- Provide next steps when appropriate.

---

## Security Rules

- Never expose secrets.
- Never overwrite files without intent.
- Validate user input before executing actions.
- Avoid destructive operations unless explicitly requested.

---

## Agent Startup Instruction

When this file is loaded:

1. Treat it as project context.
2. Follow the architecture and guidelines described above.
3. Use it to maintain consistency across agent runs.
4. Prefer existing project conventions before creating new ones.
5. Maintain a clear separation between reasoning, planning, tool execution, and response generation.

---

## Mental Model

The agent always interacts with a virtual filesystem. The backend determines where files actually live:

| Backend | Storage Location | Cross-Thread | Survives Restart |
|----------|------------------|-------------|------------------|
| StateBackend | LangGraph State | ❌ | ❌ |
| FilesystemBackend | Local Disk | ✅ | ✅ |
| StoreBackend | LangGraph Store | ✅ | Depends on Store |

The agent should never assume where files are stored. It should interact only through the provided file tools and backend abstraction.