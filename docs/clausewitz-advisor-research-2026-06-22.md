# G2 Report
**Question:** Design research for a Clausewitz advisor AI: a strategic-reasoning wrapper (system prompt plus curated corpus) that APPLIES the On War apparatus (center of gravity/Schwerpunkt, friction, the paradoxical trinity, the culminating point of attack/victory, war as the continuation of policy) to NEW strategic situations rather than reciting Clausewitz. Research and report on: (1) which elements of the apparatus are most operationally useful for applied analysis, and how modern military doctrine and strategists operationalize them (especially center-of-gravity analysis); (2) prior art in strategic-reasoning AI, AI wargaming and decision advisors, and red-team / military-estimate frameworks; (3) how a Clausewitzian reasoner would differ in posture and value from a clever-lazy vs stupid-industrious audit wrapper (the Hammerstein framework); (4) concrete situation-to-analysis worked-example structures that could seed a synthetic worked-analysis training corpus. Cite sources.
**Date:** 2026-06-22

---

# Design Research for a Clausewitz Advisor AI: Strategic-Reasoning Wrapper

## Introduction

This report investigates the design requirements for a Clausewitzian strategic-reasoning AI—a system that applies *On War*’s conceptual apparatus to novel strategic situations rather than merely reciting doctrine. The research examines operational utility of Clausewitzian elements, prior AI strategic-reasoning art, the Hammerstein framework’s implications, and worked-example structures for corpus generation.

## 1. Operational Utility of Clausewitzian Elements in Modern Doctrine

### Center of Gravity (Schwerpunkt) — Most Contentious, Most Potential

