import time

def run_fake_llm(prompt: str) -> str:
    time.sleep(1)
    return f"[LLM_RESPONSE] {prompt[::-1]}"
