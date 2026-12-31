"""Offline simulation. No AI, credentials, network or scheduler. Python 3.9+."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys

ROOT = Path(__file__).resolve().parent
CODE = ROOT / "port.py"
BOX = ROOT / "inbox" / "codex"
RETURN = ROOT / "inbox" / "claude"
# Only these two educational source variants are supported. Never execute inbox text.
V1 = '''def shipping(total):
    """Free shipping from EUR 50 inclusive. Whole euros only."""
    return 0 if total > 50 else 5'''
V2 = V1.replace("> 50", ">= 50")


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def read_version():
    src = CODE.read_text(encoding="utf-8").strip()
    if src not in (V1, V2):
        raise SystemExit("Unknown port.py. Use a fresh copy of the kit.")
    return src, sha256(src.encode()).hexdigest()


def save(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as f:
        f.write(text)
    print(path.relative_to(ROOT))


def request(key):
    _, rev = read_version()
    save(BOX / (key + ".md"), f"""---
id: {key}
de: claude
pour: codex
date: {now()}
nature: demande
statut: nouveau
revision: {rev}
---
# Review port.py
Free shipping from EUR 50 inclusive. Check 49, 50 and 51.
Expected fees in euros = [5, 0, 0]. Report actual fees.
""")


def check(src):
    # Only the two exact versions checked in read_version are allowed.
    scope = {"__builtins__": {}}
    exec(src, scope)
    return [scope["shipping"](n) for n in (49, 50, 51)]


def wake():
    for key in ("R01", "R02"):
        p = BOX / (key + ".md")
        if not p.exists():
            continue
        msg = p.read_text(encoding="utf-8")
        fields = msg.partition("\n---\n")[0].splitlines()
        if not {"nature: demande", "pour: codex", "statut: nouveau",
                "id: " + key}.issubset(fields):
            continue
        out = RETURN / (key + ".md")
        if out.exists():
            raise SystemExit("Existing report. Check manually.")
        src, rev = read_version()
        if "revision: " + rev not in fields:
            raise SystemExit("STALE. No verdict. Restore snapshot or start fresh.")
        busy = msg.replace("statut: nouveau", "statut: en_cours", 1)
        p.write_text(busy, encoding="utf-8")
        got = check(src)
        result = "PASS" if got == [5, 0, 0] else "FAIL"
        proof = f"{key} {result} | 49/50/51 EUR | expected [5, 0, 0] | actual {got}"
        save(out, f"""---
id: {key}
de: codex
pour: claude
nature: reponse
date: {now()}
revision: {rev}
---
{proof}
""")
        p.write_text(busy.replace("statut: en_cours",
                     f"statut: traite\ntraite_le: {now()}\npreuve: inbox/claude/{key}.md", 1),
                     encoding="utf-8")
        print(proof)
        return
    print("IDLE")


def main():
    arg = sys.argv[1:]
    if arg in (["R01"], ["R02"]):
        request(arg[0])
    elif arg == ["wake"]:
        wake()
    elif arg == ["test"]:
        got = check(read_version()[0])
        print("actual", got)
        return int(got != [5, 0, 0])
    else:
        raise SystemExit("python demo.py R01 | wake | test | R02")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except FileExistsError:
        raise SystemExit("Duplicate ID. Nothing overwritten.")