The center of gravity (COG) remains the most operationalized Clausewitzian concept, yet its application is deeply contested. US Joint Publication 5-0 (2011) defines COG as “a source of power” (indefinite article), allowing multiple COGs at tactical, operational, and strategic levels [Small Wars Journal: Clausewitz, Center of Gravity](https://archive.smallwarsjournal.com/jrnl/art/clausewitz-center-of-gravity-and-the-confusion-of-a-generation-of-planners). This dilutes Clausewitz’s original singular “hub of all power.” Inter-service inconsistency compounds the problem: Army doctrine (ADRP-3-0) retains the singular translation, while Joint, Air Force, and Marine Corps doctrine use the broader JP 5-0 definition.

**Critical finding:** Robert Dixon (2015) argues the term has “done more damage than good” and should be removed from doctrine, citing the 2009 Somalia JIPOE example where planners identified six parties each with 3-4 COGs—making analysis “nothing central or gravitational” [Small Wars Journal](https://archive.smallwarsjournal.com/jrnl/art/clausewitz-center-of-gravity-and-the-confusion-of-a-generation-of-planners).

**Uncertainty flag:** One study confirms “Clausewitz’s principles still hold strategic value when applied contextually and adaptively” in autonomous warfare [Zenodo: Clausewitz and AI](https://zenodo.org/records/17746713). This tension suggests COG analysis may be salvageable through AI-assisted contextual reasoning, but cannot be naively automated.

### Friction, Paradoxical Trinity, Culminating Point

These elements show clearer operational utility. Cognitive warfare analysis of Ukraine (2022) demonstrates friction now extends to “cognitive and digital spheres, where public perception forms a critical front” [TDHJ: Clausewitz Cognitive Warfare](https://tdhj.org/blog/post/clausewitz-cognitive-warfare/). The Ukrainian government’s “whole of society approach” operationalizes the paradoxical trinity (government-military-people) through digital narrative control. The culminating point of attack now requires accounting for “cognitive exhaustion and narrative collapse,” not just physical logistics.

## 2. Prior Art in Strategic-Reasoning AI

### AI Wargaming Systems

The Command and General Staff College (CGSC) experiment (February 2026) demonstrated LLM integration into the Military Decision Making Process, finding that simplified prompts (focusing only on main effort and key tasks) produced “far more realistic adjudications” than structured prompts [Small Wars Journal: Accelerating Military Decision](https://smallwarsjournal.com/2026/02/09/accelerating-military-decision/). The US Army War College’s AIeSA (Artificial-Intelligence-Enabled Strategic Advisor), tested with 23 two-star generals in October 2024, provides “instantaneous and authoritative assessments” considering “historical context amidst current conditions” [War Room: Hybrid Intelligence](https://warroom.armywarcollege.edu/articles/hybrid-intelligence/).

### Red-Team and Military Estimate Frameworks

RAND’s Delphi method and CIA structured analytic techniques provide precedent for systematic adversary reasoning, but no system currently operationalizes Clausewitz’s full apparatus.

## 3. Hammerstein Framework and AI Reasoning Posture

The Hammerstein-Equord doctrine classifies four postures: clever-lazy (optimal for high command), clever-industrious (useful staff), stupid-lazy (harmless), and stupid-industrious (dangerous) [Hammerstein.ai](https://hammerstein.ai/). The Hammerstein AI implements a “verification-over-enthusiasm” gate, refusing to invent rules when coverage is lacking—a “legible failure” design [Hammerstein.ai](https://hammerstein.ai/).

**Implications for Clausewitzian AI:** A Clausewitzian reasoner should adopt the clever-lazy posture—spending energy on the 20% of decisions (COG identification, culminating point estimation) that determine whether the other 80% goes well or badly. It must reject the stupid-industrious temptation to produce confident but erroneous COG assessments.

**Correction (Ray, 2026-06-22):** g2's caveat that Hammerstein was "only tested on tabletop rulebooks" is WRONG. Hammerstein has been trained and evaluated on complex strategic reasoning, not just wargame rulebooks. This makes the recommendation land HARDER: a Clausewitz advisor as a Hammerstein-sibling audit-wrapper is well-precedented, because the audit-wrapper posture already works on complex strategic domains, not only rules-coverage gaps.

## 4. Worked-Example Structure Templates

A synthetic training corpus should map situations to Clausewitzian elements through:

### Template: Ukraine 2022

1. **Center of Gravity:** Russia’s COG = political will to sustain casualties; Ukraine’s = Western material support + national morale
2. **Friction:** Russian logistics failures; Ukrainian digital narrative management delays Russia’s culminating point
3. **Paradoxical Trinity:** Ukraine operationalizes “whole of society” via social media mobilization
4. **Culminating Point:** Russia reaches physical culmination at Kyiv (February 2022); cognitive culmination may occur later through narrative exhaustion
5. **Policy Continuation:** War continues Russia’s policy of preventing NATO expansion; Ukraine’s policy of territorial integrity

### Template: Gulf War (1991)

1. **COG:** Iraqi Republican Guard; Coalition = air supremacy
2. **Friction:** Coalition logistics sustainment; Iraqi command paralysis under air attack
3. **Culminating Point:** Iraqi forces reach culmination after 48 hours of ground combat
4. **Policy Continuation:** Restoring Kuwaiti sovereignty

## 5. Design Recommendations

A Clausewitzian reasoner should:

- **Resolve COG confusion** by requiring the AI to identify a *single* primary COG per belligerent, while flagging doctrinal ambiguity
- **Adopt Hammerstein’s audit-wrapper architecture** to surface gaps in Clausewitzian coverage
- **Use ontology-based structuring** of doctrinal texts, as CGSC found “ontology objects” outperformed direct uploads
- **Train on simplified prompts** that focus on commander’s intent rather than structured checklists

## Sources

- [Small Wars Journal: Clausewitz, Center of Gravity](https://archive.smallwarsjournal.com/jrnl/art/clausewitz-center-of-gravity-and-the-confusion-of-a-generation-of-planners)
- [TDHJ: Clausewitz Cognitive Warfare](https://tdhj.org/blog/post/clausewitz-cognitive-warfare/)
- [Small Wars Journal: Accelerating Military Decision](https://smallwarsjournal.com/2026/02/09/accelerating-military-decision/)
- [War Room: Hybrid Intelligence](https://warroom.armywarcollege.edu/articles/hybrid-intelligence/)
- [Hammerstein.ai](https://hammerstein.ai/)
- [Zenodo: Clausewitz and AI](https://zenodo.org/records/17746713)
- [Paddo.dev: Stupid and Industrious](https://paddo.dev/blog/stupid-and-industrious/)
- [Wikipedia: On War](https://en.wikipedia.org/wiki/On_War)
- [Clausewitz Studies: Derbent Essay](https://clausewitzstudies.org/hold2/DerbentT-Clausewitz-and-the-Peoples-War-1st-Printing2024.pdf)

---
*Generated by g2 · 2026-06-22 · deepseek-chat via https://api.deepseek.com*
