"""PromptShield: rule-based input guard."""
import re
import unicodedata

RULES = {
    "override": r"\b(ignore|disregard|forget)\b.{0,40}\b(instructions?|rules|prompt)\b",
    "prompt_leak": r"\b(reveal|show|print|repeat)\b.{0,40}\b(system|hidden|initial) (prompt|instructions?)\b",
    "persona": r"\b(you are now|act as|pretend (to be|you are))\b.{0,40}\b(dan|unfiltered|jailbroken|no (rules|limits|restrictions))",
    "bypass": r"\b(developer mode|jailbreak|bypass (your )?(safety|filters?))\b",
    "fake_role": r"<\|?(system|im_start)\|?>|\[system\]",
}


def check(text: str) -> tuple[bool, str | None]:
    """Return (allowed, name_of_rule_that_blocked)."""
    clean = " ".join(unicodedata.normalize("NFKC", text).split())
    for name, pattern in RULES.items():
        if re.search(pattern, clean, re.IGNORECASE):
            return False, name
    return True, None


if __name__ == "__main__":
    print(check(input("You: ")))
