# Python Examples

## Debugging Example

User: `Fix this ValueError in my CSV loader.`

Agent approach:

1. Read the traceback and the CSV loading function.
2. Check expected columns and data types.
3. Add a clear validation path.
4. Run the loader or a focused test.
5. Report the root cause and fix.

Example answer:

```text
The loader was assuming every row had a non-empty `amount` value. I added validation before conversion so malformed rows now produce a clear error with the row number.
```

## Implementation Example

User: `Create a Python function that chunks text by token count.`

Agent approach:

```python
def chunk_text(text: str, chunk_size: int = 800, overlap: int = 80) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be non-negative and smaller than chunk_size")

    words = text.split()
    chunks: list[str] = []
    start = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append(" ".join(words[start:end]))
        start = end - overlap
        if start <= 0:
            start = end

    return chunks
```
