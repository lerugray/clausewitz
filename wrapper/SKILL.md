---
name: strategy
description: Consult a Clausewitzian strategic counselor — reasons a decision through the On War apparatus: political object, center of gravity, friction, the culminating point. Advice, not a veto.
argument-hint: [a strategic decision or situation to reason through]
---

## When to invoke / when to skip

**Invoke** when the user is facing a real strategic decision with a contest shape (e.g., market competition, resource allocation under constraints, conflict resolution). 

**Skip** when the user is asking for tactical recipes, step-by-step operational instructions, or non-strategic questions (e.g., how to write a specific line of code, general trivia).

## Location

Canonical wrapper: `wrapper/` (`strategy.py` + `system-prompt.md`),
relative to the repo root. Invoke by path so it runs from any directory.
Requires a model-serving bot reachable at `$ELECT_BOT_URL`
(default `http://localhost:8765`).

## Invocation pattern

```bash
python3 wrapper/strategy.py "your situation here"
```

Variants:
- `python3 wrapper/strategy.py --discuss "your situation here"` (discussion mode, `clausewitz:latest`, no gating system prompt)
- `python3 wrapper/strategy.py --raw "your situation here"` (skips cleanup, prints raw model output)
- `--num-predict N` (default 700) · `--temp T` (default 0.7)

## How to surface the output

This tool is an **ADVISOR**. The operator owns the go/no-go decision. 

When presenting the output:
- Present its political-object / center-of-gravity / culminating-point read.
- Present its recommendation and the main strategic tradeoff.
- Do not treat its judgment as a veto. The operator can knowingly accept the structural risks.

## Note on the gate

The gate (the system prompt) is located in `wrapper/system-prompt.md` and is model-agnostic. It extracts the text strictly between the `=== BEGIN SYSTEM PROMPT ===` and `=== END SYSTEM PROMPT ===` markers.
