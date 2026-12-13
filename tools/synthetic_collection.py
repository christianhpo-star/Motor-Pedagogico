"""Isolated synthetic collection experiment, not an ingestion or scoring API.

No file input, real identifiers, individual predictions, or activation.
Binary scores are fictitious fixtures, not a proposed production rubric.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from random import Random

STATES = ("valid", "omitted", "not_presented", "invalid", "unknown")
COUNTS = {6: 21, 7: 15, 8: 12, 9: 6}


@dataclass(frozen=True)
class Session:
    ref: str
    person: str
    school: str
    year: int
    form: str
    version: str
    mode: str
    phase: str


@dataclass(frozen=True)
class Record:
    session: str
    position: int
    task: str
    version: str
    state: str
    score: int | None = None


def forms():
    """24 wholly fictional forms; mirror counts, not actual instruments."""
    out = {}
    for year, count in COUNTS.items():
        tasks = tuple(f"SYN-T{year}-{i:02d}" for i in range(1, count + 1))
        for order in range(6):
            out[(f"SYN-F{year}-{order+1}", "SYN-V1")] = (
                year, tasks[order:] + tasks[:order])
    return out


def fixture():
    """Three fictional schools; two sessions per participant, fixed seed."""
    rng = Random(43)
    sessions, records = [], []
    for (form, version), (year, tasks) in forms().items():
        for school in ("SYN-S1", "SYN-S2", "SYN-S3"):
            person = f"SYN-P-{school}-{form}"
            for phase in ("baseline", "followup"):
                s = Session(f"SYN-E-{person}-{phase}", person, school, year,
                            form, version, "written", phase)
                sessions.append(s)
                for position, task in enumerate(tasks, 1):
                    state = rng.choices(STATES, (75, 10, 5, 4, 6))[0]
                    # Deliberately missing rows test the unknown-record category.
                    if rng.random() < .03:
                        continue
                    score = int(rng.random() < .65) if state == "valid" else None
                    records.append(Record(s.ref, position, task, version, state, score))
    return sessions, records


def _synthetic(ref):
    return isinstance(ref, str) and ref.startswith("SYN-")


def audit(sessions, records):
    """Fail closed on malformed fixtures; absent rows remain distinguishable."""
    catalog = forms()
    by_session, people, seen = {}, {}, {}
    for s in sessions:
        if not all(_synthetic(x) for x in (s.ref, s.person, s.school, s.form, s.version)):
            raise ValueError("synthetic identifiers only")
        if s.ref in by_session or (s.form, s.version) not in catalog:
            raise ValueError("duplicate session or unknown form/version")
        if s.year != catalog[(s.form, s.version)][0]:
            raise ValueError("incompatible year")
        if s.mode not in ("written", "oral") or s.phase not in ("baseline", "followup"):
            raise ValueError("unknown mode/phase")
        if s.person in people and people[s.person] != s.school:
            raise ValueError("participant split across schools")
        people[s.person] = s.school
        by_session[s.ref] = s
    for r in records:
        if r.session not in by_session:
            raise ValueError("orphan response")
        s = by_session[r.session]
        _, tasks = catalog[(s.form, s.version)]
        if (type(r.position) is not int or not 1 <= r.position <= len(tasks)
                or r.task != tasks[r.position-1] or r.version != s.version):
            raise ValueError("response does not match planned occurrence")
        key = (r.session, r.position)
        if key in seen:
            raise ValueError("duplicate response occurrence")
        if r.state not in STATES:
            raise ValueError("unknown response state")
        if r.state == "valid":
            if type(r.score) is not int or r.score not in (0, 1):
                raise ValueError("invalid synthetic binary score")
        elif r.score is not None:
            raise ValueError("only valid responses may have a score")
        seen[key] = r
    return by_session, seen


def split(sessions, holdout_schools=("SYN-S3",)):
    """Whole schools and all repeated sessions stay on one side of split."""
    audit(sessions, [])
    schools = {s.school for s in sessions}
    held = set(holdout_schools)
    if not held or not held < schools:
        raise ValueError("nonempty disjoint fit and holdout schools required")
    return {s.ref: "holdout" if s.school in held else "fit" for s in sessions}


def summarize(sessions, records):
    """Descriptive counts by exact context, with no pooled score or decision."""
    by_session, seen = audit(sessions, records)
    partitions = split(sessions)
    totals = defaultdict(Counter)
    for s in by_session.values():
        _, tasks = forms()[(s.form, s.version)]
        for position, task in enumerate(tasks, 1):
            key = (s.year, s.form, s.version, s.mode, s.phase, partitions[s.ref], position, task)
            c = totals[key]
            c["planned"] += 1
            r = seen.get((s.ref, position))
            if r is None:
                c["missing_record"] += 1
            else:
                c[r.state] += 1
                if r.state == "valid":
                    c["correct"] += r.score
    rows = []
    for key, c in sorted(totals.items()):
        row = dict(zip(("year", "form", "version", "mode", "phase", "partition", "position", "task"), key))
        row.update({state: c[state] for state in STATES + ("missing_record", "planned", "correct")})
        row["known_presented"] = c["valid"] + c["omitted"] + c["invalid"]
        row["incorrect"] = c["valid"] - c["correct"]
        row["valid_accuracy"] = c["correct"] / c["valid"] if c["valid"] else None
        rows.append(row)
    return {"scope": "synthetic only", "rows": rows, "q_approved": False,
            "activate": False, "apply": False}


def run():
    sessions, records = fixture()
    return summarize(sessions, records)


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, allow_nan=False))
