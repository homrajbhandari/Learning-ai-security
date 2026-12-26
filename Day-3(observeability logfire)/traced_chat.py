"""GlassBox: trace every Groq call with Logfire."""
import os
import time

import logfire
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
logfire.configure(send_to_logfire="if-token-present", service_name="glassbox")

client = OpenAI(api_key=os.environ["GROQ_API_KEY"],
                base_url=os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1"))
logfire.instrument_openai(client)
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


def ask(prompt: str) -> str:
    with logfire.span("llm_call", model=MODEL, prompt=prompt) as span:
        start = time.perf_counter()
        res = client.chat.completions.create(
            model=MODEL, messages=[{"role": "user", "content": prompt}])
        answer = res.choices[0].message.content
        span.set_attribute("response", answer)
        span.set_attribute("latency_s", round(time.perf_counter() - start, 3))
        span.set_attribute("prompt_tokens", res.usage.prompt_tokens)
        span.set_attribute("completion_tokens", res.usage.completion_tokens)
    return answer


if __name__ == "__main__":
    print(ask("Explain a TCP handshake in two sentences."))
