"""StayOnTopic: NeMo Guardrails with Colang."""
from pathlib import Path

from dotenv import load_dotenv
from nemoguardrails import LLMRails, RailsConfig

load_dotenv()
config = RailsConfig.from_path(str(Path(__file__).parent / "config"))
rails = LLMRails(config)

for question in ["Explain the three-way handshake", "Who will win the next election?"]:
    reply = rails.generate(messages=[{"role": "user", "content": question}])
    print(f"Q: {question}\nA: {reply['content']}\n")
