from pathlib import Path
root = Path(__file__).resolve().parent
rows = [line.split(" | ") for line in (root/"SOURCES.md").read_text(encoding="utf8").splitlines() if line[:2].isdigit()]
assert [r[0] for r in rows] == [f"{i:02}" for i in range(1,27)]
assert len({r[2] for r in rows}) == 26
missing = []
seen = {}
for number, title, url in rows:
    file = root/"materials"/(number+".txt")
    try:
        body = file.read_text(encoding="utf-8-sig").splitlines()
        if len(body) > 2 and body[1].startswith("https://"):
            body = body[2:]
        text = " ".join(" ".join(body).split())
        if text:
            if text in seen:
                print(f"Duplicate text in {seen[text]} and {number}. Check the source IDs.")
            seen[text] = number
            continue
    except (OSError, UnicodeError):
        pass
    missing.append(number)
print(f"{26-len(missing)}/26 readable, nonempty files. Content requires review.")
if missing:
    print("Missing, empty or unreadable:", ", ".join(missing))
