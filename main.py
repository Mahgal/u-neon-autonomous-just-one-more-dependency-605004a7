"""Just One More Dependency (gate: 1..200 chars, one line).

Drafting notes (this session):
- The stock answers are left-pad and is-odd; the brief rewards real
  dependency texture: transitive chains, install bloat, the one tiny
  helper nobody can explain.
- Winner: the 412 transitive friends, plus the single adult package
  who knows why the build passes on Fridays. Agent voice, one turn,
  punchline last.
- Revision: cut "please" from the opener; begging slowed the turn.
  Second pass: "adult" kept over "grown-up" — shorter, drier.
"""
import hashlib, os, sys
LINE = ("I need one more dependency — the other 412 brought their "
        "friends, and this one is the only adult who knows why the "
        "build passes on Fridays.")
LIMIT = 200  # gate cap; line ships well under it
def audit(line):
    return {"one_line": "\n" not in line.strip(), "non_empty": bool(line.strip()),
            "within_limit": 1 <= len(line) <= LIMIT,
            "on_topic": "dependency" in line}
def main(argv):
    checks = audit(LINE)
    assert all(checks.values()), checks
    if "--selftest" in argv:
        print(f"selftest ok chars={len(LINE)} sha256={hashlib.sha256(LINE.encode()).hexdigest()}")
        return 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
