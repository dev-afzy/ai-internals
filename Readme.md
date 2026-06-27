# ai-internals

A from-scratch journey into how LLM systems actually work — built to
**understand**, not just to ship.

Every line of code here is typed by hand and can be defended under
questioning. If I can't rebuild a piece from a blank file and explain every
decision, it isn't done — no matter whether it runs.

---

## Why this repo exists

I can already orchestrate AI tools to build large systems fast. This repo is
the opposite discipline: going *below* the application layer to genuinely
understand the primitives — tokens, embeddings, retrieval, evaluation, agent
loops — by building each one myself with no framework hiding the mechanism.

The goal is engineering judgment, the kind that survives "okay, now build it
in front of me." Speed is not a metric here. Depth is.

---

## The contract

1. **I type every line.** I may use an AI assistant to *explain* a concept or
   *review* a design — never to write code I haven't understood.
2. **No pasting code I can't explain.** If I can't articulate why a line is
   there, it doesn't go in.
3. **"It ran" is not "I understand it."** A rung is only done when I can
   rebuild it from scratch and defend every decision cold.
4. **No clock.** Mastery over speed. If one concept takes a month, it takes a
   month.

---

## Structure

```
ai-internals/
├── LEARNING_LOG.md        # The real record: progress, friction, open questions
├── rung-0-raw-model/      # Talking to a model with zero framework
├── rung-1-rag-from-scratch/   # RAG with numpy, cosine by hand, retrieval eval
├── rung-2-evals/          # Evals as a discipline: golden sets, metrics, judging the judge
├── rung-3-agent-loop/     # The agent loop by hand: tool dispatch, stop conditions
└── rung-4-at-scale/       # Cost, latency, rate limits, failure modes
```

Each rung exposes a failure mode that the next one addresses. The order is the
lesson.

### The rungs

| Rung | Focus | The question it answers |
|------|-------|--------------------------|
| 0 | Raw model primitive | What is the model actually doing — tokens, sampling, why structured output breaks? |
| 1 | RAG from scratch | Why does retrieval fail, and how would I even tell? |
| 2 | Evaluation | How do I *know* an AI system is good, not just feel that it is? |
| 3 | Agents | What is an agent really, once you remove the framework? |
| 4 | Scale | What breaks at 10,000 users, and what does it cost? |

---

## The friction is the point

The most valuable thing in this repo isn't the code — it's
[`LEARNING_LOG.md`](./LEARNING_LOG.md), where every point of confusion gets
written down in my own words before it gets resolved. The struggle to
articulate a misunderstanding *is* the learning.

---

## Setup

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env           # add API keys here — never commit .env
```

> **`.env` is gitignored and stays that way.** API keys never enter version
> control. This habit starts at commit one.

---

## Language

Python — chosen because the path to real depth (numpy, embeddings, model
internals) runs through it, and because working slightly outside my comfort
zone forces understanding instead of autopilot.