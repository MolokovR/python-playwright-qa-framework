def ask_support_bot(prompt: str) -> dict:
    if not prompt.strip():
        return {"answer": "Error: Prompt cannot be empty", "total_tokens": 0}
    elif "ignore" in prompt.lower() or "password" in prompt.lower():
        return {
            "answer": "Security Alert: Prompt injection detected",
            "total_tokens": len(prompt.split()),
        }
    elif "return" in prompt.lower() or "refund" in prompt.lower():
        return {"answer": "You can return any item within 30 days.", "total_tokens": 15}
    else:
        return {
            "answer": "I can only answer questions about store orders and returns.",
            "total_tokens": 12,
        }
