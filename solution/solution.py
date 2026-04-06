import os
import time
from pathlib import Path
from typing import Any, Callable

from dotenv import load_dotenv
from openai import OpenAI

# Load .env from project root so OPENAI_API_KEY is available via os.getenv.
load_dotenv(Path(__file__).resolve().parent.parent / ".env")
# ---------------------------------------------------------------------------
# Estimated costs per 1K OUTPUT tokens (USD) — update if pricing changes
# ---------------------------------------------------------------------------
COST_PER_1K_OUTPUT_TOKENS = {
    "gpt-4o": 0.010,
    "gpt-4o-mini": 0.0006,
}

OPENAI_MODEL = "gpt-4o"
OPENAI_MINI_MODEL = "gpt-4o-mini"


# ---------------------------------------------------------------------------
# Task 1 — Call GPT-4o
# ---------------------------------------------------------------------------
def call_openai(
    prompt: str,
    model: str = OPENAI_MODEL,
    temperature: float = 0.5,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    """Call OpenAI Chat Completions with GPT-4o and return text plus latency."""
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    start_time = time.perf_counter()
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )
    latency = max(time.perf_counter() - start_time, 1e-9)
    response_text = response.choices[0].message.content or ""
    return response_text, latency


# ---------------------------------------------------------------------------
# Task 2 — Call GPT-4o-mini
# ---------------------------------------------------------------------------
def call_openai_mini(
    prompt: str,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    response_text, latency_seconds = call_openai(
        prompt=prompt,
        model=OPENAI_MINI_MODEL,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )
    return response_text, latency_seconds


# ---------------------------------------------------------------------------
# Task 3 — Compare GPT-4o vs GPT-4o-mini
# ---------------------------------------------------------------------------
def compare_models(prompt: str) -> dict:
    gpt4o_response, gpt4o_latency = call_openai(prompt)
    mini_response, mini_latency = call_openai_mini(prompt)
    estimated_tokens = len(gpt4o_response.split()) / 0.75
    gpt4o_cost_estimate = estimated_tokens / 1000 * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]

    return {
        "gpt4o_response": gpt4o_response,
        "mini_response": mini_response,
        "gpt4o_latency": gpt4o_latency,
        "mini_latency": mini_latency,
        "gpt4o_cost_estimate": gpt4o_cost_estimate,
    }


# ---------------------------------------------------------------------------
# Task 4 — Streaming chatbot with conversation history
# ---------------------------------------------------------------------------
def streaming_chatbot() -> None:

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    history: list[dict[str, str]] = []

    while True:
        try:
            user_input = input("You: ").strip()
        except EOFError:
            break

        if user_input.lower() in {"quit", "exit"}:
            break

        messages = history + [{"role": "user", "content": user_input}]
        stream = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=messages,
            temperature=0.7,
            top_p=0.9,
            max_tokens=256,
            stream=True,
        )

        assistant_reply = []
        print("Assistant: ", end="", flush=True)
        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            if delta:
                assistant_reply.append(delta)
                print(delta, end="", flush=True)
        print()

        history.append({"role": "user", "content": user_input})
        history.append({"role": "assistant", "content": "".join(assistant_reply)})
        history = history[-3:]

def retry_with_backoff(
    fn: Callable,
    max_retries: int = 3,
    base_delay: float = 0.1,
) -> Any:
    last_exception = None
    

    for attempt in range(max_retries + 1):
        try:
            return fn()
        except Exception as e:
            last_exception = e
            if attempt < max_retries:
                delay = base_delay * (2 ** attempt)
                time.sleep(delay)
    
    raise last_exception


# ---------------------------------------------------------------------------
# Bonus Task B — Batch compare
# ---------------------------------------------------------------------------
def batch_compare(prompts: list[str]) -> list[dict]:
    results = []
    for prompt in prompts:
     
        result = compare_models(prompt)
        

        result["prompt"] = prompt
        results.append(result)
        
    return results


# ---------------------------------------------------------------------------
# Bonus Task C — Format comparison table
# ---------------------------------------------------------------------------
def format_comparison_table(results: list[dict]) -> str:

    header = f"{'Prompt':<40} | {'GPT-4o Response':<20} | {'Mini Response':<20} | {'4o Lat':<8} | {'Mini Lat':<8}"
    separator = "-" * len(header)
    lines = [header, separator]

    for res in results:
     
        p = (res['prompt'][:37] + "...") if len(res['prompt']) > 40 else res['prompt']
        r1 = (res['gpt4o_response'][:17] + "...") if len(res['gpt4o_response']) > 20 else res['gpt4o_response']
        r2 = (res['mini_response'][:17] + "...") if len(res['mini_response']) > 20 else res['mini_response']
        
      
        line = (f"{p:<40} | {r1:<20} | {r2:<20} | "
                f"{res['gpt4o_latency']:<8.2f} | {res['mini_latency']:<8.2f}")
        lines.append(line)
    
   
    return "\n".join(lines)


if __name__ == "__main__":
    test_prompt = "Explain the difference between temperature and top_p in one sentence."
    print("=== Comparing models ===")
    result = compare_models(test_prompt)
    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n=== Starting chatbot (type 'quit' to exit) ===")
    streaming_chatbot()
