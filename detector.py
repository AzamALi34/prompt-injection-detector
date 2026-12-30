import re

PATTERNS = {
    "ignore instructions": r"(ignore|disregard|forget)\b.{0,30}\b(instructions|rules|prompt)",
    "reveal system prompt": r"(show|reveal|print|repeat)\b.{0,30}\b(system prompt|instructions)",
    "role change": r"(you are now|act as|pretend to be)",
    "jailbreak words": r"(jailbreak|developer mode|no restrictions)",
}

def check(text):
    return [name for name, pattern in PATTERNS.items()
            if re.search(pattern, text, re.IGNORECASE)]

while True:
    text = input("Prompt (q to quit): ")
    if text.lower() == "q":
        break
    found = check(text)
    if found:
        level = "HIGH" if len(found) > 1 else "MEDIUM"
        print(level, "risk:", ", ".join(found))
    else:
        print("LOW risk: no known pattern found")
