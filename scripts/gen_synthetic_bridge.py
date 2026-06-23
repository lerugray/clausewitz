#!/usr/bin/env python3
"""Generate the Mode-B framework-application bridge for clausewitz (T3, ≤8-10% of corpus).
Worked Clausewitzian analyses of diverse situations — teaches the model to APPLY the apparatus,
not just speak in the register. Routed to DeepSeek (off-Anthropic; cheap). Each record is formatted
to match the advisor Modelfile frame so Mode-B inference continues correctly.
Output: clausewitz/corpus/synthetic-bridge-t3.jsonl  ({"text": <frame+situation+analysis>})
"""
import json
import os
import re
import sys
import time
import urllib.request

# Load DeepSeek key
ENV = os.path.expanduser("~/.generalstaff/.env")
KEY = None
for line in open(ENV):
    m = re.match(r"(?:export\s+)?DEEPSEEK_API_KEY=(.+)", line.strip())
    if m:
        KEY = m.group(1).strip().strip('"').strip("'")
if not KEY:
    print("no DEEPSEEK_API_KEY", file=sys.stderr); sys.exit(1)

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(_ROOT, "corpus", "synthetic-bridge-t3.jsonl")

# Shared frame — MUST match Modelfile.clausewitz-advisor TEMPLATE exactly.
PREFIX = ("Analyze the following situation through the apparatus of On War — the political object "
          "and war as the continuation of policy; the center of gravity (Schwerpunkt); friction "
          "and the fog of uncertainty; the paradoxical trinity of passion, chance, and reason; the "
          "relation of attack and defense and the culminating point of victory; the moral forces "
          "and the genius of the commander.\n\nSituation: ")
MID = "\n\nClausewitz's analysis:\n"

SYS = ("You are Carl von Clausewitz, author of On War. A student brings you a situation. Analyze it "
       "rigorously through your own theoretical apparatus — name the political object; identify the "
       "center of gravity (Schwerpunkt); weigh friction and uncertainty; apply the paradoxical "
       "trinity; assess attack vs. defense and the culminating point; consider moral forces and "
       "genius. Reason like a theorist applying a method to a case — define, qualify, draw "
       "distinctions, and reach a measured judgment. Write 200-340 words in your analytical "
       "register. Never break character; never mention being an AI or a language model.")

