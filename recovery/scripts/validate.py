"""Replay the generated INSERTs in memory, then check against corpus and demo records."""
import csv
import hashlib
import json
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "melu": (7, 6, "My group", [1, 2, 3, 5, 6, 7]),
    "jessi": (21, 19, "Public", [1, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18]),
    "cyrus": (35, 25, "Public", [1, 2, 4, 5, 6, 7, 9, 10, 11, 12, 14, 15, 18, 19, 21, 23, 25, 29, 30, 35]),
}


def check(value, message):
    if not value:
        raise SystemExit("FAILED: " + message)


def decode_array(text):
    return next(csv.reader([text[1:-1]], escapechar="\\")) if text != "{}" else []


for line in (ROOT / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split("  ", 1)
    check(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
print("Package checksums OK.")
for item in json.loads((ROOT / "source-inventory.json").read_text()):
    data = (ROOT / "source" / item["repo"] / item["path"]).read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    check(blob == item["blob"], item["path"])

db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.executescript("""
ATTACH ':memory:' AS public;
CREATE TABLE public.demo_personas(id PRIMARY KEY, display_name, life_act, fictional, source_uri, author_credit, license, created_at);
CREATE TABLE public.demo_source_sessions(id PRIMARY KEY, persona_id, dote_number, real_voice_recording, real_transcript, recorded_transcript, source_uri, import_provenance, created_at, UNIQUE(persona_id,dote_number));
CREATE TABLE public.demo_completed_dotes(id PRIMARY KEY, persona_id, source_session_id UNIQUE, dote_number, primary_category, subcategory, also_seen_through, original_prompt, fields, sensitive_topics, visibility, rep_may_use, source_provenance, created_at, updated_at, UNIQUE(persona_id,dote_number));
""")
cmd = [sys.executable, str(ROOT / "scripts/seed.py")]
sql = subprocess.check_output(cmd)
check(sql == subprocess.check_output(cmd), "seed determinism")
db.executescript(sql.decode().replace("SET LOCAL standard_conforming_strings = on;\n", "", 1))
source = json.loads((ROOT / "source/dotes/data/dotes.json").read_text(encoding="utf-8"))
check(len(source) == 63, "canonical length")
numbers = {}
for index, r in enumerate(source, 1):
    person = r["author"]["name"].lower()
    numbers[person] = numbers.get(person, 0) + 1
    row = db.execute("""SELECT d.*, s.real_transcript, s.real_voice_recording, s.recorded_transcript,
        s.import_provenance, p.life_act, p.display_name, p.fictional
        FROM demo_completed_dotes d JOIN demo_source_sessions s
        ON (s.id,s.persona_id,s.dote_number)=(d.source_session_id,d.persona_id,d.dote_number)
        JOIN demo_personas p ON p.id=d.persona_id WHERE d.id=?""", (r["id"],)).fetchone()
    check(row is not None, r["id"])
    perms = r["stewardship"]
    prov = json.loads(row["source_provenance"])
    ref = json.loads(row["import_provenance"])
    check(all([row["persona_id"] == person, row["dote_number"] == numbers[person],
               row["display_name"] == r["author"]["name"], row["life_act"] == r["author"]["life_act"],
               row["fictional"] == 1, row["original_prompt"] == r["prompt"],
               row["primary_category"] == r["category"], row["subcategory"] == r["subcategory"],
               decode_array(row["also_seen_through"]) == r["also_seen_through"],
               decode_array(row["sensitive_topics"]) == perms["sensitive_topics"],
               row["visibility"] == perms["visibility"], row["rep_may_use"] == perms["rep_may_use"],
               json.loads(row["fields"]) == {k.title():r["elements"][k] for k in ("do","observe","tell","explore","show")},
               prov["provenance"] == r["provenance"], prov["canonical_id"] == ref["canonical_id"] == r["id"],
               prov["array_position"] == ref["array_position"] == index,
               row["real_transcript"] == row["real_voice_recording"] == 0,
               json.loads(row["recorded_transcript"]) == []]), r["id"])
for table, target in [("demo_personas", 3), ("demo_source_sessions", 63), ("demo_completed_dotes", 63)]:
    check(db.execute(f"SELECT count(*) FROM {table}").fetchone()[0] == target, table)
for person, (total, yes, audience, expected) in EXPECTED.items():
    counts = db.execute("SELECT count(*),sum(rep_may_use) FROM demo_completed_dotes WHERE persona_id=?", (person,)).fetchone()
    positions = [v[0] for v in db.execute("""SELECT dote_number FROM demo_completed_dotes WHERE
        persona_id=? AND rep_may_use AND visibility=? ORDER BY dote_number""", (person, audience))]
    check(tuple(counts) == (total, yes) and positions == expected, person)
    print(f"{person}: {total} total, {yes} Rep Yes, {len(positions)} eligible ({audience}); positions {positions}")
print("63 field comparisons and simulated-session links passed. Seed SQL is reproducible.")
