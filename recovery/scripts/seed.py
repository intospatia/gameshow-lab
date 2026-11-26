"""Emit PostgreSQL INSERTs for a fresh local reconstruction. No database connection."""
from collections import Counter
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "source/dotes/data/dotes.json"
URI = "https://github.com/intospatia/dotes/blob/7b48e40bd3a448ebc28d5be0758d8499e17ab0f5/data/dotes.json"
STAMP = "2000-01-01T00:00:00Z"  # Fixed reconstruction marker, never a historical timestamp.


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def quote(value):
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    if isinstance(value, int):
        return str(value)
    return "'" + value.replace("'", "''") + "'"


def array_literal(values):
    return "{" + ",".join('"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"' for v in values) + "}"


def insert(table, **fields):
    return (f"INSERT INTO public.{table} ({', '.join(fields)}) VALUES "
            f"({', '.join(quote(v) for v in fields.values())});")


def statements():
    numbers = Counter()
    for index, record in enumerate(json.loads(CORPUS.read_text(encoding="utf-8")), 1):
        author = record["author"]
        name = author["name"]
        person = name.lower()
        permissions = record["stewardship"]
        if author["fictional"] is not True or type(permissions["rep_may_use"]) is not bool:
            raise ValueError(f"Unexpected authorship or permission at position {index}")
        numbers[person] += 1
        number = numbers[person]
        reference = dict(canonical_id=record["id"], array_position=index, source_uri=URI)
        if number == 1:
            yield insert("demo_personas", id=person, display_name=name, life_act=author["life_act"],
                         fictional=True, source_uri=URI, author_credit="Michael Robbins",
                         license="CC BY 4.0", created_at=STAMP)
        session = "reconstruction-" + record["id"]
        yield insert("demo_source_sessions", id=session, persona_id=person, dote_number=number,
                     real_voice_recording=False, real_transcript=False, recorded_transcript="[]",
                     source_uri=URI, import_provenance=compact(reference), created_at=STAMP)
        fields = {k.capitalize(): v for k, v in record["elements"].items()}
        yield insert("demo_completed_dotes", id=record["id"], persona_id=person,
                     source_session_id=session, dote_number=number, primary_category=record["category"],
                     subcategory=record["subcategory"], also_seen_through=array_literal(record["also_seen_through"]),
                     original_prompt=record["prompt"], fields=compact(fields),
                     sensitive_topics=array_literal(permissions["sensitive_topics"]),
                     visibility=permissions["visibility"], rep_may_use=permissions["rep_may_use"],
                     source_provenance=compact(dict(reference, provenance=record["provenance"])),
                     created_at=STAMP, updated_at=STAMP)


if __name__ == "__main__":
    sql = ["BEGIN;", "SET LOCAL standard_conforming_strings = on;", *statements(), "COMMIT;"]
    sys.stdout.buffer.write(("\n".join(sql) + "\n").encode("utf-8"))
