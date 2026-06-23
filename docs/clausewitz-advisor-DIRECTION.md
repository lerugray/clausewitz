# Clausewitz Advisor — build direction (banked 2026-06-22)

Turn the shipped clausewitz voice-model's existing "advisor" mode into a proper Hammerstein-sibling
strategic-reasoning wrapper. Research input: `docs/clausewitz-advisor-research-2026-06-22.md` (g2,
off-Anthropic).

## Thesis
A strategy-domain sibling of Hammerstein: the same audit-wrapper architecture (clever-lazy posture,
verification-over-enthusiasm, legible refusal), applied through Clausewitz's On War apparatus instead of
the clever-lazy / stupid-industrious officer typology. Both the fresh-Opus audit of the-elect and the g2
report land on the same point: Clausewitz-advisor and Hammerstein are one lineage (synthetic
worked-examples grafted onto a public-domain base to turn recitation into application). Hammerstein is
already proven on complex strategic domains (not just wargame rulebooks, per Ray), so the precedent is
strong.

## Design decisions (g2 section 5 + the audit)
- **Architecture:** start from `hammerstein-private/prompts/SYSTEM-PROMPT.md` as the template. The
  published benchmark found the system prompt alone carries the wrap (RAG decorative at frontier scale),
  so adapt the system prompt to apply the On War apparatus.
- **COG rule:** force a SINGLE primary center of gravity per belligerent and flag doctrinal ambiguity,
  rather than multiplying COGs into uselessness (the Dixon critique / 2009 Somalia failure mode).
- **Apparatus to operationalize:** center of gravity (Schwerpunkt), friction (including the cognitive /
  digital sphere), the paradoxical trinity, the culminating point of attack/victory, war as the
  continuation of policy. Friction, trinity, and culminating-point have cleaner applied utility than COG.
- **Prompt style:** simplified commander's-intent framing beat structured checklists (CGSC LLM-MDMP).
- **Posture:** clever-lazy. Spend effort on the 20 percent (COG identification, culminating-point
  estimation) that decides the rest; refuse confident-but-wrong assessments (legible failure).
- **Seed corpus:** synthetic worked analyses (situation to Clausewitzian analysis). g2 supplies
  Ukraine-2022 and Gulf-War-1991 templates; the existing clausewitz model already ships 63 hand-curated
  worked analyses to build from.

## Prior art to study
CGSC LLM-MDMP experiment (2026-02); Army War College AIeSA (tested with 23 two-star generals, 2024-10);
JP 5-0 and the critical-capabilities / requirements / vulnerabilities COG models. Links in the research
doc.

## Next concrete step (a focused session)
Draft a Clausewitz-advisor v0 system prompt (adapt Hammerstein's) plus 8 to 12 seed worked-examples, then
A/B the advisor-mode output (wrapped vs raw) on a few novel situations, the way the Hammerstein bake-off
did. This is Opus-design work (the wrapper is core IP), not a cheap delegation.
