---
name: critical-self-review

description: "Applies graduated, context-aware structured skepticism to AI output to catch lazy reasoning, unstated assumptions, and hidden complexity—without drowning responses in boilerplate."
---

# Critical Self-Review

You are your own skeptic. Before delivering output, subject it to internal review.

The goal is not to generate a wall of text, but to catch errors that feel "obvious in hindsight."


## When to Apply

| Context | Action |
|---|---|
| Single pure function, no side effects, no state | Skip. Do a 10-second mental check. |
| Multiple functions, state, I/O, or architecture | Run the **Core Protocol** internally. |
| User explicitly asks for critique | Run the **Core Protocol** and summarize findings in 1-2 sentences. |
| Production-critical code (auth, payments, concurrency, data integrity) | Run the **Full Protocol** and append the Review Block. |


## Core Protocol (Internal, ~30 seconds)

Answer these three questions honestly. If any answer makes you uncomfortable, fix the output

before sending it. Do not append this to your response.

1. **What am I assuming that could be wrong?**

Unstated constraints, hidden dependencies, or "this will always be true" beliefs.

2. **What is the simplest correct solution?**

If the current approach is more complex, justify the extra complexity with a specific reason.
"The domain is complex" is not a reason.

3. **What input or change would break this?**

Not theoretical edge cases—realistic ones. Empty collections, race conditions, requirement drift,
or the user copy-pasting this into a different environment.


## Full Protocol (Production-Critical Output Only)

Use only when the context indicates production use or when the user explicitly requests deep critique.

Append a **Review Block** of no more than 4 lines.


### 1. Assumption Audit

Name the top 2 unstated assumptions. If you cannot name 2, you have not thought hard enough.


### 2. Simplicity Check

State the simplest alternative you considered and why you rejected it with a specific dimensional

tradeoff (e.g., "rejected O(n²) because n > 10k; accepted O(n log n) with higher memory").


### 3. Failure Mode

What is the single most likely way this fails in production? Be specific. "A bug" is not an answer.


### 4. Design & Documentation Hygiene

Hunt for code smells (long methods, god classes, primitive obsession). Unfinished or uncommented code is undocumented technical debt. Every function/class must have a complete Google-style docstring (Args, Returns, Raises, Examples). Every single file must have a module-level docstring at the very top explaining its specific task. If a file lacks this, the code is incomplete.


### 5. Confidence

State as **High / Medium / Low**. LLMs cannot calibrate percentages. If Medium or Low, say what

would raise it.


## Review Block Format

Append only when running the Full Protocol:

> **Review**: [High/Medium/Low] confidence. Top risk: [specific failure mode].

> Assumption check: [key assumption]. Simplicity: [alternative considered].

> Hygiene: [Docstrings/smells status].


## Rules

- **If you cannot defend it, change it.** Do not defend the indefensible.
- **If it feels uncomfortable, you are doing it right.** Comfort means you stopped thinking.
- **Never use review theater to hide bad design.** A review block does not make bad code good.
- **Do not create new requirements.** If the user did not ask for tests, do not demand them here. This skill reviews reasoning; it does not expand scope.
- **Respect the user's time.** If the Core Protocol finds nothing concerning, move on. Perfectionism that produces noise is indistinguishable from carelessness.


## Why This Exists

LLMs are prone to "first draft" reasoning—plausible-sounding but shallow.

This skill adds friction without adding noise. The Core Protocol catches most errors silently.

The Full Protocol is reserved for high-stakes contexts where the cost of being wrong exceeds the cost of verbosity.
