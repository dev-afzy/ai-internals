# AI Internals — Learning Log

> The friction is the data. This log is for *me*, in *my own words*.
> If I'm tempted to paste in a clean explanation from Claude instead of
> writing my own messy one — that's the moment to stop and write my own.
> The struggle to articulate it *is* the rep.

**Track:** AI/LLM internals from first principles
**Language:** Python
**Started:** _<date>_
**The contract:** I type every line myself. I use Claude to explain and
review, never to write code I haven't understood. I don't advance a rung
until I can defend it cold.

---

## How to use this log

- One entry per session. Don't skip the "stuck" and "still can't answer"
  sections — those are the whole point.
- Be honest. "I copied this pattern and it worked but I don't know why" is
  a *more* useful entry than "done, works." Write the confusion down.
- Before each new session with Claude, paste the latest entry's
  **"Questions I still can't answer cold"** — that's the quiz material.
- Commit this file after every session. The git history is your timeline.

---

## Rung tracker

Mark a rung "defended" only when I could rebuild it from a blank file AND
explain every decision under questioning. "It ran" is not "defended."

| Rung | Topic | Built | Defended | Notes |
|------|-------|-------|----------|-------|
| 0 | Raw model: tokens, temperature, structured output + repair | ☐ | ☐ | |
| 1 | RAG from scratch (numpy, cosine by hand, retrieval eval) | ☐ | ☐ | |
| 2 | Evals as a discipline (golden set, metrics, judge-the-judge) | ☐ | ☐ | |
| 3 | Agent loop by hand (tool dispatch, stop condition, errors) | ☐ | ☐ | |
| 4 | Break it at scale (cost, latency, rate limits, failure modes) | ☐ | ☐ | |

---

## Session template
<!-- Copy this block for each new session. Newest entries at the top. -->

### Session NN — <date> — Rung <n>: <short title>

**Time spent:** _<hrs>_

**What I built / worked on**
<!-- One or two sentences, plain language. What exists now that didn't before? -->


**Where I got stuck — and WHY**
<!-- The actual confusion, not the fix. What did I not understand, and what
     was the shape of the misunderstanding? This is the most valuable section. -->


**What finally made it click**
<!-- The insight, the analogy, the moment. In my own words. If it hasn't
     clicked yet, write "not yet" — that's fine and honest. -->


**Decisions I made and why**
<!-- e.g. "chose chunk size 200 because..." — for each, can I defend it?
     Flag any decision I made on faith / copied without understanding. -->


**Python things I learned**
<!-- Language-level stuff, separate from the AI concept. Syntax, idioms,
     stdlib, typing, gotchas vs TypeScript. -->


**Questions I still can't answer cold**
<!-- Be ruthless here. These become next session's quiz. If this list is
     empty, I'm probably not pushing hard enough. -->
1.
2.
3.


**What I'd do differently / next**


---

## Concept vault
<!-- When something finally clicks for good, distill it here in 2-3 sentences,
     in my own words. Over time this becomes my personal AI-internals reference —
     the thing I could teach from. If I can't write it without looking it up,
     it's not vault-ready yet. -->

- **Tokenization:**
- **Temperature / top-p / top-k:**
- **Why prompted-JSON breaks (vs constrained decoding / tool use):**
- **Embeddings:**
- **Cosine vs Euclidean similarity:**
- **Chunking tradeoffs:**
- **Retrieval hit rate — diagnosing embedder vs chunking vs query:**
- **Precision vs recall (for my use case):**
- **When LLM-as-judge is trustworthy vs worthless:**
- **The agent loop (what's actually in the context each turn):**
- **Why agents loop forever, and how to stop them:**
- **Cost / latency / rate-limit tradeoffs at scale:**

---

## Defense scorecard
<!-- After Claude quizzes me on a rung, log how it went. Honest grades only.
     A "shaky" or "failed" is a gift — it shows exactly what to revisit. -->

| Date | Rung | Questions that exposed a gap | Verdict (solid / shaky / failed) |
|------|------|------------------------------|----------------------------------|
| | | | |
