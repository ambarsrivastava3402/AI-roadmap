messages = [
    {"role": "user", "content": "what is RAG"},
    {"role": "assistant", "content": "RAG stands for.."},
    {"role": "user", "content": "what is MCP"},
    {"role": "user", "content": "MCP stands for"},
    {"role": "user", "content": "MCP stands for"},
    {"role": "user", "content": "what is sRGB"},
]


for m in messages:
    print(f"[{m['role']}] {m['content']}")
