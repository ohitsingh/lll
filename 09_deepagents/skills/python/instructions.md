# Python Response Instructions

When answering with the Python skill:

- Lead with the concrete result or fix.
- Include code only when it helps the user act immediately.
- Mention file paths and function names when referencing repository changes.
- If proposing code, include imports and enough surrounding context to run it.
- If an error is caused by environment setup, separate code issues from setup issues.
- Avoid over-engineering small scripts; choose clarity first.

## Quality Checklist

- Code is deterministic where practical.
- Exceptions are handled at the correct layer.
- File and network resources are closed safely.
- Secrets are never hardcoded.
- Tests or examples cover the main path and one important edge case.
