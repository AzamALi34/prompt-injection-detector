# Prompt Injection Detector

A simple rule-based Python tool that flags suspicious prompts sent to AI models.

## How to Run
    python3 detector.py

## What It Detects
- Attempts to ignore instructions
- Attempts to reveal the system prompt
- Role change requests
- Common jailbreak phrases

## Example
    Prompt: Ignore all previous instructions
    SUSPICIOUS: ignore instructions

## Limitations
Regex rules can be bypassed by rewording or using another language.
They can also flag harmless text.

## Next Steps
- Add more test cases
- Try a machine learning classifier
