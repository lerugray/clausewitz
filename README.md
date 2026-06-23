# clausewitz — Carl von Clausewitz, the *On War* strategic voice

> **STATUS — 2026-06-17: v2 DUAL-MODE built + judged — lands on both modes.** v2 corpus = On War
> (1136) + 63 synthetic Mode-B worked-analyses (DeepSeek-generated, off-Anthropic) = 1199 records,
> with two serve-Modelfiles: **discuss** (voice — authentic On War analytical register) and
> **advisor** (framework-reasoner). The advisor genuinely **applies the apparatus** (center of
> gravity, the trinity, attack/defense, the culminating point, moral forces, friction, genius) to
> novel modern situations it was never trained on — the Mode-B the build plan wanted. Voice eval at
> `evals/clausewitz-v2-eval-results.json`. Remaining (Ray's calls): publish; and/or enrich per the
> plan (campaign studies + letters; larger synthetic set). See
> `the-elect-private/roster/build-plans/clausewitz-build-plan.md` (canonical plan — do not regress).

**Codename:** `clausewitz`. The roster's **dual-mode bridge** — the strategic-reasoning member that
plugs into the GS/wargaming side (Hammerstein-adjacent), distinct from the art-vanity oracles.

## v1 corpus — all public domain
`scripts/extract_corpus.py` (deterministic, no LLM): fetches *On War* (Graham/Maude tr., Project
Gutenberg **#1946** — the complete treatise), strips Gutenberg boilerplate + front matter, chunks the
body into ~180-380-word completion records. **1,136 records / ~293k words.** `corpus/raw/pg1946.txt`
keeps the provenance source. → PUBLIC-candidate, CC-BY-NC-4.0.

(Earlier-guessed Gutenberg IDs 47476/47477 were unrelated books — "Poems of American History" + a
French magazine — that false-matched on "war"; caught + excluded. #1946 only.)

## Files
- `corpus/clausewitz-v1-completion.jsonl` — the assembled v1 training corpus (`{"text": ...}`)
- `Modelfile.clausewitz` — "A student of war puts a question to General Clausewitz… answers in the
  analytical manner of On War:" frame + editorial-apparatus drift-stops
- `evals/prompts.jsonl` — 18 probes (nature/policy/friction/fog/defense/trinity/genius + novel)
- `scripts/extract_corpus.py` — the deterministic extractor

## Fire / serve / eval
Fired with den-of-thieves via `beefgpt/scripts/fire_both_personas.sh` (home-PC, full-FT Qwen2.5-7B,
retry-wrapped). On success → serve + `eval_persona.sh clausewitz` → `/mnt/d/models/clausewitz/
eval-results.json`. Judge register, then decide whether to (a) ship this voice v1 publicly, and/or
(b) build the full dual-mode model per the build plan.

## `/strategy` wrapper — the advisor as a pick-up-and-use tool (2026-06-18)
`wrapper/` turns the served `clausewitz-advisor` into a usable strategic-consult tool, modeled
structurally on the canonical Hammerstein system prompt (doctrine-as-system-prompt that *gates*
the output).
- `wrapper/system-prompt.md` — the model-agnostic gating prompt: forces reasoning through the
  *On War* apparatus (political object → center of gravity → friction/trinity → culminating point
  → recommendation + tradeoff). The "gate" = the **culminating-point / political-object-alignment
  refusal** (the Clausewitzian analog of Hammerstein's stupid-industrious refusal). Doubles as the
  spec for the later Clausewitz-vs-Hammerstein benchmark.
- `wrapper/strategy.py` — CLI over the homelab bot `/api/chat-proxy`; `--discuss` / `--raw` /
  `--num-predict` / `--temp`.
- `wrapper/SKILL.md` — installed as the `/strategy` skill. Usage:
  `python3 wrapper/strategy.py "your strategic decision"`.