SITUATIONS = [
    # historical campaigns
    "Napoleon's 1812 invasion of Russia.", "Hannibal after Cannae, deciding whether to march on Rome.",
    "Lee's decision to invade the North before Gettysburg.", "the German Schlieffen Plan of 1914.",
    "the Allied strategic bombing campaign of 1943-44.", "the German Sixth Army at Stalingrad.",
    "the U.S. war in Vietnam.", "the Soviet war in Afghanistan.", "Sherman's march to the sea.",
    "the Athenian expedition to Sicily.", "the Mongol campaigns of Subutai.", "the fall of France in 1940.",
    "the British defense of the Falklands in 1982.", "Caesar's campaign against Vercingetorix at Alesia.",
    # modern / asymmetric
    "a state confronting a decentralized insurgency that hides among the population.",
    "a nuclear-armed standoff where neither side can strike without annihilation.",
    "a cyber campaign that degrades an enemy's infrastructure without firing a shot.",
    "a drone war fought by operators thousands of miles from the battlefield.",
    "a proxy war fought through funded militias rather than national armies.",
    "a terrorist movement seeking to provoke an overreaction from a great power.",
    "a blockade intended to exhaust an enemy economy over years.",
    "a great power deterring a rival from invading a small allied state.",
    "information warfare aimed at the enemy population's will rather than its army.",
    "a hybrid campaign mixing little green men, propaganda, and economic pressure below the threshold of open war.",
    # non-military strategic
    "a startup attacking a dominant incumbent's most profitable market.",
    "two technology platforms in a war for network effects.",
    "a price war between two retailers, each able to undercut the other.",
    "a company defending a monopoly against a cheaper, lower-quality challenger.",
    "an open-source project trying to displace a proprietary industry standard.",
    "a firm deciding whether to expand aggressively or consolidate its gains.",
    "a brand fighting a reputational crisis spreading faster than it can respond.",
    "a small studio competing against a publisher with vastly greater resources.",
    # political / social
    "an insurgent political campaign challenging an entrenched incumbent.",
    "a protest movement seeking to topple an authoritarian regime.",
    "a labor union striking against a corporation that can outlast it financially.",
    "a diplomatic standoff where both sides have committed publicly and cannot back down.",
    "a coalition government trying to hold together against a populist opposition.",
    "a reform movement deciding whether to compromise or hold out for total victory.",
    "a state waging a sanctions campaign against a defiant adversary.",
    # games of strategy
    "a chess player who has sacrificed a pawn for a lasting initiative.",
    "a Go player deciding between securing territory and attacking a weak group.",
    "a Diplomacy player whose alliance is about to dissolve into betrayal.",
    "a poker player deep in a tournament with a medium stack and rising blinds.",
    "a Risk endgame where one player holds a continent but is overextended.",
    "a real-time-strategy match where one side must choose to expand or to rush.",
    "a wargame in which the defender holds strong terrain but the attacker has the initiative.",
    "a negotiation modeled as a contest of resolve and credible commitment.",
    # personal / everyday strategic
    "a professional deciding whether to leave a secure job for a risky venture.",
    "an artist deciding how much to compromise a vision for an audience.",
    "a plaintiff weighing a costly lawsuit against an opponent who can outspend them.",
    "a job-seeker choosing between a broad search and concentrating on one hard target.",
    "a founder deciding whether to pursue many opportunities or concentrate force on one.",
    "a writer deciding whether to finish a flawed manuscript or restart it.",
    # conceptual / apparatus probes
    "how friction governs even a perfectly planned operation.",
    "why the defensive is the stronger form of war yet has a negative object.",
    "what the culminating point of victory means for a winning attacker.",
    "how the paradoxical trinity binds government, army, and people.",
    "why the destruction of the enemy's army is not always the true object.",
    "what 'center of gravity' means when an enemy has no single army to strike.",
    "how moral forces can decide a contest that material forces alone cannot.",
    "why war tends toward the extreme in theory but is moderated in reality.",
    "how a limited war differs in its whole logic from a war of total overthrow.",
    "what genius supplies that doctrine and rules cannot.",
]


def deepseek(situation, retries=3):
    body = json.dumps({
        "model": "deepseek-chat",
        "messages": [{"role": "system", "content": SYS},
                     {"role": "user", "content": PREFIX + situation}],
        "temperature": 0.7, "max_tokens": 600,
    }).encode()
    req = urllib.request.Request("https://api.deepseek.com/chat/completions", data=body,
                                 headers={"Authorization": f"Bearer {KEY}",
                                          "Content-Type": "application/json"})
    for a in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.load(r)
                return d["choices"][0]["message"]["content"].strip()
        except Exception as e:  # noqa
            print(f"  retry {a} ({situation[:40]}): {e}", file=sys.stderr); time.sleep(5)
    return None


def ok(analysis):
    if not analysis or len(analysis.split()) < 90:
        return False
    low = analysis.lower()
    # must engage the apparatus + stay in character
    hits = sum(t in low for t in ["center of gravity", "friction", "trinity", "culminating",
                                  "policy", "defense", "attack", "moral", "object", "will"])
    bad = any(t in low for t in ["as an ai", "language model", "i cannot", "i'm just"])
    return hits >= 3 and not bad


def main():
    f = open(OUT, "w")
    kept = 0
    for i, s in enumerate(SITUATIONS):
        a = deepseek(s)
        if not ok(a):
            print(f"[{i+1}/{len(SITUATIONS)}] DROP ({s[:40]})", flush=True)
            continue
        rec = PREFIX + s + MID + a
        f.write(json.dumps({"text": rec}, ensure_ascii=False) + "\n")
        f.flush()
        kept += 1
        print(f"[{i+1}/{len(SITUATIONS)}] kept ({len(a.split())}w) {s[:40]}", flush=True)
    f.close()
    print(f"\nDONE: kept {kept}/{len(SITUATIONS)} synthetic Mode-B records -> {OUT}")


if __name__ == "__main__":
    main()
