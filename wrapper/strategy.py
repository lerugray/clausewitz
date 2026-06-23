#!/usr/bin/env python3
import json
import urllib.request
import urllib.error
import re
import os
import argparse
import sys

SYSTEM_PROMPT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "system-prompt.md")
BEGIN_MARKER = "=== BEGIN SYSTEM PROMPT ==="
END_MARKER = "=== END SYSTEM PROMPT ==="
API_URL = os.environ.get("ELECT_BOT_URL", "http://localhost:8765") + "/api/chat-proxy"

_META = re.compile("|".join([
    r"\bLet me know if\b", r"\bwould you like (?:any|me to)\b",
    r"\bI have taken full responsibility\b", r"\bThis is [A-Z][a-zA-Z ]+ speaking directly\b",
    r"\bI hope this (?:helps|answers)\b", r"\bFeel free to\b", r"\bAs an AI\b",
    r"\bIf you (?:would like|want|need) (?:any|me)\b", r"\(Note:", r"\bEnd\.\s+This is\b",
    r"\(The (?:dialogue|debate|conversation|exchange) continues", r"\bEnd of extract\b",
    r"\bThe full (?:conversation|text|dialogue) (?:runs|can be|is)\b", r"\bFor brevity I have\b",
    r"\bI have excerpted\b", r"\bas described by contemporary sources\b",
    r"\bI have made no other alterations\b",
]))
def clean(text):
    text = re.split(r"\n#{1,6}\s", text)[0]
    m = _META.search(text)
    if m:
        text = text[:m.start()]
    text = re.sub(r"\s*\bEnd\.?\s*$", "", text.rstrip()).rstrip()
    return text
def trim_and_paragraph(body, per_para=3):
    body = re.sub(r"\s+", " ", body.strip())
    sents = [s.strip() for s in re.findall(r".*?[.!?][\"']?(?=\s|$)", body) if s.strip()]
    if not sents:
        return body
    return "\n\n".join(" ".join(sents[i:i+per_para]) for i in range(0, len(sents), per_para))

def extract_system_prompt():
    if not os.path.exists(SYSTEM_PROMPT_FILE):
        sys.stderr.write(f"Error: System prompt file not found at {SYSTEM_PROMPT_FILE}\n")
        sys.exit(1)
    with open(SYSTEM_PROMPT_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    start_idx = content.find(BEGIN_MARKER)
    end_idx = content.find(END_MARKER)
    if start_idx == -1 or end_idx == -1:
        sys.stderr.write("Error: Could not find system prompt markers in file.\n")
        sys.exit(1)
    return content[start_idx + len(BEGIN_MARKER):end_idx].strip()

def main():
    parser = argparse.ArgumentParser(description="Consult a Clausewitzian strategic counselor.")
    parser.add_argument("situation", nargs="?", help="The strategic decision or situation to reason through.")
    parser.add_argument("--discuss", action="store_true", help="Use discussion mode (clausewitz:latest) without gating system prompt.")
    parser.add_argument("--raw", action="store_true", help="Skip cleanup and print raw model output.")
    parser.add_argument("--num-predict", type=int, default=700, help="Override num_predict (default: 700).")
    parser.add_argument("--temp", type=float, default=0.7, help="Override temperature (default: 0.7).")
    args = parser.parse_args()

    situation = args.situation
    if not situation:
        situation = sys.stdin.read().strip()
    
    if not situation:
        sys.stderr.write("Error: No situation provided. Pass as argument or pipe via stdin.\n")
        sys.exit(1)

    system_prompt = ""
    model = "clausewitz-advisor:latest"
    if args.discuss:
        model = "clausewitz:latest"
    else:
        system_prompt = extract_system_prompt()

    payload = {
        "user": situation,
        "system": system_prompt,
        "model": model,
        "temperature": args.temp,
        "num_predict": args.num_predict,
        "mode": "completion",
        "surface": "Strategy"
    }

    try:
        req = urllib.request.Request(
            API_URL,
            data=json.dumps(payload).encode('utf-8'),
            headers={'Content-Type': 'application/json'},
            method='POST'
        )
        with urllib.request.urlopen(req, timeout=300) as resp:
            response_data = json.loads(resp.read().decode('utf-8'))
    except urllib.error.URLError as e:
        sys.stderr.write(f"Error: Bot unreachable at {API_URL}. {e}\n")
        sys.exit(1)
    except Exception as e:
        sys.stderr.write(f"Error: Request failed. {e}\n")
        sys.exit(1)

    content = response_data.get("content")
    if not content:
        sys.stderr.write("Error: Bot returned no content.\n")
        sys.exit(1)

    if args.raw:
        print(content)
    else:
        print(trim_and_paragraph(clean(content)))

if __name__ == "__main__":
    main()
