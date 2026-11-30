#!/usr/bin/env python3
"""
look.py: the calculation script for the Expressionalism Toolkit.
One file; Python 3.8 or later; standard library only.

What it does
  Reads the blocks a runner writes with the runner prompts (Stages 1, 2a, 2b,
  and 2X when Extended is on; Block 4 for the final assembly), checks them,
  computes every value of Worksheet W1-W8 (and X1-X3 with Extended on) with
  exact arithmetic, and renders every table of the output template. It makes
  no judgment: every judgment comes from the blocks. Where this script and
  the Toolkit differ, the Toolkit governs.

Usage
  python3 look.py RUN.txt                  check, compute, render (Stage 3)
  python3 look.py RUN.txt --final          the complete run, with Block 4 (Stage 4)
  python3 look.py RUN.txt --compact        a shorter rendering to paste into Stage 4
  python3 look.py RUN.txt --force          compute despite input problems; each one is
                                           listed, and the values it affects take a status
  python3 look.py RUN.txt --json OUT.json  also write the inputs and computed values
  python3 look.py --example                print the Mill Road input blocks
  python3 look.py --selftest               run the built-in tests

RUN.txt can be the whole chat saved as text. The script reads only the blocks
between "BEGIN LOOK BLOCK <name>" and "END LOOK BLOCK <name>". Blocks of the
same name are joined in order: a later record with the same ID replaces the
earlier one, and a later run-level field replaces the earlier one. A block in
which a field is still an unfilled <placeholder> is a prompt template and is
skipped.

Arithmetic
  Declared values are read as exact decimals and every rational step uses
  exact fractions. The square root (W5) uses decimal arithmetic at 50
  significant digits. Every comparison that decides a class or a flag
  (traction against tau, Stab against 0.50 and 0.20, the engagement score
  against a cut-point) is made on exact values. W8 recomputes from the raw
  inputs by a separate decimal routine.

Display
  Computed values to three decimals, half away from zero (theta included,
  in the yield line as everywhere); sums of declared two-decimal values
  (E, O, the direction tally, the shaky-share sums) to two decimals, which
  are exact.

Exit status: 0 computed; 2 not computed (input problems); 3 computed, but the
W8 check found a disagreement (a fault in the script: do not use the values);
1 usage error.
"""
import argparse
import hashlib
import json
import re
import sys
from decimal import Decimal as D, getcontext, localcontext, ROUND_HALF_UP, ROUND_DOWN
from fractions import Fraction as F

getcontext().prec = 50

NOTHING_KEPT = "undefined (nothing kept)"
ALL_SET_ASIDE = "undefined (all items set aside)"


# ======================================================================= statuses
class St:
    """A status in place of a value. Precedence: unavailable, then undefined, then not applicable."""
    RANK = {"unavailable": 0, "undefined": 1, "not applicable": 2}

    def __init__(self, kind, *causes, shown=None):
        self.kind = kind
        self.causes = [c for c in causes if c]
        self.shown = shown

    def __str__(self):
        head = self.shown or self.kind
        return head + (" (" + "; ".join(self.causes) + ")" if self.causes else "")

    __repr__ = __str__


def combine(*xs):
    """The status a quantity takes from its inputs, or None if every input has a value."""
    sts = [x for x in xs if isinstance(x, St)]
    if not sts:
        return None
    best = min(sts, key=lambda s: St.RANK[s.kind])
    out = St(best.kind, shown=best.shown)
    for s in sts:
        for c in s.causes:
            if c not in out.causes:
                out.causes.append(c)
    return out


def nothing_kept():
    """Undefined because nothing is kept: a domain gate, checked before any input."""
    return St("undefined", shown=NOTHING_KEPT)


# ======================================================================= numbers
def to_d(x):
    if isinstance(x, F):
        return D(x.numerator) / D(x.denominator)
    return x


def terminating(fr):
    d = fr.denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def plain(d):
    s = format(d.normalize(), "f")
    return "0" if s in ("-0", "") else s


def rnd(x, places):
    """Round half away from zero (the Toolkit's display rule)."""
    return to_d(x).quantize(D(1).scaleb(-places), rounding=ROUND_HALF_UP)


def d3(x):
    """Displayed value: three decimals."""
    if isinstance(x, St):
        return str(x)
    if isinstance(x, int):
        return str(x)
    return str(rnd(x, 3))


def d2(x):
    """Sums of declared two-decimal values: exact at two decimals."""
    if isinstance(x, St):
        return str(x)
    return str(rnd(x, 2))


def exact_or(x, places):
    """The exact value when it terminates within `places` decimals; otherwise
    truncated to `places` decimals and marked with an ellipsis."""
    if isinstance(x, St):
        return str(x)
    if isinstance(x, int):
        return str(x)
    if isinstance(x, F) and terminating(x):
        d = to_d(x)
        if d == d.quantize(D(1).scaleb(-places)):
            return plain(d)
    d = to_d(x)
    q = d.quantize(D(1).scaleb(-places), rounding=ROUND_DOWN)
    if q == d:
        return plain(q)
    return str(q) + "…"


def full(x):
    """Full precision for the Calculation Record (12 decimals, marked when cut)."""
    return exact_or(x, 12)


def short(x):
    """Working precision for arithmetic shown in the Summary (6 decimals, marked when cut)."""
    return exact_or(x, 6)


def dsqrt(fr):
    with localcontext() as ctx:
        ctx.prec = 50
        return to_d(fr).sqrt()


def clamp(x, a, b):
    return a if x < a else b if x > b else x


# ======================================================================= the format
SPEC = {
    "1": dict(
        run={"toolkit", "primary", "primary_record", "media", "tools_used", "data_type",
             "data_type_reason", "holding_up_means", "pushing_against_means", "other_readings",
             "options", "extended", "tau", "anchors", "rerun", "coverage_for", "coverage_against",
             "equity", "narrowed", "counting_convention", "left_off", "halt"},
        multi=set(),
        rec={"candidate": {"statement", "source", "from_memory", "draft_claims"}},
        recmulti=set()),
    "2A": dict(
        run={"merge", "kept_apart"},
        multi={"merge", "kept_apart"},
        rec={"candidate": {"move", "band", "traction", "zero_reason", "polarity", "direction",
                           "directness_reason", "directness", "another_reading", "undecided"}},
        recmulti=set()),
    "2B": dict(
        run={"adequacy", "open_merge", "open_questions"},
        multi={"open_merge"},
        rec={"candidate": {"claim", "doubt_note", "reduction"},
             "open": {"type", "question", "concerns", "reason", "band", "weight"}},
        recmulti={"claim"}),
    "X": dict(
        run={"adequacy_figure", "adequacy_reading", "readout"},
        multi={"readout"},
        rec={"candidate": {"overlap_reason", "overlap", "self_share_reason", "self_share"}},
        recmulti=set()),
    "4": dict(
        run={"yield", "yield_reason", "summary_note", "take_bears", "take_open", "take_claims",
             "take_recap", "decide_accept", "decide_again", "decide_down", "next_step",
             "checklist", "closing"},
        multi={"next_step", "checklist"},
        rec={},
        recmulti=set()),
}
BLOCK_TITLE = {"1": "Block 1 (Stage 1)", "2A": "Block 2A (Stage 2a)", "2B": "Block 2B (Stage 2b)",
               "X": "Block X (Stage 2X)", "4": "Block 4 (Stage 4)"}

DOUBT = {
    1: "What the look can bring in at all; what the primary is taken to rest on",
    2: "What the primary, or a secondary, is set against",
    3: "How a secondary relates to the primary; whether it bears",
    4: "Parts and wholes; the level or scale the bearing depends on",
    5: "Who or what else is involved; whose standpoint counts",
    6: "Whether things are compared fairly; how bearing is weighed",
    7: "How the look adds up; what counts as settled",
    8: "What the reader does next; framings that could be re-expressed",
}
READOUTS = [
    ("input_density", "Overall relational density of the input"),
    ("layering", "How layered the kept secondaries are"),
    ("resonance", "How closely the kept secondaries resonate with the primary"),
    ("steadiness", "How steady their bearing appears"),
    ("open_resonance", "How closely the open questions resonate with one another"),
    ("open_steadiness", "How steady the open questions appear"),
    ("doubt_strength", "How strongly the doubts found in checking the claims bear on the kept set"),
    ("doubt_pushback", "How much the doubt categories press back on the kept secondaries"),
    ("kept_density", "Overall relational density among the kept set"),
]
OPTION_NAMES = {
    "extended": "Extended", "contrarian": "Contrarian", "phenomenal reading": "Phenomenal reading",
    "phenomenal": "Phenomenal reading", "openness-emphasis": "Openness-Emphasis",
    "openness emphasis": "Openness-Emphasis", "reruns": "Reruns", "rerun": "Reruns",
    "light output": "Light Output", "run checklist": "Run Checklist", "checklist": "Run Checklist",
}
YIELDS = ["Mostly settled", "Partly settled", "Mostly open", "No settled reading"]
OPEN_TYPES = {"clash": "clash", "unsettled reading or contrast": "unsettled reading or contrast",
              "unsettled reading": "unsettled reading or contrast",
              "unsettled contrast": "unsettled reading or contrast",
              "unsettled": "unsettled reading or contrast", "gap": "gap"}
CHECKLIST = [
    "The primary is in the record (its text, or an exact statement of its claims with where the full text is kept) and, for media, whether it was viewed or heard with a tool.",
    "The bearing criterion was recorded before any direction was declared, and every direction is read against it, after the polarity check.",
    "Every candidate has a proponent statement and a sourcing note; the coverage prompt is answered; nothing was invented to fill a row or reach a count.",
    "Candidates that state the same consideration were merged or kept apart with a stated reason; none that bear in different directions were merged; granularity is matched across directions; every merge is recorded.",
    "Every traction was declared within its band, to two decimals, with a rationale stating the conditional move under the bearing criterion.",
    "Every 0.00 carries a reason why the item makes no difference either way, and no direction; nothing was set aside for disagreeing with the primary.",
    "Every open question names one particular question that would make a difference under the bearing criterion and carries an open weight; duplicates were merged; none names the edge or repeats a set-aside item.",
    "The edge appears nowhere as a row or a value.",
    "Every computed value was worked out from the recorded inputs, the method is named, and any value not worked out is marked \"unavailable (not calculated)\".",
    "The check recomputed from the raw inputs and records the figures compared.",
    "Every slot carries a value or a status, and nothing is abridged.",
    "The direction tally is reported beside the scores; the yield is read from established against open; no take treats engagement as support.",
]
# What the script itself can confirm for each checklist item; "runner" marks the rest in Block 4.
CHECK_SCOPE = {1: "both", 2: "both", 3: "both", 4: "runner", 5: "script", 6: "both", 7: "both",
               8: "runner", 9: "script", 10: "script", 11: "script", 12: "both"}

ABRIDGE = [(r"\betc\b\.?", "error"), (r"\band so on\b", "error"), (r"\bfor brevity\b", "error"),
           (r"\b(rows?|items?|entries|candidates|secondaries|claims|questions|the rest|remainder)\s+((are|were|is|was)\s+)?(omitted|abridged|truncated)\b", "error"),
           (r"\b(omitted|abridged|truncated)\b", "warn"), (r"\bothers? (are )?analogous\b", "error"),
           (r"\brepresentative (rows?|sample|selection)\b", "error"),
           (r"\b(see|as) above\b", "warn"), (r"\bsimilarly\b", "warn")]
EDGE_HINTS = [r"\beverything (relevant|else|it is not)\b", r"\bcomplete (list|enumeration|listing)\b",
              r"\ball (that|of what) (the primary|it) (is not|excludes|stands against)\b",
              r"\bthe edge\b", r"\bwhat no look\b"]

KEY_RE = re.compile(r"^\s*(?:[-*>•]\s+)?[*_`]*\s*([A-Za-z][A-Za-z_ \-]{0,40}?)\s*[*_`]*\s*:[*_`]*\s?(.*)$")
BEGIN_RE = re.compile(r"^[\s#*>`_\-]*BEGIN\s+LOOK\s+BLOCK\s+(1|2A|2B|X|4)\b[\s*`_#\-]*$", re.I)
END_RE = re.compile(r"^[\s#*>`_\-]*END\s+LOOK\s+BLOCK\s+(1|2A|2B|X|4)\b[\s*`_#\-]*$", re.I)
FENCE_RE = re.compile(r"^\s*(```|~~~)")
PLACEHOLDER_RE = re.compile(r"^<[^<>]+>$")
NUM2_RE = re.compile(r"^\d\.\d{2}$")


def norm_key(k):
    return re.sub(r"[\s\-]+", "_", k.strip().lower())


def norm_id(s):
    s = re.sub(r"[\s*_`]+", "", s or "").rstrip(".:,;").upper()
    return s


def id_key(i):
    m = re.match(r"^([A-Z]*)(\d+)(.*)$", i)
    return (m.group(1), int(m.group(2)), m.group(3)) if m else (i, 0, "")


# ======================================================================= problems
class Problems:
    def __init__(self):
        self.errors, self.warnings, self.notes = [], [], []

    def err(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}")

    def note(self, msg):
        self.notes.append(msg)


# ======================================================================= parsing
class Block:
    def __init__(self, name, line):
        self.name, self.start, self.end, self.closed = name, line, None, False
        self.run, self.records, self.current = {}, [], None
        self.misplaced, self.stray, self.dupes = [], [], []
        self.placeholders = []


class Record:
    def __init__(self, kind, rid, line, block):
        self.kind, self.id, self.line, self.block = kind, rid, line, block
        self.f = {}


def parse_blocks(text):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    blocks, cur, field = [], None, None

    def close(b, closed, line=None):
        b.closed, b.end = closed, line
        blocks.append(b)

    for i, raw in enumerate(lines, 1):
        if FENCE_RE.match(raw):
            continue
        mb = BEGIN_RE.match(raw)
        if mb:
            if cur:
                close(cur, False)
            cur, field = Block(mb.group(1).upper(), i), None
            continue
        me = END_RE.match(raw)
        if me:
            if cur:
                close(cur, True, i)
            cur, field = None, None
            continue
        if cur is None:
            continue
        spec = SPEC[cur.name]
        starters = set(spec["rec"])
        reckeys = set().union(*spec["rec"].values()) if spec["rec"] else set()
        known = spec["run"] | starters | reckeys
        m = KEY_RE.match(raw)
        key = norm_key(m.group(1)) if m else None
        if key in known:
            val = m.group(2).strip()
            if key in starters:
                rec = Record(key, norm_id(val), i, cur.name)
                cur.records.append(rec)
                cur.current, field = rec, None
                continue
            if cur.current is not None and key in spec["rec"][cur.current.kind]:
                target = cur.current.f
            elif key in spec["run"]:
                target = cur.run
            else:
                cur.misplaced.append((i, key))
                field = None
                continue
            if key in spec["multi"] or key in spec["recmulti"]:
                target.setdefault(key, []).append([val, i])
                field = target[key][-1]
            else:
                if key in target:
                    cur.dupes.append((i, key))
                target[key] = [val, i]
                field = target[key]
            continue
        if field is not None:
            if raw.strip() == "":
                if field[0] and not field[0].endswith("\n\n"):
                    field[0] += "\n\n"
            else:
                field[0] = (field[0].rstrip(" ") + ("" if field[0].endswith("\n") else "\n") + raw.strip()) if field[0] else raw.strip()
        elif raw.strip():
            cur.stray.append(i)
    if cur:
        close(cur, False)
    # tidy values; detect templates
    for b in blocks:
        def tidy(store):
            for k, v in store.items():
                items = v if isinstance(v[0], list) else [v]
                for it in items:
                    it[0] = re.sub(r"\n{3,}", "\n\n", it[0]).strip()
                    if PLACEHOLDER_RE.match(it[0]) or re.search(r"<\.\.\.>|<…>", it[0]):
                        b.placeholders.append((it[1], k))
        tidy(b.run)
        for r in b.records:
            tidy(r.f)
    return blocks


def join_blocks(blocks, P):
    """Join blocks of the same name in order; later records and fields replace earlier ones."""
    out = {}
    skipped = []
    for b in blocks:
        title = BLOCK_TITLE[b.name]
        if b.placeholders:
            skipped.append(b)
            continue
        if not b.closed:
            P.warn(f"{title} at line {b.start}", "no END line; it was read up to the next block or the end of the file")
        for i, k in b.misplaced:
            P.err(f"{title}, line {i}", f"the field '{k}' is outside the record it belongs to "
                  f"(for example, an open question's fields need an 'open:' line first)")
        for i, k in b.dupes:
            P.warn(f"{title}, line {i}", f"the field '{k}' appears twice in one place; the later value is used")
        if b.stray:
            P.warn(f"{title}", f"text outside any field was ignored at line(s) {', '.join(map(str, b.stray[:12]))}"
                   + (" …" if len(b.stray) > 12 else ""))
        o = out.setdefault(b.name, {"run": {}, "records": {}, "starts": []})
        o["starts"].append(b.start)
        for k, v in b.run.items():
            o["run"][k] = v
        seen = {}
        for r in b.records:
            key = (r.kind, r.id)
            if not r.id:
                P.err(f"{title}, line {r.line}", f"'{r.kind}:' has no ID")
                continue
            if key in seen:
                P.err(f"{title}, line {r.line}", f"{r.kind} {r.id} appears twice in the same block (lines {seen[key]} and {r.line})")
            seen[key] = r.line
            if key in o["records"] and o["records"][key].line < b.start:
                P.note(f"{title}: the record for {r.id} at line {r.line} replaces the earlier one at line {o['records'][key].line}.")
            o["records"][key] = r
    brief = [f"{BLOCK_TITLE[b.name]} at line {b.start}" for b in skipped if b.name in out]
    if brief:
        P.note("Prompt templates skipped (they hold unfilled <placeholders>): " + "; ".join(brief) + ".")
    for b in skipped:
        if b.name not in out:
            names = ", ".join(sorted({k for _, k in b.placeholders}))
            P.note(f"{BLOCK_TITLE[b.name]} at line {b.start} was skipped: it still holds unfilled <placeholders> "
                   f"({names}), so it is read as a prompt template. If it is the runner's block, fill those fields.")
    return out


def fval(store, key):
    v = store.get(key)
    if v is None:
        return None
    if isinstance(v[0], list):
        return [x[0] for x in v]
    return v[0]


def fline(store, key):
    v = store.get(key)
    if v is None:
        return None
    return v[0][1] if isinstance(v[0], list) else v[1]


# ======================================================================= value parsing
def dec_point(s):
    """A declared value written with a decimal comma (0,80) is read as 0.80, everywhere it is used."""
    if s is None:
        return s
    t = s.strip()
    return t.replace(",", ".") if re.match(r"^-?\d+,\d+$", t) else s


def suggest2(num):
    try:
        fr = F(num)
    except (ValueError, ZeroDivisionError):
        return None
    if (fr * 100).denominator == 1:
        return str(rnd(fr, 2))
    return None


def parse_num(raw, where, P, two=True, lo=F(0), hi=F(1), allow_status=True):
    """A declared value. Returns a Fraction, or a status."""
    if raw is None or raw.strip() == "":
        P.err(where, "missing")
        return St("unavailable", f"{where} missing")
    s = raw.strip().replace("−", "-").replace(",", ".") if re.match(r"^\s*\d+,\d+\s*$", raw) else raw.strip().replace("−", "-")
    m = re.match(r"^unavailable\b\s*[|:—\-–]?\s*(.*)$", s, re.I | re.S)
    if m:
        cause = m.group(1).strip()
        if not allow_status:
            P.err(where, "a status is not allowed here; give a value")
        elif not cause:
            P.err(where, "'unavailable' needs its cause after a '|', for example: unavailable | the source could not be checked")
        return St("unavailable", f"{where}: {cause or 'no cause given'}")
    m = re.match(r"^(-?\d*\.?\d+)(.*)$", s, re.S)
    if not m:
        P.err(where, f"cannot read '{s}' as a number")
        return St("unavailable", f"{where} unreadable")
    num, rest = m.group(1), m.group(2).strip()
    if rest:
        P.warn(where, f"text after the number was ignored: '{rest[:60]}'")
    if two and not NUM2_RE.match(num.lstrip("-")):
        sug = suggest2(num)
        P.err(where, f"'{num}' must be written with exactly two decimals"
              + (f" (write {sug})" if sug else " (choose a value with two decimals)"))
    fr = F(num)
    if not (lo <= fr <= hi):
        P.err(where, f"{num} is outside [{plain(to_d(lo))}, {plain(to_d(hi))}]")
        return St("unavailable", f"{where} out of range")
    return fr


def band_of(t):
    if t == 0:
        return "none"
    if F("0.01") <= t <= F("0.30"):
        return "weak"
    if F("0.31") <= t <= F("0.65"):
        return "some"
    if F("0.66") <= t <= 1:
        return "strong"
    return "between bands"


def abridge_scan(text, where, P):
    if not text:
        return
    for pat, sev in ABRIDGE:
        mt = re.search(pat, text, re.I)
        if mt:
            ctx = text[max(0, mt.start() - 40): mt.end() + 40].replace("\n", " ")
            msg = f"'{mt.group(0)}' may shorten the record (…{ctx}…). Nothing is abridged: write it out in full"
            (P.err if sev == "error" else P.warn)(where, msg)
    if re.search(r"(\.\.\.|…)\s*$", text):
        P.warn(where, "the text ends with an ellipsis; check that nothing was cut off")


def ids_in(s):
    return [norm_id(x) for x in re.findall(r"\b([A-Za-z]{1,3}\s?\d+)\b", s or "")]


# ======================================================================= the run model
class Cand:
    pass


class OpenQ:
    pass


class Run:
    pass


def yes(s):
    return (s or "").strip().lower().startswith("y")


def build(M, P, final=False):
    """Turn the joined blocks into a run, recording every problem in P."""
    R = Run()
    R.halt = None
    b1 = M.get("1")
    if not b1:
        P.err("Block 1", "not found. Stage 1 writes it between BEGIN LOOK BLOCK 1 and END LOOK BLOCK 1")
        return None
    run1 = b1["run"]
    g = lambda k: (fval(run1, k) or "").strip()
    R.primary = g("primary")
    cands1 = [r for (kind, _), r in b1["records"].items() if kind == "candidate"]
    if not R.primary or R.primary.lower() in ("none", "no primary expression supplied"):
        if cands1:
            P.err("Block 1, primary", "missing, but candidates are listed. Record the primary as supplied")
        else:
            R.halt = "No primary expression supplied"
            return R
    W = "Block 1"
    R.primary_record = g("primary_record")
    R.media = g("media")
    R.tools_used = g("tools_used") or "none stated"
    R.data_type = g("data_type").lower()
    R.data_type_reason = g("data_type_reason")
    R.holding_up = g("holding_up_means")
    R.pushing_against = g("pushing_against_means")
    R.other_readings = g("other_readings")
    R.rerun = g("rerun") or "none"
    R.coverage_for, R.coverage_against = g("coverage_for"), g("coverage_against")
    R.equity, R.narrowed, R.counting = g("equity"), g("narrowed"), g("counting_convention")
    R.left_off = g("left_off")
    R.anchors = g("anchors") or "default"
    for k, label in [("primary_record", "how the primary is recorded"), ("media", "media"),
                     ("data_type", "Data Type"), ("holding_up_means", "what holding the primary up means"),
                     ("pushing_against_means", "what pushing against it means"),
                     ("coverage_for", "the coverage answer for holding it up"),
                     ("coverage_against", "the coverage answer for pushing against it"),
                     ("equity", "the equity check"), ("narrowed", "any narrowing instruction (or none)"),
                     ("counting_convention", "the counting convention")]:
        if not g(k):
            P.err(f"{W}, {k}", f"missing: give {label}")
    if R.data_type and R.data_type.replace("non linguistic", "non-linguistic").replace("nonlinguistic", "non-linguistic") not in ("linguistic", "non-linguistic", "phenomenal"):
        P.err(f"{W}, data_type", f"'{R.data_type}' must be linguistic, non-linguistic, or phenomenal")
    R.data_type = R.data_type.replace("non linguistic", "non-linguistic").replace("nonlinguistic", "non-linguistic")
    # options
    R.options = []
    raw_opts = g("options")
    if raw_opts and raw_opts.lower() not in ("none", "default", "no", "-", "—"):
        for part in re.split(r"[,;]+", raw_opts):
            k = part.strip().lower().rstrip(".")
            if not k:
                continue
            k = re.sub(r"\s*\(.*\)$", "", k).replace("–", "-").replace("—", "-")
            if k in OPTION_NAMES:
                if OPTION_NAMES[k] not in R.options:
                    R.options.append(OPTION_NAMES[k])
            else:
                P.err(f"{W}, options", f"unknown option '{part.strip()}'. Options: Extended, Contrarian, Phenomenal reading, "
                      "Openness-Emphasis, Reruns, Light Output, Run Checklist, or none")
    ext = g("extended").lower()
    if ext not in ("on", "off", ""):
        P.err(f"{W}, extended", "write on or off")
    R.extended = ext == "on" or "Extended" in R.options
    if ext == "off" and "Extended" in R.options:
        P.err(f"{W}, extended", "is off, but Extended is listed under options; make them agree")
    if R.extended and "Extended" not in R.options:
        R.options.insert(0, "Extended")
    if "Phenomenal reading" in R.options and R.data_type and R.data_type != "phenomenal":
        P.err(f"{W}, data_type", "with the Phenomenal reading option on, the Data Type is phenomenal")
    # tau
    traw = dec_point(g("tau")) or "0.001"
    if not g("tau"):
        P.warn(f"{W}, tau", "not stated; the default 0.001 is used")
    R.tau = parse_num(traw, f"{W}, tau", P, two=False, lo=F("0.0001"), hi=F("0.01"), allow_status=False)
    if isinstance(R.tau, St):
        R.tau = F("0.001")
    R.default_anchors = R.anchors.lower().startswith("default")
    if not R.default_anchors:
        P.warn(f"{W}, anchors", "other anchors are stated, so the check that each traction lies in its named band is not made")
    for k in ("holding_up_means", "pushing_against_means", "coverage_for", "coverage_against", "equity",
              "counting_convention", "primary_record", "data_type_reason", "other_readings", "left_off"):
        abridge_scan(g(k), f"{W}, {k}", P)

    # candidates from Block 1
    R.listed = []
    for r in cands1:
        c = Cand()
        c.id, c.line = r.id, r.line
        c.statement = (fval(r.f, "statement") or "").strip()
        c.source = (fval(r.f, "source") or "").strip()
        c.from_memory = yes(fval(r.f, "from_memory"))
        c.draft_claims = (fval(r.f, "draft_claims") or "").strip()
        where = f"{W}, candidate {c.id}"
        if not c.statement:
            P.err(where, "missing statement (the candidate as its own proponents would put it)")
        if not c.source:
            P.err(where, "missing source (where it came from and why it came forward)")
        if fval(r.f, "from_memory") is None:
            P.warn(where, "from_memory not stated; read as no")
        if not c.draft_claims:
            P.warn(where, "draft_claims not given")
        abridge_scan(c.statement, where + ", statement", P)
        abridge_scan(c.source, where + ", source", P)
        R.listed.append(c)
    R.listed.sort(key=lambda c: id_key(c.id))
    if len(R.listed) > 20:
        P.err(W, f"{len(R.listed)} candidates are listed; the Toolkit allows at most twenty. Keep the twenty that bear "
              "most directly on the primary and name the rest in left_off")
    R.cap_reached = bool(R.left_off) and R.left_off.lower().rstrip(".") not in ("none", "no", "-", "—")
    if R.cap_reached and len(R.listed) < 20:
        P.warn(f"{W}, left_off", f"names items left off at the cap, but only {len(R.listed)} candidates are listed; "
               "the cap is twenty")
    if not R.listed:
        R.halt = "silence"
        return R
    byid = {c.id: c for c in R.listed}

    # Block 2A: merges, then declarations
    b2a = M.get("2A")
    if not b2a:
        P.err("Block 2A", "not found. Stage 2a writes it between BEGIN LOOK BLOCK 2A and END LOOK BLOCK 2A")
        b2a = {"run": {}, "records": {}}
    W = "Block 2A"
    R.merges, R.kept_apart, merged_away = [], [], set()
    for v in (fval(b2a["run"], "merge") or []):
        if v.strip().lower().rstrip(".") in ("none", ""):
            continue
        m = re.match(r"^(.+?)\s+into\s+([A-Za-z]{1,3}\s?\d+)\s*(?:\|\s*(.*))?$", v, re.S | re.I)
        if not m:
            P.err(f"{W}, merge", f"cannot read '{v}'. Write: merge: S3 + S7 into S3 | reason")
            continue
        parts, target, reason = ids_in(m.group(1)), norm_id(m.group(2)), (m.group(3) or "").strip()
        bad = [x for x in parts + [target] if x not in byid]
        if bad:
            P.err(f"{W}, merge", f"unknown ID(s) {', '.join(bad)} in '{v}'")
            continue
        if target not in parts:
            P.err(f"{W}, merge", f"the target {target} must be one of the merged candidates in '{v}'")
            continue
        if not reason:
            P.err(f"{W}, merge", f"give the reason after '|' in '{v}'")
        R.merges.append((parts, target, reason))
        merged_away |= set(parts) - {target}
    for v in (fval(b2a["run"], "kept_apart") or []):
        if v.strip().lower().rstrip(".") in ("none", ""):
            continue
        ids, _, reason = v.partition("|")
        ids = ids_in(ids)
        bad = [x for x in ids if x not in byid]
        if bad:
            P.err(f"{W}, kept_apart", f"unknown ID(s) {', '.join(bad)}")
        if not reason.strip():
            P.err(f"{W}, kept_apart", f"give the reason after '|' in '{v}'")
        R.kept_apart.append((ids, reason.strip()))
    R.evaluated = [c for c in R.listed if c.id not in merged_away]
    recs2a = {rid: r for (kind, rid), r in b2a["records"].items() if kind == "candidate"}
    for rid in recs2a:
        if rid in merged_away:
            P.err(f"{W}, candidate {rid}", "this candidate was merged into another; remove its record or undo the merge")
        elif rid not in byid:
            P.err(f"{W}, candidate {rid}", "not listed in Block 1")
    for c in R.evaluated:
        where = f"{W}, candidate {c.id}"
        r = recs2a.get(c.id)
        c.raw = {}
        if r is None:
            P.err(where, "no record. Every candidate in Block 1 (unless merged) is declared")
            c.t = St("unavailable", f"{c.id} not declared")
            c.band = c.move = c.zero_reason = c.polarity = c.dir = c.directness_reason = ""
            c.a, c.another, c.undecided = St("unavailable", f"{c.id} not declared"), "", ""
            continue
        gf = lambda k: (fval(r.f, k) or "").strip()
        c.raw = {k: gf(k) for k in SPEC["2A"]["rec"]["candidate"]}
        for k in ("traction", "directness"):
            c.raw[k] = dec_point(c.raw[k])
        c.move, c.zero_reason, c.polarity = gf("move"), gf("zero_reason"), gf("polarity")
        c.directness_reason, c.another, c.undecided = gf("directness_reason"), gf("another_reading"), gf("undecided")
        c.band = gf("band").lower()
        c.t = parse_num(c.raw["traction"], where + ", traction", P)
        if c.band and c.band not in ("none", "weak", "some", "strong"):
            P.err(where + ", band", f"'{c.band}' must be none, weak, some, or strong")
        elif not c.band:
            P.err(where + ", band", "missing: choose the band first (none, weak, some, strong), then the value")
        if isinstance(c.t, F) and R.default_anchors and c.band in ("none", "weak", "some", "strong"):
            actual = band_of(c.t)
            if actual != c.band:
                rng = {"none": "0.00", "weak": "0.01 to 0.30", "some": "0.31 to 0.65", "strong": "0.66 to 1.00"}[c.band]
                P.err(where, f"traction {gf('traction')} is not in the band '{c.band}' ({rng}); "
                      f"it lies in '{actual}'. Change the band or the value")
        dirv = gf("direction").lower().rstrip(".")
        dirv = "" if dirv in ("—", "–", "-", "none", "n/a") else dirv
        if isinstance(c.t, F) and c.t == 0:
            if not c.zero_reason:
                P.err(where, "a 0.00 needs zero_reason: one line on why the item makes no difference either way")
            extra = [k for k in ("polarity", "direction", "directness", "directness_reason", "undecided")
                     if gf(k) and gf(k).lower() not in ("—", "–", "-", "none", "n/a")]
            if yes(c.another):
                extra.append("another_reading")
            if extra:
                P.err(where, "a 0.00 record carries only move, band, traction and zero_reason; remove "
                      + ", ".join(extra) + ". If the item bears in a direction, it is not 0.00")
            c.dir, c.a = None, None
        else:
            if c.zero_reason and isinstance(c.t, F):
                P.err(where, "zero_reason belongs only to a 0.00 record; remove it, or declare 0.00 if the item makes no difference")
            if not c.move:
                P.err(where, "missing move: one sentence on how much this candidate, if it holds, would alone move the primary under the bearing criterion")
            if not c.polarity:
                P.err(where, "missing polarity: one sentence on what it argues and whether that holds the primary up or pushes against it")
            if dirv in ("mixed",):
                P.err(where + ", direction", "write 'both', not 'mixed'")
            if dirv not in ("for", "against", "both"):
                if dirv != "mixed":
                    P.err(where + ", direction", "must be for, against, or both")
                c.dir = None
            else:
                c.dir = dirv
            c.a = parse_num(c.raw["directness"], where + ", directness", P)
            if not c.directness_reason:
                P.err(where, "missing directness_reason")
            if yes(c.another) and isinstance(c.t, F) and c.t > F("0.30"):
                P.warn(where, "bears only under another reading, but its traction is above the weak band; "
                       "such an item normally takes low traction")
            if c.undecided and not re.search(r"\bbetween\b|\bdirection\b", c.undecided, re.I):
                P.warn(where + ", undecided", "write: between <band> and <band> | why, or: direction | why")
        for k in ("move", "zero_reason", "polarity", "directness_reason", "another_reading", "undecided"):
            abridge_scan(gf(k), f"{where}, {k}", P)

    # classification (W1)
    for c in R.evaluated:
        if isinstance(c.t, St):
            c.cls = "unclassified"
        elif c.t <= R.tau:
            c.cls = "set aside"
            c.reason_class = "leftover" if c.t == 0 else "below threshold"
        else:
            c.cls = "kept"
    kept = [c for c in R.evaluated if c.cls == "kept"]

    # Block 2B
    b2b = M.get("2B")
    if not b2b:
        P.err("Block 2B", "not found. Stage 2b writes it between BEGIN LOOK BLOCK 2B and END LOOK BLOCK 2B")
        b2b = {"run": {}, "records": {}}
    W = "Block 2B"
    R.adequacy = (fval(b2b["run"], "adequacy") or "").strip()
    if not R.adequacy:
        P.err(f"{W}, adequacy", "missing: one or two sentences on how well this candidate list serves the look, and its limits")
    abridge_scan(R.adequacy, f"{W}, adequacy", P)
    recs2b = {rid: r for (kind, rid), r in b2b["records"].items() if kind == "candidate"}
    evid = {c.id: c for c in R.evaluated}
    for rid in recs2b:
        if rid not in evid:
            P.err(f"{W}, candidate {rid}", "not an evaluated candidate (not in Block 1, or merged away)")
    for c in R.evaluated:
        where = f"{W}, candidate {c.id}"
        r = recs2b.get(c.id)
        c.claims, c.doubt_note, c.reduction, c.reduction_reason = [], "", "minimum", ""
        if r is None:
            if c.cls == "kept":
                P.err(where, "no record. Every kept candidate lists the claims its bearing requires")
            continue
        if c.cls != "kept":
            P.note(f"{W}: the claims given for {c.id} are recorded but not used ({c.cls}).")
        c.doubt_note = (fval(r.f, "doubt_note") or "").strip()
        red = (fval(r.f, "reduction") or "minimum").strip()
        rk, _, rr = red.partition("|")
        rk = rk.strip().lower()
        if rk in ("minimum", "min", "default"):
            c.reduction = "minimum"
        elif rk in ("maximum", "max"):
            c.reduction, c.reduction_reason = "maximum", rr.strip()
            if not rr.strip():
                P.err(where + ", reduction", "the maximum rule (claims are alternatives) needs its reason after '|'")
        else:
            P.err(where + ", reduction", "write minimum (the default) or maximum | reason (when the claims are alternatives, any one of which would suffice)")
        for j, cl in enumerate(fval(r.f, "claim") or [], 1):
            parts = [x.strip() for x in cl.split("|")]
            if parts:
                parts[0] = dec_point(parts[0])
            cw = f"{where}, claim {j}"
            if len(parts) < 3:
                P.err(cw, f"cannot read '{cl[:80]}'. Write: claim: Stab | doubt category 1-8 | the claim")
                continue
            stab = parse_num(parts[0], cw + ", Stab", P)
            mcat = re.search(r"([1-8])", parts[1])
            cat = int(mcat.group(1)) if mcat else None
            if cat is None:
                P.err(cw, f"doubt category '{parts[1]}' must be a number from 1 to 8 (or P1 to P8)")
            text = " | ".join(parts[2:]).strip()
            if not text:
                P.err(cw, "the claim's text is missing")
            abridge_scan(text, cw, P)
            c.claims.append(dict(stab=stab, raw=parts[0], cat=cat, text=text))
        if c.cls == "kept" and not c.claims:
            P.err(where, "no claim listed. A kept candidate lists every claim its bearing requires, with its Stab")
        if c.cls == "kept" and not c.doubt_note:
            P.err(where, "missing doubt_note (how the doubt bears on this secondary's standing, or 'none raised')")
        abridge_scan(c.doubt_note, where + ", doubt_note", P)
    # open questions
    R.opens, R.open_merges = [], []
    orecs = [r for (kind, _), r in b2b["records"].items() if kind == "open"]
    none_line = (fval(b2b["run"], "open_questions") or "").strip().lower()
    for v in (fval(b2b["run"], "open_merge") or []):
        if v.strip().lower().rstrip(".") in ("none", ""):
            continue
        m = re.match(r"^(.+?)\s+into\s+([A-Za-z]{1,3}\s?\d+)\s*(?:\|\s*(.*))?$", v, re.S | re.I)
        if not m:
            P.err(f"{W}, open_merge", f"cannot read '{v}'. Write: open_merge: U2 + U4 into U2 | reason")
            continue
        parts, target, reason = ids_in(m.group(1)), norm_id(m.group(2)), (m.group(3) or "").strip()
        if not reason:
            P.err(f"{W}, open_merge", f"give the reason after '|' in '{v}'")
        R.open_merges.append((parts, target, reason))
    away = set()
    for parts, target, _ in R.open_merges:
        away |= set(parts) - {target}
    for r in sorted(orecs, key=lambda r: id_key(r.id)):
        q = OpenQ()
        q.id = r.id
        where = f"{W}, open {q.id}"
        if q.id in away:
            P.err(where, "this open question was merged into another; remove its record or undo the merge")
            continue
        gq = lambda k: (fval(r.f, k) or "").strip()
        t = gq("type").lower().rstrip(".")
        q.type = OPEN_TYPES.get(t)
        if not q.type:
            P.err(where + ", type", "must be clash, unsettled reading or contrast, or gap")
            q.type = t or "—"
        q.question, q.reason, q.concerns = gq("question"), gq("reason"), gq("concerns")
        q.band = gq("band").lower()
        if not q.question:
            P.err(where, "missing question")
        if not q.reason:
            P.err(where, "missing reason (why settling it would make a difference under the bearing criterion)")
        q.raw_w = dec_point(gq("weight"))
        q.o = parse_num(q.raw_w, where + ", weight", P)
        if isinstance(q.o, F) and q.o == 0:
            P.err(where + ", weight", "0.00 is not an open weight: an open question that could make no difference is not an open question")
        if q.band and q.band not in ("weak", "some", "strong"):
            P.err(where + ", band", "must be weak, some, or strong")
        if isinstance(q.o, F) and q.o > 0 and q.band in ("weak", "some", "strong") and R.default_anchors:
            if band_of(q.o) != q.band:
                P.err(where, f"open weight {gq('weight')} is not in the band '{q.band}'")
        if not q.band:
            P.err(where + ", band", "missing: choose the band first (weak, some, strong), then the value")
        refs = ids_in(q.concerns)
        for x in refs:
            base = re.match(r"^([A-Z]+\d+)", x)
            x = base.group(1) if base else x
            if x in evid and evid[x].cls == "set aside":
                P.err(where, f"concerns {x}, which is set aside. An open question never repeats a set-aside item")
            elif x not in evid and x not in byid and not x.startswith("U"):
                P.err(where + ", concerns", f"unknown ID {x}")
        for pat in EDGE_HINTS:
            if re.search(pat, q.question, re.I):
                P.warn(where, "the question may name the edge (a limit, never a row). If it does, remove it; "
                       "if it names one particular question, keep it")
                break
        for k in ("question", "reason", "concerns"):
            abridge_scan(gq(k), f"{where}, {k}", P)
        R.opens.append(q)
    if R.opens and none_line.startswith("none"):
        P.err(f"{W}, open_questions", "says none, but open questions are listed; remove the line or the records")
    if not R.opens and not none_line.startswith("none") and not any(r.id in away for r in orecs):
        P.err(W, "no open question is listed. If the look leaves none, write the line: open_questions: none")
    for c in R.evaluated:
        if c.undecided:
            hit = [q for q in R.opens if q.type == "unsettled reading or contrast" and c.id in
                   [re.match(r"^([A-Z]+\d+)", x).group(1) for x in ids_in(q.concerns) if re.match(r"^([A-Z]+\d+)", x)]]
            if not hit:
                P.err(f"Block 2A, candidate {c.id}", "is marked undecided (between two bands, or on its direction), so Block 2B "
                      f"needs an open question of type 'unsettled reading or contrast' with concerns: {c.id}")

    # Block X
    R.x = None
    bx = M.get("X")
    if R.extended:
        W = "Block X"
        if not bx:
            P.err(W, "not found. Extended is on, so Stage 2X writes it between BEGIN LOOK BLOCK X and END LOOK BLOCK X")
            bx = {"run": {}, "records": {}}
        recsx = {rid: r for (kind, rid), r in bx["records"].items() if kind == "candidate"}
        for c in R.evaluated:
            r = recsx.get(c.id)
            c.overlap = c.self_share = None
            c.overlap_reason = c.self_share_reason = ""
            if c.cls != "kept":
                continue
            where = f"{W}, candidate {c.id}"
            if r is None:
                P.err(where, "no record. With Extended on, every kept candidate has overlap and self_share")
                c.overlap = St("unavailable", f"{c.id} topical overlap not declared")
                c.self_share = St("unavailable", f"{c.id} self-pointing share not declared")
                continue
            c.overlap = parse_num(dec_point(fval(r.f, "overlap")), where + ", overlap", P)
            c.self_share = parse_num(dec_point(fval(r.f, "self_share")), where + ", self_share", P)
            c.overlap_reason = (fval(r.f, "overlap_reason") or "").strip()
            c.self_share_reason = (fval(r.f, "self_share_reason") or "").strip()
            if not c.overlap_reason:
                P.err(where, "missing overlap_reason")
            if not c.self_share_reason:
                P.err(where, "missing self_share_reason")
        for rid in recsx:
            if rid not in evid or evid[rid].cls != "kept":
                P.warn(f"{W}, candidate {rid}", "not a kept candidate; its Extended inputs are not used")
        x = dict()
        ufig = (fval(bx["run"], "adequacy_figure") or "").strip()
        x["u_reading"] = (fval(bx["run"], "adequacy_reading") or "").strip()
        if ufig and ufig.lower() not in ("none", "not declared"):
            x["u"] = parse_num(dec_point(ufig), f"{W}, adequacy_figure", P)
        else:
            x["u"] = St("not applicable", "no base figure declared")
        ro = {}
        for v in (fval(bx["run"], "readout") or []):
            parts = [p.strip() for p in v.split("|")]
            if len(parts) < 3:
                P.err(f"{W}, readout", f"cannot read '{v[:60]}'. Write: readout: name | value | reason")
                continue
            name = norm_key(parts[0])
            if name not in dict(READOUTS):
                P.err(f"{W}, readout", f"unknown readout '{parts[0]}'. Names: " + ", ".join(k for k, _ in READOUTS))
                continue
            ro[name] = (parse_num(dec_point(parts[1]), f"{W}, readout {name}", P), " | ".join(parts[2:]))
        for k, _ in READOUTS:
            if k not in ro:
                P.err(f"{W}, readout", f"missing readout '{k}'")
                ro[k] = (St("unavailable", f"readout {k} not declared"), "")
        x["readouts"] = ro
        R.x = x
    elif bx:
        P.warn("Block X", "Extended is off, so Block X is not used")

    # Block 4
    R.b4 = None
    b4 = M.get("4")
    if final:
        W = "Block 4"
        if not b4:
            P.err(W, "not found. Stage 4 writes it between BEGIN LOOK BLOCK 4 and END LOOK BLOCK 4")
        else:
            run4 = b4["run"]
            g4 = lambda k: (fval(run4, k) or "").strip()
            y = g4("yield").rstrip(".")
            match = [Y for Y in YIELDS if Y.lower() == y.lower()]
            if not match:
                P.err(f"{W}, yield", f"'{y}' must be exactly one of: " + ", ".join(YIELDS))
            b = dict(yield_=match[0] if match else y)
            for k in ("yield_reason", "summary_note", "take_bears", "take_open", "take_claims", "take_recap",
                      "decide_accept", "decide_again", "decide_down", "closing"):
                b[k] = g4(k)
                if not b[k]:
                    P.err(f"{W}, {k}", "missing")
                abridge_scan(b[k], f"{W}, {k}", P)
            b["next_steps"] = [s.strip() for s in (fval(run4, "next_step") or []) if s.strip()]
            marks = {}
            for v in (fval(run4, "checklist") or []):
                parts = [p.strip() for p in v.split("|")]
                mnum = re.match(r"^(\d+)", parts[0]) if parts else None
                if not mnum or len(parts) < 2:
                    P.err(f"{W}, checklist", f"cannot read '{v[:60]}'. Write: checklist: item number | done or not done | note")
                    continue
                n = int(mnum.group(1))
                state = parts[1].lower()
                if state not in ("done", "not done"):
                    P.err(f"{W}, checklist {n}", "write done or not done")
                marks[n] = (state, " | ".join(parts[2:]))
            if "Run Checklist" in R.options:
                for n, scope in CHECK_SCOPE.items():
                    if scope in ("runner", "both") and n not in marks:
                        P.err(f"{W}, checklist", f"item {n} needs the runner's mark")
            b["checklist"] = marks
            R.b4 = b
    return R


# ======================================================================= computing
def compute(R):
    """Every Worksheet value (W1-W8, and X1-X3 with Extended on), from the run's inputs."""
    V = {}
    ev = R.evaluated
    N = len(ev)
    kept = [c for c in ev if c.cls == "kept"]
    aside = [c for c in ev if c.cls == "set aside"]
    uncl = [c for c in ev if c.cls == "unclassified"]
    m, k = len(kept), len(aside)
    p = len(R.opens)
    case4 = bool(uncl)
    V.update(N=N, m=m, k=k, p=p, kept=kept, aside=aside, uncl=uncl, case4=case4)
    V["k_leftover"] = sum(1 for c in aside if c.reason_class == "leftover")
    V["k_below"] = sum(1 for c in aside if c.reason_class == "below threshold")
    uncl_st = St("unavailable", "kept set not determined: traction unavailable for " + ", ".join(c.id for c in uncl)) if case4 else None

    # W2
    if N == 0:
        V["rho"] = St("undefined", "N = 0")
    elif case4:
        V["rho"] = uncl_st
    else:
        V["rho"] = F(k, N)

    # W3, W4 (domain gate first: nothing kept means undefined, whatever the inputs)
    if case4:
        V["abar"] = V["tbar"] = V["ES"] = uncl_st
    elif m == 0:
        V["abar"] = V["tbar"] = nothing_kept()
        V["ES"] = St("undefined", shown=ALL_SET_ASIDE)
    else:
        avals = [c.a if c.a is not None else St("unavailable", f"{c.id} directness missing") for c in kept]
        s = combine(*avals)
        V["abar"] = s if s else sum(avals, F(0)) / m
        V["tbar"] = sum((c.t for c in kept), F(0)) / m
        s = combine(V["abar"], V["tbar"])
        V["ES"] = s if s else clamp(F(2, 5) * V["abar"] + F(3, 5) * V["tbar"], F(0), F(1))
    ES = V["ES"]
    if isinstance(ES, F):
        V["band"] = ("high engagement" if ES >= F(3, 4) else "moderate engagement" if ES >= F(1, 2)
                     else "low engagement" if ES >= F(1, 4) else "no band (the value is reported alone)")
    else:
        V["band"] = None

    # W5 (domain gate first for θ and the combined score)
    ows = [q.o for q in R.opens]
    s = combine(*ows)
    V["O"] = s if s else sum(ows, F(0))
    if case4:
        V["E"] = uncl_st
        V["theta"] = V["est"] = V["CS"] = combine(uncl_st, V["O"] if isinstance(V["O"], St) else None)
    elif m == 0:
        V["E"] = F(0)
        V["theta"] = V["est"] = V["CS"] = nothing_kept()
    else:
        V["E"] = sum((c.t for c in kept), F(0))
        if isinstance(V["O"], St):
            V["theta"] = V["est"] = V["O"]
            V["CS"] = combine(V["O"], ES)
        else:
            V["theta"] = F(0) if p == 0 else V["O"] / (V["E"] + V["O"])
            V["est"] = 1 - V["theta"]
            if isinstance(ES, St):
                V["CS"] = ES
            else:
                V["prod"] = ES * V["est"]
                V["CS"] = dsqrt(V["prod"])

    # W6
    for c in kept:
        if not c.claims:
            c.stab_i = St("unavailable", f"{c.id} has no required claim listed")
        else:
            s = combine(*[cl["stab"] for cl in c.claims])
            if s:
                c.stab_i = s
            else:
                vals = [cl["stab"] for cl in c.claims]
                c.stab_i = min(vals) if c.reduction == "minimum" else max(vals)
    if case4:
        V["Sbar"] = V["lowest"] = V["shaky"] = uncl_st
        V["lowest_ids"] = []
    elif m == 0:
        V["Sbar"] = V["lowest"] = V["shaky"] = nothing_kept()
        V["lowest_ids"] = []
    else:
        s = combine(*[c.stab_i for c in kept])
        if s:
            V["Sbar"] = V["lowest"] = V["shaky"] = St("unavailable", *s.causes)
            V["lowest_ids"] = []
        else:
            vals = [c.stab_i for c in kept]
            V["Sbar"] = F(0) if any(v == 0 for v in vals) else F(m) / sum((1 / v for v in vals), F(0))
            V["lowest"] = min(vals)
            V["lowest_ids"] = [c.id for c in kept if c.stab_i == V["lowest"]]
            sh = {d: sum((c.t for c in kept if c.dir == d and c.stab_i < F(1, 2)), F(0)) for d in ("for", "against", "both")}
            sh["total"] = sum((sh[d] for d in ("for", "against", "both")), F(0))
            sh["of_E"] = sh["total"] / V["E"]
            V["shaky"] = sh
    V["shaky_count"] = sum(1 for c in kept for cl in c.claims if isinstance(cl["stab"], F) and cl["stab"] < F(1, 2))
    V["no_stab"] = sum(1 for c in kept for cl in c.claims if isinstance(cl["stab"], St))
    V["low20"] = any(isinstance(cl["stab"], F) and cl["stab"] < F(1, 5) for c in kept for cl in c.claims)
    V["weak_kept"] = [c.id for c in kept if isinstance(c.t, F) and c.t <= F("0.30")]

    # W7
    if case4:
        V["tally"] = uncl_st
    else:
        V["tally"] = {d: (sum(1 for c in kept if c.dir == d), sum((c.t for c in kept if c.dir == d), F(0)))
                      for d in ("for", "against", "both")}

    # What a yield does not confirm (Toolkit, Yield): the Recap take must say so
    V["recap_shaky"] = isinstance(V["shaky"], dict) and V["shaky"]["of_E"] >= F(1, 2)
    t = V["tally"]
    if isinstance(t, dict):
        f_, a_ = t["for"][1], t["against"][1]
        V["recap_close"] = f_ > 0 and a_ > 0 and min(f_, a_) >= F(3, 4) * max(f_, a_)
    else:
        V["recap_close"] = False

    # Extended
    if R.extended:
        x = R.x
        if case4:
            V["X1"] = V["X2"] = uncl_st
        elif m == 0:
            V["X1"] = V["X2"] = nothing_kept()
        else:
            ov = [c.overlap for c in kept]
            if m == 1:
                V["X1"] = St("undefined", "one kept secondary: no others to compare with")
            else:
                s = combine(*ov)
                V["X1"] = s if s else sum(ov, F(0)) / m
            ss = [c.self_share for c in kept]
            s = combine(*ss)
            V["X2"] = s if s else sum((c.t * c.self_share for c in kept), F(0)) / V["E"]
        V["X2o"] = V["X2"] if isinstance(V["X2"], St) else 1 - V["X2"]
        s = combine(x["u"], V["rho"])
        V["X3"] = s if s else clamp(x["u"] + F(1, 20) * V["rho"], F(1, 4), F(9, 10))
        V["X3_raised"] = isinstance(V["X3"], F) and x["u"] + F(1, 20) * V["rho"] < F(1, 4)
        V["X3_lowered"] = isinstance(V["X3"], F) and x["u"] + F(1, 20) * V["rho"] > F(9, 10)
    V["W8"] = w8(R, V)
    return V


def w8(R, V):
    """W8: recompute from the raw input strings with a separate decimal routine."""
    rows = []
    with localcontext() as ctx:
        ctx.prec = 50

        def dnum(s):
            s = dec_point((s or "").strip())
            m = re.match(r"^(-?\d*\.?\d+)", s)
            return D(m.group(1)) if m and not s.lower().startswith("unavailable") else None
        tau = to_d(R.tau)
        ts, as_, stabs = [], [], []
        ok = True
        for c in R.evaluated:
            t = None if isinstance(c.t, St) else dnum(c.raw.get("traction"))
            if t is None:
                ok = False
                break
            if t > tau:
                ts.append(t)
                as_.append(None if isinstance(c.a, St) else dnum(c.raw.get("directness")))
                ss = [None if isinstance(cl["stab"], St) else dnum(cl["raw"]) for cl in c.claims]
                if not ss or any(x is None for x in ss):
                    stabs.append(None)
                else:
                    stabs.append(min(ss) if c.reduction == "minimum" else max(ss))
        os_ = [None if isinstance(q.o, St) else dnum(q.raw_w) for q in R.opens]
        rec = {}
        if all(o is not None for o in os_):
            rec["O"] = sum(os_) if os_ else D(0)
        if ok and ts:
            mm = D(len(ts))
            if all(a is not None for a in as_):
                rec["abar"] = sum(as_) / mm
            rec["tbar"] = sum(ts) / mm
            if "abar" in rec:
                es = D("0.40") * rec["abar"] + D("0.60") * rec["tbar"]
                rec["ES"] = min(max(es, D(0)), D(1))
            rec["E"] = sum(ts)
            if "O" in rec:
                rec["theta"] = rec["O"] / (rec["E"] + rec["O"]) if os_ else D(0)
                if "ES" in rec:
                    rec["CS"] = (rec["ES"] * (1 - rec["theta"])).sqrt()
            if all(s is not None for s in stabs):
                rec["Sbar"] = D(0) if any(s == 0 for s in stabs) else mm / sum(1 / s for s in stabs)
        elif ok and not ts:
            rec["E"] = D(0)
        for key, label in [("abar", "ā"), ("tbar", "t̄"), ("ES", "engagement score"), ("E", "E"), ("O", "O"),
                           ("theta", "θ"), ("CS", "combined score"), ("Sbar", "overall claim stability")]:
            reported = V.get(key)
            again = rec.get(key)
            if isinstance(reported, St):
                agree = again is None
                rows.append((label, str(reported), "status confirmed: no value from the raw inputs" if agree else plain(again), agree))
            elif again is None:
                rows.append((label, full(reported), "no value recomputed", False))
            else:
                agree = abs(to_d(reported) - again) < D("1e-30")
                rows.append((label, full(reported), full(again), agree))
    return rows


# ======================================================================= rendering helpers
def cell(s):
    s = (s or "").strip()
    if not s:
        return "—"
    return re.sub(r"\s*\n+\s*", " ", s).replace("|", "\\|")


def para(s):
    return (s or "").strip()


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(["---"] * len(head)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(cell(str(x)) for x in r) + " |")
    return out


def stage4_slot(text, final, what):
    if final:
        return para(text)
    return f"*(Written in Stage 4: {what}.)*"


def yield_line(R, V, label):
    t = V["tally"]
    if isinstance(t, St):
        est = "established: unavailable"
    else:
        est = f"established: for {d2(t['for'][1])}, against {d2(t['against'][1])}"
        if t["both"][0]:
            est += f", both {d2(t['both'][1])}"
    o = d2(V["O"]) if not isinstance(V["O"], St) else str(V["O"])
    th = d3(V["theta"]) if not isinstance(V["theta"], St) else (V["theta"].shown or V["theta"].kind)
    return f"{label} — {est}; open {o} (θ {th}; m {V['m']}, p {V['p']})."


def displayed_line(V):
    sh = V["shaky"]
    sh_s = d3(sh["of_E"]) + " of E" if isinstance(sh, dict) else str(sh)
    return (f"ρ {d3(V['rho'])}; ES {d3(V['ES'])}; θ {d3(V['theta'])}; CS {d3(V['CS'])}; "
            f"S̄ {d3(V['Sbar'])}; shaky share {sh_s}")


def es_text(V):
    ES = V["ES"]
    if isinstance(ES, St):
        return str(ES)
    s = d3(ES)
    if rnd(ES, 3) in (D("0.750"), D("0.500"), D("0.250")) and ES not in (F(3, 4), F(1, 2), F(1, 4)):
        s += f" (recorded value {short(ES)}; the band is read from the recorded value)"
    return s


def dir_word(c):
    return c.dir or "—"


def recap_notes(V):
    """What the Recap take must say plainly (Toolkit, Yield: What a yield does not confirm)."""
    notes = []
    if V.get("recap_close"):
        t = V["tally"]
        notes.append(f"for and against are close (for {d2(t['for'][1])}, against {d2(t['against'][1])}: the smaller is at "
                     "least three-quarters of the larger), so a settled yield would be settled about a standoff, "
                     "not a confirmation of the primary")
    if V.get("recap_shaky"):
        notes.append(f"the shaky share is {d3(V['shaky']['of_E'])} of E (0.50 or more), so what is established would be "
                     "established only if doubtful claims hold")
    return notes


# ======================================================================= rendering
def render(R, V, P, mode="stage3", force=False):
    final = mode == "final"
    compact = mode == "compact"
    light = "Light Output" in R.options and not compact
    L = []
    add = L.append
    title = "complete run record" if final else ("computed output, compact (Stage 3)" if compact else "computed output (Stage 3)")
    add(f"# Expressionalism Toolkit: one look, {title}")
    add("")
    if not final:
        add("*Every table and value below was computed by look.py from the runner's blocks. "
            "The runner writes the prose slots in Stage 4. Do not retype or change any value.*")
        add("")

    # ---- Header
    add("## Header")
    add("")
    add("**Primary:**")
    add("")
    for ln in R.primary.split("\n"):
        add("> " + ln if ln.strip() else ">")
    add("")
    hdr = [
        ("How the primary is recorded", R.primary_record),
        ("Media", R.media),
        ("Bearing criterion", f"holding the primary up means {R.holding_up.rstrip('.')}; "
                              f"pushing against it means {R.pushing_against.rstrip('.')}."),
        ("Data Type", R.data_type + (f" ({R.data_type_reason.rstrip('.')})" if R.data_type_reason else "")),
        ("Options in force", ", ".join(R.options) if R.options else "none"),
        ("Extended", "on" if R.extended else "off"),
        ("Traction anchors", "default (the Toolkit's bands)" if R.default_anchors else R.anchors),
        ("Threshold τ", plain(to_d(R.tau))),
        ("Computation method", "calculation script look.py: exact rational arithmetic; square root to 50 significant "
                               "digits; every threshold comparison exact"
                               + ("; computed with --force despite input problems listed in the Run Record" if force else "")),
        ("Tools used in the run", R.tools_used),
        ("Rerun", R.rerun),
    ]
    for k_, v_ in hdr:
        add(f"- **{k_}:** {para(v_) or '—'}")
    add("")

    # ---- Run Record
    add("## Run Record")
    add("")
    add(f"- **Evaluated (N):** {V['N']}")
    add(f"- **Kept (m):** {V['m']}" + (" (the kept set is not determined: an item is unclassified)" if V["case4"] else ""))
    add(f"- **Set aside (k):** {V['k']} (leftover {V['k_leftover']}; below threshold {V['k_below']})")
    add(f"- **Unclassified:** {len(V['uncl'])}" + (" (" + ", ".join(c.id for c in V["uncl"]) + ")" if V["uncl"] else ""))
    add(f"- **Set-aside share ρ:** {d3(V['rho'])}")
    add(f"- **Open questions (p):** {V['p']}; **total open weight O:** {d2(V['O']) if not isinstance(V['O'], St) else V['O']}")
    if R.cap_reached:
        add(f"- **Candidate cap:** the cap of twenty was reached; left off: {para(R.left_off)}")
    add(f"- **Counting convention:** {para(R.counting)}")
    if R.merges:
        for parts, target, reason in R.merges:
            add(f"- **Merge:** {' + '.join(parts)} into {target}: {reason}")
    else:
        add("- **Merges:** none")
    for ids, reason in R.kept_apart:
        add(f"- **Kept apart:** {', '.join(ids)}: {reason}")
    for parts, target, reason in R.open_merges:
        add(f"- **Open-question merge:** {' + '.join(parts)} into {target}: {reason}")
    add(f"- **Coverage, holding it up:** {para(R.coverage_for)}")
    add(f"- **Coverage, pushing against it:** {para(R.coverage_against)}")
    add(f"- **Equity check:** {para(R.equity)}")
    add(f"- **User instruction that narrowed the list:** {para(R.narrowed)}")
    add(f"- **Adequacy note:** {para(R.adequacy)}")
    if force and P.errors:
        add("- **Input problems left unresolved (computed with --force):**")
        for e in P.errors:
            add(f"  - {e}")
    add("")

    # ---- Summary
    add("## Summary")
    add("")
    if final and R.b4:
        add(f"**{yield_line(R, V, R.b4['yield_'])}**")
        add("")
        add(f"*Rationale:* {para(R.b4['yield_reason'])}")
    else:
        add(f"**Yield:** declared by the runner in Stage 4, and printed on this line: "
            f"“{yield_line(R, V, '[yield]')}”")
    add("")
    ES = V["ES"]
    if isinstance(ES, St):
        add(f"- **Engagement score:** {ES}")
    else:
        add(f"- **Engagement score:** {es_text(V)}, {V['band']} (provisional bands). "
            f"ES = 0.40 × ā + 0.60 × t̄ = 0.40 × {short(V['abar'])} + 0.60 × {short(V['tbar'])} = "
            f"{short(F(2, 5) * V['abar'])} + {short(F(3, 5) * V['tbar'])} = {short(ES)}. "
            "It measures how directly and how strongly the kept secondaries engage the primary, for or against; "
            "not whether the primary holds up.")
    add(f"- **Totals:** E {d2(V['E']) if not isinstance(V['E'], St) else V['E']} (m {V['m']}); "
        f"O {d2(V['O']) if not isinstance(V['O'], St) else V['O']} (p {V['p']}); open share θ {d3(V['theta'])}; "
        f"established share 1 − θ {d3(V['est'])}. E totals the bearing the kept secondaries would have if they hold; "
        "whether they hold is claim stability.")
    if isinstance(V["CS"], St):
        add(f"- **Combined score:** {V['CS']}")
    else:
        add(f"- **Combined score:** {d3(V['CS'])} = √(ES × (1 − θ)) = √({short(ES)} × {short(V['est'])}) = "
            f"√{short(V['prod'])} = {short(V['CS'])}. It joins engagement with the established share; "
            "it is direction-neutral and is not the yield.")
    low = V["lowest"]
    low_s = f"{d2(low)} ({', '.join(V['lowest_ids'])})" if isinstance(low, F) else str(low)
    add(f"- **Overall claim stability:** {d3(V['Sbar'])}; lowest Stabᵢ {low_s}; Shaky claims {V['shaky_count']}"
        + (f"; claims without a Stab {V['no_stab']}" if V["no_stab"] else "")
        + ". Reported beside the combined score; it never multiplies or discounts it.")
    sh = V["shaky"]
    if isinstance(sh, dict):
        add(f"- **Shaky share:** for {d2(sh['for'])}, against {d2(sh['against'])}, both {d2(sh['both'])}; "
            f"total {d2(sh['total'])}, which is {d3(sh['of_E'])} of E.")
    else:
        add(f"- **Shaky share:** {sh}")
    t = V["tally"]
    if isinstance(t, St):
        add(f"- **Direction tally:** {t}")
    else:
        add(f"- **Direction tally:** for {t['for'][0]} (Σ {d2(t['for'][1])}); against {t['against'][0]} "
            f"(Σ {d2(t['against'][1])}); both {t['both'][0]} (Σ {d2(t['both'][1])}). A tally, not a weighing of evidence.")
    zeros = [c for c in R.evaluated if isinstance(c.t, F) and c.t == 0]
    if zeros:
        add("- **Declared 0.00:** " + "; ".join(f"{c.id}, {c.zero_reason.rstrip('.')}" for c in zeros) + ".")
    else:
        add("- **Declared 0.00:** none")
    if V["low20"] or V["weak_kept"]:
        why = []
        if V["low20"]:
            why.append("a required claim's Stab is below 0.20")
        if V["weak_kept"]:
            why.append("kept secondaries bearing only weakly: " + ", ".join(V["weak_kept"]))
        add(f"- **Reading note:** {'; '.join(why)}. Read the lowest Stabᵢ, the Shaky count and the shaky share "
            "ahead of overall claim stability.")
    for n_ in recap_notes(V):
        add(f"- **Recap note:** {n_}. The Recap take says so plainly.")
    add("")
    add(stage4_slot(R.b4["summary_note"] if final and R.b4 else "", final,
                    "one or two sentences on engagement, direction, and what stays open"))
    add("")

    # ---- What Bears on It
    kept = V["kept"]
    add("## What Bears on It")
    add("")
    if not kept:
        add("No secondary is kept." + (" The kept set is not determined." if V["case4"] else ""))
    elif light:
        for c in kept:
            src = c.source + (" (from memory, unretrieved)" if c.from_memory else "")
            add(f"**{c.id}** ({dir_word(c)}; traction {d2(c.t)}, {band_of(c.t)}; directness {d2(c.a) if isinstance(c.a, F) else c.a}). "
                f"{para(c.statement)} *Source:* {para(src)} *Traction:* {para(c.move)} *Direction:* {para(c.polarity)} "
                f"*Directness:* {para(c.directness_reason)}"
                + (f" *Bears under another reading:* {para(c.another)}" if yes(c.another) else "")
                + (f" *Undecided:* {para(c.undecided)}" if c.undecided else ""))
            add("")
    elif compact:
        L += table(["ID", "Secondary (proponent statement)", "Direction", "Traction", "Directness"],
                   [[c.id, c.statement + (" [bears under another reading]" if yes(c.another) else ""), dir_word(c),
                     d2(c.t), d2(c.a) if isinstance(c.a, F) else str(c.a)] for c in kept])
    else:
        rows = []
        for c in kept:
            src = c.source + (" (from memory, unretrieved)" if c.from_memory else "")
            rat = f"Traction: {c.move} Direction: {c.polarity} Directness: {c.directness_reason}"
            if yes(c.another):
                rat += f" Bears under another reading: {c.another}"
            if c.undecided:
                rat += f" Undecided: {c.undecided}"
            rows.append([c.id, c.statement, src, dir_word(c), d2(c.t), d2(c.a) if isinstance(c.a, F) else str(c.a), rat])
        L += table(["ID", "Secondary (proponent statement)", "Sourcing note", "Direction", "Traction", "Directness", "Rationale"], rows)
    add("")

    # ---- Set Aside
    add("## Set Aside")
    add("")
    aside = V["aside"]
    if not aside:
        add("Nothing set aside (ρ = 0); no leftover is required." if not V["case4"] else "Nothing set aside among the classified items.")
    else:
        def reason(c):
            if c.reason_class == "leftover":
                return c.zero_reason
            return (f"Set aside by the threshold setting (τ = {plain(to_d(R.tau))}), not by a judgment of no difference; "
                    f"declared direction {dir_word(c)}.")
        if light:
            for c in aside:
                add(f"**{c.id}** (recorded traction {d2(c.t)}; {c.reason_class}). {para(c.statement)} *Reason:* {para(reason(c))}")
                add("")
        else:
            L += table(["ID", "Item", "Recorded traction", "Reason class", "Reason"],
                       [[c.id, c.statement, d2(c.t), c.reason_class, reason(c)] for c in aside])
        add("")
        add("Set-aside items enter no score or total; they register only through ρ and this table.")
    for c in V["uncl"]:
        add("")
        add(f"Unclassified: **{c.id}**, {para(c.statement)} Traction {c.t}. It remains counted in N.")
    add("")

    # ---- What Stays Open
    add("## What Stays Open")
    add("")
    if not R.opens:
        add("No open questions listed.")
    elif light:
        for q in R.opens:
            add(f"**{q.id}** ({q.type}; open weight {d2(q.o) if isinstance(q.o, F) else q.o}). {para(q.question)} "
                f"*Reason:* {para(q.reason)} *Concerns:* {para(q.concerns) or 'none'}")
            add("")
    else:
        L += table(["ID", "Type", "Open question", "Open weight", "Reason", "Cross-reference"],
                   [[q.id, q.type, q.question, d2(q.o) if isinstance(q.o, F) else str(q.o), q.reason, q.concerns or "none"]
                    for q in R.opens])
    add("")

    # ---- Checking the Claims
    add("## Checking the Claims")
    add("")
    if not kept:
        add("No kept secondary, so no claim is checked.")
    else:
        rows = []
        for c in kept:
            for cl in c.claims:
                if compact and not (isinstance(cl["stab"], F) and cl["stab"] < F(1, 2)):
                    continue
                stab = d2(cl["stab"]) if isinstance(cl["stab"], F) else str(cl["stab"])
                shaky = "Shaky" if isinstance(cl["stab"], F) and cl["stab"] < F(1, 2) else ("—" if isinstance(cl["stab"], St) else "no")
                cat = f"{DOUBT[cl['cat']]} (P{cl['cat']})" if cl["cat"] else "—"
                rows.append([f"{c.id} ({dir_word(c)})", cl["text"], cat, stab, shaky, c.doubt_note])
            if not c.claims:
                rows.append([f"{c.id} ({dir_word(c)})", "no claim listed", "—", "unavailable", "—", c.doubt_note])
        if compact:
            add("Shaky claims only (Stab below 0.50):" if rows else "No Shaky claim.")
            add("")
            if rows:
                L += table(["Secondary (direction)", "Claim", "Doubt category", "Stab", "Shaky", "Note"], rows)
        elif light:
            for r_ in rows:
                add(f"**{r_[0]}**: {r_[1]} Doubt category: {r_[2]}. Stab {r_[3]} ({r_[4]}). Note: {r_[5]}")
                add("")
        else:
            L += table(["Secondary (direction)", "Claim", "Doubt category", "Stab", "Shaky", "Note"], rows)
        add("")
        add("- **Stabᵢ per kept secondary:** " + "; ".join(
            f"{c.id} {d2(c.stab_i) if isinstance(c.stab_i, F) else c.stab_i}"
            + (" (maximum rule: " + c.reduction_reason + ")" if c.reduction == "maximum" else "") for c in kept))
        add(f"- **Overall claim stability:** {d3(V['Sbar'])}")
        add(f"- **Lowest Stabᵢ:** {low_s}")
        add(f"- **Shaky claims:** {V['shaky_count']}" + (f" (claims without a Stab: {V['no_stab']})" if V["no_stab"] else ""))
        if isinstance(sh, dict):
            add(f"- **Shaky share:** for {d2(sh['for'])}, against {d2(sh['against'])}, both {d2(sh['both'])}; "
                f"total {d2(sh['total'])} = {d3(sh['of_E'])} of E")
        else:
            add(f"- **Shaky share:** {sh}")
    add("")

    # ---- Calculation Record
    if not compact:
        add("## Calculation Record")
        add("")
        add("**(A) Settings**")
        add("")
        add(f"- τ = {plain(to_d(R.tau))}; traction anchors: {'default' if R.default_anchors else R.anchors}.")
        maxes = [c.id for c in kept if c.reduction == "maximum"]
        add("- Claim-reduction rule: minimum (Stabᵢ is the lowest Stab of a secondary's required claims)"
            + (f"; maximum declared for {', '.join(maxes)} (alternatives)" if maxes else "") + ".")
        add(f"- Counting convention: {para(R.counting)}")
        add(f"- Options: {', '.join(R.options) if R.options else 'none'}; Extended {'on' if R.extended else 'off'}.")
        add("- Computation: look.py; declared values read as exact decimals; exact fractions for every "
            "rational step; square root by decimal arithmetic at 50 significant digits; every comparison with a threshold "
            "or cut-point made on exact recorded values (a value equal to a threshold does not exceed it).")
        add("- Display: computed values, θ included, to three decimals, half away from zero, in the yield line as "
            "everywhere; sums of declared values (E, O, the tally, the shaky-share sums) to two decimals, which are exact; "
            "full precision below, cut at twelve decimals and marked “…”.")
        add(f"- Input fingerprint: {R.fingerprint} (SHA-256 of the parsed inputs; the same inputs give the same fingerprint).")
        add("")
        add("**(B) Inputs at full precision**")
        add("")
        rows = []
        for c in R.evaluated:
            if c.cls == "kept":
                use = "kept"
            elif c.cls == "set aside":
                use = f"not used: set aside ({c.reason_class})"
            else:
                use = "unclassified"
            stabs = ", ".join((cl["raw"] or "—") for cl in c.claims) or "—"
            ext = ""
            if R.extended and c.cls == "kept":
                ext = f"overlap {c.overlap if isinstance(c.overlap, St) else d2(c.overlap)}; self-pointing share {c.self_share if isinstance(c.self_share, St) else d2(c.self_share)}"
            rows.append([c.id, c.raw.get("traction") or str(c.t), c.dir or "—",
                         (c.raw.get("directness") or "—") if c.dir else "—", stabs] + ([ext or "—"] if R.extended else []) + [use])
        L += table(["ID", "Traction", "Direction", "Directness", "Stab of each claim"] + (["Extended inputs"] if R.extended else []) + ["Use"], rows)
        add("")
        if R.opens:
            L += table(["ID", "Type", "Open weight"], [[q.id, q.type, d2(q.o) if isinstance(q.o, F) else str(q.o)] for q in R.opens])
        else:
            add("Open weights: none (no open questions).")
        if R.extended:
            add("")
            add(f"Numerical adequacy figure, base u: {d2(R.x['u']) if isinstance(R.x['u'], F) else R.x['u']}"
                + (f" (reading: {R.x['u_reading']})" if R.x['u_reading'] else "")
                + "; a shortfall figure: higher means the list falls further short.")
        add("")
        add("**(C) Worksheet**")
        add("")
        w1 = ", ".join(f"{c.id} {'kept' if c.cls == 'kept' else (c.reason_class if c.cls == 'set aside' else 'unclassified')}"
                       for c in R.evaluated)
        add(f"- **W1. Threshold check** (τ = {plain(to_d(R.tau))}): {w1}. N = {V['N']}, m = {V['m']}, k = {V['k']}, "
            f"unclassified = {len(V['uncl'])}, p = {V['p']}.")
        add(f"- **W2. Set-aside share:** ρ = k/N = {V['k']}/{V['N']} = {full(V['rho'])}" if not isinstance(V["rho"], St)
            else f"- **W2. Set-aside share:** ρ {V['rho']}")
        if isinstance(V["abar"], St) or isinstance(V["tbar"], St):
            add(f"- **W3. Kept-set means:** ā {V['abar']}; t̄ {V['tbar']}")
        else:
            add(f"- **W3. Kept-set means:** ā = ({' + '.join(c.raw.get('directness') for c in kept)})/{V['m']} = {full(V['abar'])}; "
                f"t̄ = ({' + '.join(c.raw.get('traction') for c in kept)})/{V['m']} = {full(V['tbar'])}")
        if isinstance(ES, St):
            add(f"- **W4. Engagement score:** {ES}")
        else:
            add(f"- **W4. Engagement score:** ES = clamp(0.40 × {full(V['abar'])} + 0.60 × {full(V['tbar'])}, 0, 1) = "
                f"{full(F(2, 5) * V['abar'])} + {full(F(3, 5) * V['tbar'])} = {full(ES)}; band: {V['band']} "
                "(read from the recorded value; provisional bands).")
        if isinstance(V["E"], St):
            add(f"- **W5. Totals:** E {V['E']}; O {full(V['O'])}; θ {V['theta']}; combined score {V['CS']}")
        else:
            e_terms = " + ".join(c.raw.get("traction") for c in kept) or "0"
            o_terms = " + ".join(q.raw_w for q in R.opens) if R.opens else "0"
            line = f"- **W5. Totals, open share, combined score:** E = {e_terms} = {full(V['E'])}. O = {o_terms} = {full(V['O'])}. "
            if isinstance(V["theta"], St):
                line += f"θ {V['theta']}; combined score {V['CS']}."
            else:
                line += (f"θ = O/(E + O) = {full(V['O'])}/{full(V['E'] + V['O'])} = {full(V['theta'])}" if R.opens
                         else "No open questions: O = 0 and θ = 0") + f". Established share 1 − θ = {full(V['est'])}. "
                if isinstance(V["CS"], St):
                    line += f"Combined score {V['CS']}."
                else:
                    line += f"ES × (1 − θ) = {full(V['prod'])}. CS = √{full(V['prod'])} = {full(V['CS'])}."
            add(line)
        if isinstance(V["Sbar"], St):
            add(f"- **W6. Claim stability and shaky share:** overall claim stability {V['Sbar']}; lowest Stabᵢ {V['lowest']}; "
                f"Shaky claims {V['shaky_count']}; shaky share {V['shaky']}")
        else:
            recips = " + ".join(f"1/{d2(c.stab_i)}" for c in kept)
            sv = "0 (a Stabᵢ is 0, taken at its limit)" if V["Sbar"] == 0 else \
                f"{V['m']}/({recips}) = {V['m']}/{full(sum((1 / c.stab_i for c in kept), F(0)))} = {full(V['Sbar'])}"
            add(f"- **W6. Claim stability and shaky share:** Stabᵢ: " +
                "; ".join(f"{c.id} {d2(c.stab_i)}" for c in kept) + f". S̄ = {sv}. Lowest Stabᵢ {low_s}. Shaky claims "
                f"{V['shaky_count']}. Shaky share: for {d2(sh['for'])}, against {d2(sh['against'])}, both {d2(sh['both'])}; "
                f"total {d2(sh['total'])}; of E {d2(sh['total'])}/{d2(V['E'])} = {full(sh['of_E'])}.")
        if isinstance(t, St):
            add(f"- **W7. Direction tally:** {t}")
        else:
            add(f"- **W7. Direction tally:** for {t['for'][0]} (Σ {d2(t['for'][1])}); against {t['against'][0]} "
                f"(Σ {d2(t['against'][1])}); both {t['both'][0]} (Σ {d2(t['both'][1])}).")
        if R.extended:
            add(f"- **X1. Topical clustering:** {full(V['X1'])}" if not isinstance(V["X1"], St) else f"- **X1. Topical clustering:** {V['X1']}")
            if isinstance(V["X2"], St):
                add(f"- **X2. Two-mode reading:** {V['X2']}")
            else:
                add(f"- **X2. Two-mode reading:** P(self-pointing) = Σ tᵢσᵢ / Σ tᵢ = "
                    f"{full(sum((c.t * c.self_share for c in kept), F(0)))}/{full(V['E'])} = {full(V['X2'])}; "
                    f"P(other-pointing) = {full(V['X2o'])}.")
            if isinstance(V["X3"], St):
                add(f"- **X3. Numerical adequacy figure:** {V['X3']}")
            else:
                add(f"- **X3. Numerical adequacy figure:** u = clamp({d2(R.x['u'])} + 0.05 × {full(V['rho'])}, 0.25, 0.90) = {full(V['X3'])}"
                    + (" (the clamp raised the figure to the floor of 0.25; the declared base was lower)" if V["X3_raised"] else "")
                    + (" (the clamp lowered the figure to the ceiling of 0.90)" if V["X3_lowered"] else ""))
        allok = all(r_[3] for r_ in V["W8"])
        add("- **W8. Check:** recomputed from the raw inputs in (B), by a separate decimal routine, not from the values above. "
            + ("Every figure agrees." if allok else "**A FIGURE DISAGREES; the values above must not be used until the script is corrected.**"))
        add("")
        L += table(["Quantity", "Reported", "Recomputed from raw inputs", "Agrees"],
                   [[a, b, c_, "yes" if ok else "NO"] for a, b, c_, ok in V["W8"]])
        add("")
        add(f"Displayed: {displayed_line(V)}.")
        add("")

    # ---- Extended Diagnostics
    if R.extended and not compact:
        add("## Extended Diagnostics")
        add("")
        add("None of these enters the engagement score, the combined score, the totals, the yield, or any setting-aside decision.")
        add("")
        add(f"- **Topical clustering (X1):** {d3(V['X1'])}")
        add(f"- **Two-mode reading (X2):** P(self-pointing) {d3(V['X2'])}; P(other-pointing) {d3(V['X2o'])}. "
            "Set-aside items stay outside both.")
        x3_extra = ""
        if isinstance(V["X3"], F) and isinstance(R.x["u"], F) and V["X3_raised"]:
            x3_extra = f" (declared base {d2(R.x['u'])}, raised by the clamp to the floor)"
        add(f"- **Numerical adequacy figure (X3):** {d3(V['X3'])}{x3_extra}"
            + (f"; reading: {R.x['u_reading']}" if R.x["u_reading"] else "")
            + ". A shortfall figure: higher means the list falls further short of adequacy for its purpose. "
            "It is not the probability that the primary is false, nor a measure of what was never listed or of the edge.")
        add("")
        if kept:
            L += table(["ID", "Topical overlap", "Reason", "Self-pointing share", "Reason"],
                       [[c.id, c.overlap if isinstance(c.overlap, St) else d2(c.overlap), c.overlap_reason,
                         c.self_share if isinstance(c.self_share, St) else d2(c.self_share), c.self_share_reason] for c in kept])
            add("")
        L += table(["Declared readout", "Value", "Reason"],
                   [[label, d2(R.x["readouts"][k_][0]) if isinstance(R.x["readouts"][k_][0], F) else str(R.x["readouts"][k_][0]),
                     R.x["readouts"][k_][1]] for k_, label in READOUTS])
        add("")
        add("**Flow diagram**")
        add("")
        add("```")
        add(f"primary: {R.primary.splitlines()[0][:70]}")
        for d in ("for", "against", "both"):
            ids = [c for c in kept if c.dir == d]
            if ids:
                parts = []
                for c in ids:
                    mode = ""
                    if isinstance(c.self_share, F):
                        mode = ", self" if c.self_share > F(1, 2) else ", other"
                    parts.append(f"{c.id} ({d2(c.t)}{mode})")
                add(f"├── {d:<8}──► " + ", ".join(parts))
        add(f"├── set aside ─► " + (", ".join(f"{c.id} ({c.reason_class})" for c in aside) or "none") + f"   ρ {d3(V['rho'])}")
        add("▼")
        add(f"engagement score {d3(V['ES'])}  (ā {d3(V['abar'])}, t̄ {d3(V['tbar'])})")
        add("▼")
        add(f"open questions ─► " + (", ".join(f"{q.id} ({d2(q.o) if isinstance(q.o, F) else q.o})" for q in R.opens) or "none")
            + f"   O {d2(V['O']) if not isinstance(V['O'], St) else V['O']}; θ {d3(V['theta'])}")
        add("▼")
        add(f"combined score {d3(V['CS'])}")
        add("```")
        add("")

    # ---- Four Takes, Decide, Next Steps, Checklist, Closing
    b4 = R.b4 if final else None
    add("## The Four Takes")
    add("")
    recap_what = "the yield read with the combined score, θ, the direction tally, and claim stability"
    if recap_notes(V):
        recap_what += "; it must say plainly that " + "; and that ".join(recap_notes(V))
    for key, head, what in [("take_bears", "What bears", "what the kept secondaries establish, with their directions; "
                             "the engagement score as engagement, not proof"),
                            ("take_open", "What stays open", "the open questions that weigh most, θ, and the leftover by reason class"),
                            ("take_claims", "Checking the claims", "overall claim stability, the lowest Stabᵢ, the Shaky claims, "
                             "and the shaky share by direction"),
                            ("take_recap", "Recap", recap_what)]:
        add(f"### {head}")
        add("")
        add(stage4_slot(b4[key] if b4 else "", final, what))
        add("")
    add("## Decide")
    add("")
    add("Yield ≠ meaning; what comes next is yours.")
    add("")
    for key, head in [("decide_accept", "Accept for now"), ("decide_again", "Look again"), ("decide_down", "Put it down")]:
        add(f"- **{head}:** " + (para(b4[key]) if b4 else "*(Stage 4: one sentence on what this outcome would look like for this run.)*"))
    add("")
    add("## Next Steps")
    add("")
    steps = list(b4["next_steps"]) if b4 else []
    if R.other_readings and R.other_readings.lower().rstrip(".") not in ("none", "no"):
        steps.append(f"Other readings named in Stage 1, each a candidate for its own run: {R.other_readings}")
    for c in R.evaluated:
        if yes(c.another):
            reading = re.sub(r"^yes[:,]?\s*", "", c.another, flags=re.I)
            steps.append(f"{c.id} bears under another reading ({reading}); "
                         "that reading is a candidate for its own run.")
    if not final:
        steps.insert(0, "*(Stage 4 adds its optional suggestions here, including a rerun of the same primary.)*")
    if steps:
        for s_ in steps:
            add(f"- {s_}")
    else:
        add("None suggested.")
    add("")
    if "Run Checklist" in R.options:
        add("## Run Checklist")
        add("")
        rows = []
        marks = b4["checklist"] if b4 else {}
        for n, item in enumerate(CHECKLIST, 1):
            scope = CHECK_SCOPE[n]
            script = "—" if scope == "runner" else ("done" if not P.errors else "not done (see the input problems)")
            if scope == "script":
                runner = "—"
            else:
                runner = marks.get(n, ("(Stage 4)", ""))[0] if not final else marks.get(n, ("not marked", ""))[0]
            note = marks.get(n, ("", ""))[1] if marks else ""
            rows.append([n, item, script, runner, note])
        L += table(["#", "Item", "Script", "Runner", "Note"], rows)
        add("")
    add("## Closing")
    add("")
    add(stage4_slot(b4["closing"] if b4 else "", final, "two or three sentences: what this look recorded, what it set aside "
                    "and why, and what stays open, with the edge acknowledged as a limit (and, for a media or phenomenal "
                    "primary, transductive loss acknowledged as well)"))
    add("")
    if final and R.b4:
        for w in yield_checks(R, V)[1]:
            add(f"*Yield check:* {w}")
            add("")
    add("The next expression may form within the conditional space this Toolkit illuminates.")
    add("")

    # ---- For Stage 4
    if not final:
        add("---")
        add("")
        add("## For Stage 4: what the yield rules say for this run")
        add("")
        for s_ in yield_guidance(R, V):
            add(f"- {s_}")
        add("")
    return "\n".join(L).replace("….", "…").replace("…,", "…,")


def yield_guidance(R, V):
    g = []
    m, N, k = V["m"], V["N"], V["k"]
    if V["case4"]:
        g.append("A traction is unavailable, so the kept set is not determined and the totals are unavailable. "
                 "No settled reading is the yield that fits unless the rationale explains otherwise.")
        return g
    if m == 0:
        g.append("Every evaluated item is set aside, so the yield is No settled reading (Toolkit, Yield).")
        return g
    E, O, th = V["E"], V["O"], V["theta"]
    if isinstance(O, St):
        g.append("An open weight is unavailable, so O and θ are unavailable. No settled reading may be declared only "
                 "because missing inputs prevent a reading; say so in the rationale.")
        return g
    g.append(f"Read the yield only from what is established (E = {d2(E)}, in either direction) against what stays open "
             f"(O = {d2(O)}): θ = {d3(th)}, m = {m}, p = {V['p']}. Never from the direction split, the engagement score "
             "or its band, or claim stability. The rationale cites E, O, θ, m and p.")
    if O == 0:
        g.append("Nothing stays open (O = 0) and at least one secondary is kept: declare Mostly settled, unless the "
                 "rationale explains why very low engagement leaves the look unsettled.")
    if th > F(1, 2):
        g.append("O exceeds E (θ above 0.50): Mostly settled is incoherent.")
    if th < F(1, 4):
        g.append("E clearly exceeds O (θ below 0.25): Mostly open needs an explicit rationale naming the structural "
                 "feature (for example, one gating open question on which most kept secondaries depend).")
    g.append("No fixed cutoff maps θ to a yield. No settled reading is declared only when missing inputs, unclassified "
             "items, or severe incoherence prevent a reading.")
    for n_ in recap_notes(V):
        g.append(f"The Recap take must say plainly that {n_}. A settled yield here does not confirm the primary.")
    return g


def yield_checks(R, V):
    """Coherence rules on the declared yield: (errors, warnings)."""
    errs, warns = [], []
    if not R.b4:
        return errs, warns
    y = R.b4["yield_"]
    if y not in YIELDS:
        return errs, warns
    m = V["m"]
    if not V["case4"] and m == 0 and V["N"] >= 1 and y != "No settled reading":
        errs.append("Every evaluated item is set aside, so the yield is No settled reading.")
    if not V["case4"] and m >= 1 and isinstance(V["theta"], F):
        th = V["theta"]
        if th > F(1, 2) and y == "Mostly settled":
            errs.append(f"θ = {d3(th)} is above 0.50 (O exceeds E), so Mostly settled is incoherent.")
        if V["O"] == 0 and y != "Mostly settled":
            warns.append("Nothing stays open (O = 0): Mostly settled applies unless the rationale explains why very low "
                         "engagement leaves the look unsettled. Check that it does.")
        if th < F(1, 4) and y == "Mostly open":
            warns.append(f"θ = {d3(th)} is below 0.25: Mostly open needs a rationale naming the structural feature that "
                         "makes what stays open outweigh what is established. Check that it does.")
        if y == "No settled reading" and not V["uncl"] and all(
                not isinstance(V[k_], St) for k_ in ("ES", "E", "O", "theta", "CS", "Sbar")):
            warns.append("No settled reading is declared although every value is available: it fits only when missing "
                         "inputs, unclassified items, or severe incoherence prevent a reading. Check that the rationale says which.")
    for n_ in recap_notes(V):
        warns.append(f"The Recap take must say plainly that {n_}. Check that it does.")
    return errs, warns


def halt_note(R):
    if R.halt == "No primary expression supplied":
        return "No primary expression supplied"
    dt = f" Data Type: {R.data_type}." if R.data_type else ""
    first = R.primary.strip().splitlines()[0]
    return f"Halt at silence: no secondary expression came forward for the primary “{first}”, so none was evaluated.{dt}"


def fingerprint(R):
    parts = [R.primary, R.holding_up, R.pushing_against, plain(to_d(R.tau)), ",".join(R.options)]
    for c in R.evaluated:
        parts.append("|".join([c.id, c.raw.get("traction", ""), c.raw.get("direction", ""), c.raw.get("directness", "")]
                              + [cl["raw"] for cl in c.claims]
                              + ([f"reduction {c.reduction}"] if getattr(c, "reduction", "minimum") != "minimum" else [])))
        if R.extended and c.cls == "kept":
            parts.append(f"{c.id}x|{c.overlap}|{c.self_share}")
    for q in R.opens:
        parts.append(f"{q.id}|{q.raw_w}")
    if R.extended and R.x is not None:
        parts.append(f"u|{R.x['u']}")
    return hashlib.sha256("\n".join(parts).encode("utf-8")).hexdigest()[:16]


def to_json(R, V):
    def j(x):
        if isinstance(x, St):
            return {"status": x.kind, "shown": x.shown, "causes": x.causes}
        if isinstance(x, F):
            return full(x)
        if isinstance(x, D):
            return full(x)
        return x
    out = {"script": "look.py", "fingerprint": R.fingerprint,
           "primary": R.primary, "bearing_criterion": {"holding_up_means": R.holding_up, "pushing_against_means": R.pushing_against},
           "data_type": R.data_type, "options": R.options, "extended": R.extended, "tau": plain(to_d(R.tau)),
           "cap_reached": R.cap_reached, "left_off": R.left_off if R.cap_reached else None,
           "candidates": [], "open_questions": [], "values": {}}
    for c in R.evaluated:
        out["candidates"].append({"id": c.id, "statement": c.statement, "traction": c.raw.get("traction"),
                                  "direction": c.dir, "directness": c.raw.get("directness") if c.dir else None,
                                  "class": c.cls, "reason_class": getattr(c, "reason_class", None),
                                  "claims": [{"stab": cl["raw"], "category": cl["cat"], "text": cl["text"]} for cl in c.claims],
                                  "stab_i": j(getattr(c, "stab_i", None)) if c.cls == "kept" else None})
    for q in R.opens:
        out["open_questions"].append({"id": q.id, "type": q.type, "question": q.question, "open_weight": q.raw_w})
    for k_ in ("N", "m", "k", "p", "rho", "abar", "tbar", "ES", "band", "E", "O", "theta", "est", "CS", "Sbar", "lowest", "shaky_count"):
        out["values"][k_] = j(V.get(k_))
    sh = V["shaky"]
    out["values"]["shaky_share"] = {k_: j(v) for k_, v in sh.items()} if isinstance(sh, dict) else j(sh)
    t = V["tally"]
    out["values"]["tally"] = {d: {"count": t[d][0], "sum": j(t[d][1])} for d in t} if isinstance(t, dict) else j(t)
    out["values"]["recap_close"] = V["recap_close"]
    out["values"]["recap_shaky"] = V["recap_shaky"]
    if R.extended:
        for k_ in ("X1", "X2", "X2o", "X3"):
            out["values"][k_] = j(V[k_])
        out["values"]["X3_raised"] = V["X3_raised"]
    out["values"]["W8_agrees"] = all(r[3] for r in V["W8"])
    if R.b4:
        out["yield"] = R.b4["yield_"]
        out["yield_line"] = yield_line(R, V, R.b4["yield_"])
    return out


# ======================================================================= main path
def process(text, mode="stage3", force=False):
    """Returns (exit_code, output_text, run, values, problems)."""
    P = Problems()
    blocks = parse_blocks(text)
    if not blocks:
        return 2, ("NOT COMPUTED. No block was found. The script reads only text between lines such as "
                   "BEGIN LOOK BLOCK 1 and END LOOK BLOCK 1."), None, None, P
    M = join_blocks(blocks, P)
    R = build(M, P, final=(mode == "final"))
    if R is not None and R.halt:
        return 0, halt_note(R), R, None, P
    if R is None:
        return 2, problem_text(P, None), None, None, P
    R.fingerprint = fingerprint(R)
    V = compute(R)
    if mode == "final":
        e, w = yield_checks(R, V)
        for x in e:
            P.err("Block 4, yield", x)
    if P.errors and not force:
        return 2, problem_text(P, R), R, V, P
    out = render(R, V, P, mode=mode, force=force)
    if P.warnings or P.notes:
        extra = ["", "---", "", "**Notes from look.py** (these did not stop the run; check them):", ""]
        extra += [f"- {w}" for w in P.warnings] + [f"- {n}" for n in P.notes]
        out += "\n".join(extra) + "\n"
    if not all(r[3] for r in V["W8"]):
        return 3, out, R, V, P
    return 0, out, R, V, P


def problem_text(P, R):
    L = [f"NOT COMPUTED. look.py found {len(P.errors)} problem(s) in the blocks. Paste the repair prompt with this list. "
         "Fix only what each line names.", ""]
    for i, e in enumerate(P.errors, 1):
        L.append(f"{i}. {e}")
    if P.warnings:
        L += ["", "Also check (these alone would not stop the run):", ""]
        L += [f"- {w}" for w in P.warnings]
    if P.notes:
        L += ["", "Notes:", ""] + [f"- {n}" for n in P.notes]
    return "\n".join(L)


# ======================================================================= Mill Road
MILL_ROAD = """\
BEGIN LOOK BLOCK 1
primary: The bridge on Mill Road is safe to cross.
primary_record: full text as supplied
media: none
tools_used: none
data_type: linguistic
data_type_reason: a plain assertion, read for what its words claim
holding_up_means: giving reason to think the bridge can be crossed without undue risk
pushing_against_means: giving reason to think it cannot
other_readings: none
options: none
extended: off
tau: 0.001
rerun: none
coverage_for: Looked for inspection records and evidence of safe use; the county inspection and the daily truck traffic came forward.
coverage_against: Looked for signs of deterioration and reports of danger; the rust on two supports and an online comment came forward.
equity: The candidates come from inspection, use, and visible condition. No engineering report or load rating was available, which is the obvious missing domain.
narrowed: none
counting_convention: One row per distinct consideration; the rust on the two supports is one consideration, not two.
left_off: none

candidate: S1
statement: The county's inspection last month passed the bridge.
source: Given in the Toolkit's worked example (the county's inspection result).
from_memory: no
draft_claims: The inspection took place; it was competent and covered the supports.

candidate: S2
statement: Visible rust on two supports.
source: Given in the Toolkit's worked example (what can be seen of the bridge's condition).
from_memory: no
draft_claims: The rust is there; rust on supports weakens them.

candidate: S3
statement: Loaded trucks cross it daily without incident.
source: Given in the Toolkit's worked example (the bridge's record of use).
from_memory: no
draft_claims: Loaded trucks cross daily and no incident has been recorded.

candidate: S4
statement: A comment online says every bridge in the county is unsafe.
source: Given in the Toolkit's worked example (an unsupported public comment).
from_memory: no
draft_claims: The commenter knows the condition of the county's bridges.

candidate: S5
statement: The bridge was painted blue last spring.
source: Given in the Toolkit's worked example (a fact about the bridge that came forward).
from_memory: no
draft_claims: none
END LOOK BLOCK 1

BEGIN LOOK BLOCK 2A
merge: none

candidate: S1
move: If the inspection's pass holds, that alone would move the bridge's standing a great deal toward safe, since a passed inspection is the usual ground for keeping a bridge open.
band: strong
traction: 0.80
polarity: It says the bridge passed a safety inspection, which gives reason to think it can be crossed without undue risk: it holds the primary up.
direction: for
directness_reason: It addresses exactly whether this bridge is safe to cross.
directness: 0.85
another_reading: no

candidate: S2
move: If rust on two supports holds as a sign of weakening, that would move the bridge's standing partway toward unsafe; it does not by itself show failure.
band: some
traction: 0.55
polarity: It points to deterioration of the structure, which gives reason to think the bridge may not be crossed without undue risk: it pushes against the primary.
direction: against
directness_reason: It addresses the bridge's structure, a large part of whether it is safe, but not its safety as a whole.
directness: 0.75
another_reading: no

candidate: S3
move: If daily loaded trucks cross without incident, that would move the bridge's standing partway toward safe; a record of use is not a rating.
band: some
traction: 0.45
polarity: It shows the bridge carrying heavy loads without failure, which gives reason to think it can be crossed: it holds the primary up.
direction: for
directness_reason: It bears on safety through the bridge's record of use rather than its condition.
directness: 0.60
another_reading: no

candidate: S4
move: Even if the comment holds, it is vague and unsupported, so it would barely move the bridge's standing.
band: weak
traction: 0.08
polarity: Someone would use it to argue that the bridge is unsafe: it pushes against the primary, weakly.
direction: against
directness_reason: It speaks of every bridge in the county, not this bridge in particular.
directness: 0.40
another_reading: no

candidate: S5
move: Even if it holds, the colour would not move the bridge's standing either way.
band: none
traction: 0.00
zero_reason: No one would argue for or against the bridge's safety from its colour, so even if it holds it makes no difference either way.
END LOOK BLOCK 2A

BEGIN LOOK BLOCK 2B
adequacy: Five considerations from inspection, use, and condition; no engineering report was available, so the list is thin on structure.

candidate: S1
claim: 0.90 | 1 | The county inspected the bridge last month and recorded a pass.
claim: 0.75 | 6 | The inspection was competent and covered the supports.
doubt_note: holds with qualification: the pass is only as good as the inspection's scope.

candidate: S2
claim: 0.80 | 1 | Rust is visible on two supports.
claim: 0.60 | 4 | Rust on these supports reduces their load-bearing strength.
doubt_note: stalls in this framing: whether the rust is structural is open (U1).

candidate: S3
claim: 0.70 | 6 | Loaded trucks cross daily and no incident has been recorded.
doubt_note: holds with qualification: an absence of incidents is not a load rating.

candidate: S4
claim: 0.40 | 5 | The commenter knows the condition of the county's bridges.
doubt_note: fails under scrutiny: the comment gives no basis.

open: U1
type: unsettled reading or contrast
question: Whether the rust is structural or only on the surface.
concerns: S2
reason: Settling it would decide how much the strongest objection weighs against the bridge's safety.
band: some
weight: 0.50

open: U2
type: gap
question: The bridge's rated load, which no listed secondary gives.
concerns: none
reason: A rated load above the trucks' weight would hold the primary up; one below it would push hard against it.
band: some
weight: 0.35
END LOOK BLOCK 2B
"""

MILL_ROAD_4 = """\
BEGIN LOOK BLOCK 4
yield: Partly settled
yield_reason: What is established (E 1.88 over m 4) outweighs what stays open (O 0.85 over p 2), but nearly a third of the look's weight is open (θ 0.311), and most of it turns on one question, whether the rust is structural, on which the strongest objection depends. A runner could reasonably declare Mostly settled instead and say why.
summary_note: The kept secondaries engage the bridge's safety moderately and from both sides, with the support somewhat heavier; the main open matter is whether the rust is structural.
take_bears: Two supports (the passed inspection, 0.80; the daily trucks, 0.45) and two objections (the rust, 0.55; the online comment, 0.08) bear on the primary. The engagement score of 0.542 says they engage it moderately; it says nothing about whether the bridge is safe.
take_open: Two open questions weigh 0.85 together: whether the rust is structural (0.50) and the bridge's rated load (0.35). The open share is 0.311. One item, the paint colour, was set aside as leftover.
take_claims: Overall claim stability is 0.577. The lowest Stabᵢ, 0.40, sits under the weakest objection (S4), the only Shaky claim, so the shaky share is 0.08 of 1.88 (0.043 of E), all on the side pushing against.
take_recap: Partly settled, with a combined score of 0.611 and θ 0.311; the tally is for 1.25 and against 0.63. The look found more support than objection, but its strongest objection turns on an open question.
decide_accept: Accept for now would mean taking the bridge as crossable on the inspection and the use record, knowing the rust question is open.
decide_again: Look again would mean finding out whether the rust is structural and what the rated load is, then running the look again.
decide_down: Put it down would mean leaving the question here and doing something else.
next_step: Rerun the same primary, with the same bearing criterion, to see which judgments hold.
closing: This look recorded two supports and two objections bearing on the bridge's safety, with one item set aside as leftover because its colour makes no difference. What stays open is whether the rust is structural and what load the bridge is rated for. No look takes in all the primary stands against; that is the edge, a limit, not a further item.
END LOOK BLOCK 4
"""


# ======================================================================= self-test
def selftest():
    n = [0]
    fails = []

    def ok(cond, label):
        n[0] += 1
        if not cond:
            fails.append(label)

    def trunc6(x):
        return str(to_d(x).quantize(D("1e-6"), rounding=ROUND_DOWN))

    # ---- Mill Road: every value in the Toolkit's worked example
    code, out, R, V, P = process(MILL_ROAD)
    ok(code == 0, f"Mill Road computes (exit {code}): {P.errors}")
    ok(not P.warnings, f"Mill Road raises no warnings: {P.warnings}")
    ok((V["N"], V["m"], V["k"], V["p"]) == (5, 4, 1, 2), "N 5, m 4, k 1, p 2")
    ok([c.id for c in V["aside"]] == ["S5"] and V["aside"][0].reason_class == "leftover", "W1: S5 set aside as leftover")
    ok(V["rho"] == F(1, 5), "W2: rho = 1/5 = 0.2")
    ok(V["abar"] == F("0.65") and V["tbar"] == F("0.47"), "W3: abar 0.65, tbar 0.47")
    ok(F(2, 5) * V["abar"] == F("0.26") and F(3, 5) * V["tbar"] == F("0.282"), "W4: 0.26 + 0.282")
    ok(V["ES"] == F("0.542") and V["band"] == "moderate engagement", "W4: ES 0.542, moderate")
    ok(V["E"] == F("1.88") and V["O"] == F("0.85"), "W5: E 1.88, O 0.85")
    ok(V["theta"] == F(85, 273) and trunc6(V["theta"]) == "0.311355", "W5: theta 0.85/2.73 = 0.311355…")
    ok(trunc6(V["est"]) == "0.688644", "W5: established share 0.688644…")
    ok(trunc6(V["prod"]) == "0.373245", "W5: ES × (1 − θ) = 0.373245…")
    ok(trunc6(V["CS"]) == "0.610938", "W5: CS 0.610938…")
    ok(sum((1 / c.stab_i for c in V["kept"]), F(0)) == F(97, 14) and trunc6(F(97, 14)) == "6.928571", "W6: Σ 1/Stab_i = 6.928571…")
    ok(trunc6(V["Sbar"]) == "0.577319" and V["Sbar"] == F(56, 97), "W6: S̄ = 4/6.928571… = 0.577319…")
    ok(V["lowest"] == F("0.40") and V["lowest_ids"] == ["S4"], "W6: lowest Stab_i 0.40 (S4)")
    ok(V["shaky_count"] == 1, "W6: one Shaky claim")
    sh = V["shaky"]
    ok((sh["for"], sh["against"], sh["both"], sh["total"]) == (0, F("0.08"), 0, F("0.08")), "W6: shaky share against 0.08")
    ok(trunc6(sh["of_E"]) == "0.042553", "W6: shaky share 0.08/1.88 = 0.042553…")
    ok(V["tally"] == {"for": (2, F("1.25")), "against": (2, F("0.63")), "both": (0, F(0))}, "W7: for 2 (1.25), against 2 (0.63), both 0")
    ok(all(r[3] for r in V["W8"]) and len(V["W8"]) == 8, "W8: every recomputed figure agrees")
    ok(displayed_line(V) == "ρ 0.200; ES 0.542; θ 0.311; CS 0.611; S̄ 0.577; shaky share 0.043 of E", "Displayed line")
    ok(yield_line(R, V, "Partly settled") == "Partly settled — established: for 1.25, against 0.63; open 0.85 (θ 0.311; m 4, p 2).",
       "Summary line matches the Toolkit, θ to three decimals")
    ok("(θ 0.31;" not in out and "θ 0.311; m 4, p 2" in out, "θ is never shown to two decimals in the yield line")
    ok("Displayed: ρ 0.200; ES 0.542; θ 0.311; CS 0.611; S̄ 0.577; shaky share 0.043 of E." in out, "Displayed line in the output")
    ok("Nothing set aside" not in out and "| S5 | The bridge was painted blue last spring. | 0.00 | leftover |" in out, "Set Aside table")
    ok(not V["recap_close"] and not V["recap_shaky"] and "Recap note" not in out, "Mill Road raises no Recap note")
    ok("v1" not in out and "draft" not in out.lower() and "version" not in out.lower(), "no version or draft wording in the output")
    ok("Candidate cap" not in out, "no cap note when nothing was left off")

    # ---- final assembly
    code, out, R, V, P = process(MILL_ROAD + MILL_ROAD_4, mode="final")
    ok(code == 0, f"Mill Road final assembles: {P.errors}")
    ok("**Partly settled — established: for 1.25, against 0.63; open 0.85 (θ 0.311; m 4, p 2).**" in out, "final yield line")
    ok("*(Written in Stage 4" not in out, "final has no Stage 4 placeholders")
    order = ["## Header", "## Run Record", "## Summary", "## What Bears on It", "## Set Aside", "## What Stays Open",
             "## Checking the Claims", "## Calculation Record", "## The Four Takes", "## Decide", "## Next Steps", "## Closing"]
    pos = [out.find(h) for h in order]
    ok(all(p_ >= 0 for p_ in pos) and pos == sorted(pos), "final follows the template order")

    def run_with(text, mode="stage3", force=False):
        return process(text, mode=mode, force=force)

    def sub(old, new, text=MILL_ROAD, count=1):
        assert old in text, old
        return text.replace(old, new, count)

    # ---- yield coherence
    bad4 = MILL_ROAD_4.replace("yield: Partly settled", "yield: Mostly open")
    code, out, R, V, P = run_with(MILL_ROAD + bad4, "final")
    ok(code == 0 and not any("below 0.25" in w for w in yield_checks(R, V)[1]),
       "Mostly open at θ 0.311 is allowed without a warning (θ is not below 0.25)")
    hi_open = sub("weight: 0.35", "weight: 1.00")  # O 1.50 < E 1.88: θ 0.444
    hi_open = hi_open.replace("band: some\nweight: 0.50", "band: strong\nweight: 1.00").replace("band: some\nweight: 1.00", "band: strong\nweight: 1.00")
    code, out, R, V, P = run_with(hi_open)
    ok(code == 0 and V["theta"] == F(200, 388), f"θ above 0.50 when O 2.00 > E 1.88: {P.errors}")
    code, out, R, V, P = run_with(hi_open + MILL_ROAD_4.replace("Partly settled", "Mostly settled", 1), "final")
    ok(code == 2 and any("incoherent" in e for e in P.errors), "Mostly settled with θ above 0.50 is refused")
    # θ below 0.25 with Mostly open: a warning, not a refusal
    lo_open = sub("band: some\nweight: 0.50", "band: weak\nweight: 0.20").replace("band: some\nweight: 0.35", "band: weak\nweight: 0.10")
    code, out, R, V, P = run_with(lo_open + bad4, "final")
    ok(code == 0 and V["theta"] < F(1, 4) and any("below 0.25" in w for w in yield_checks(R, V)[1]) and "below 0.25" in out,
       f"θ below 0.25 with Mostly open is warned ({P.errors})")
    # No settled reading although every value is available: a warning
    nsr4 = MILL_ROAD_4.replace("yield: Partly settled", "yield: No settled reading")
    code, out, R, V, P = run_with(MILL_ROAD + nsr4, "final")
    ok(code == 0 and "every value is available" in out, "No settled reading with every value available is warned")

    # ---- p = 0: θ = 0 and CS = √ES
    nop = MILL_ROAD.split("open: U1")[0] + "open_questions: none\nEND LOOK BLOCK 2B\n"
    code, out, R, V, P = run_with(nop)
    ok(code == 0 and V["theta"] == 0 and V["O"] == 0, f"p = 0: O = 0, θ = 0 ({P.errors})")
    ok(V["CS"] == dsqrt(F("0.542")), "p = 0: combined score is √ES")
    ok("(θ 0.000; m 4, p 0)" in out, "p = 0: θ shown as 0.000 in the yield line")
    code, out, R, V, P = run_with(nop + MILL_ROAD_4, "final")
    ok(code == 0 and "Mostly settled applies unless" in out, "O = 0 with a yield other than Mostly settled is flagged")
    nonone = MILL_ROAD.split("open: U1")[0] + "END LOOK BLOCK 2B\n"
    code, out, R, V, P = run_with(nonone)
    ok(code == 2 and any("open_questions: none" in e for e in P.errors), "no open question needs the explicit none line")

    # ---- case 3: everything set aside
    allz = MILL_ROAD.split("BEGIN LOOK BLOCK 2A")[0] + "BEGIN LOOK BLOCK 2A\nmerge: none\n"
    for i in range(1, 6):
        allz += f"candidate: S{i}\nmove: no difference.\nband: none\ntraction: 0.00\nzero_reason: makes no difference either way.\n"
    allz += "END LOOK BLOCK 2A\n" + "BEGIN LOOK BLOCK 2B\nadequacy: thin.\n" + MILL_ROAD.split("END LOOK BLOCK 2B")[0].split("open: U1", 1)[1].join(["open: U1", ""]) + "END LOOK BLOCK 2B\n"
    allz = allz.replace("concerns: S2", "concerns: none")
    code, out, R, V, P = run_with(allz)
    ok(code == 0, f"case 3 computes: {P.errors}")
    ok(V["rho"] == 1 and V["m"] == 0 and V["E"] == 0 and V["O"] == F("0.85"), "case 3: ρ 1, E 0, O reported")
    ok(isinstance(V["ES"], St) and str(V["ES"]) == "undefined (all items set aside)", "case 3: engagement score reads undefined (all items set aside)")
    ok(all(isinstance(V[k_], St) and str(V[k_]) == "undefined (nothing kept)" for k_ in ("theta", "CS", "Sbar", "abar", "tbar")),
       "case 3: θ, CS, S̄, means read undefined (nothing kept)")
    ok("N/A" not in out, "case 3: no 'N/A' label anywhere")
    ok(V["tally"] == {"for": (0, 0), "against": (0, 0), "both": (0, 0)}, "case 3: tally zeros")
    code, out, R, V, P = run_with(allz + MILL_ROAD_4, "final")
    ok(code == 2 and any("No settled reading" in e for e in P.errors), "case 3: any yield but No settled reading is refused")
    code, out, R, V, P = run_with(allz + MILL_ROAD_4.replace("yield: Partly settled", "yield: No settled reading"), "final")
    ok(code == 0, f"case 3 with No settled reading assembles: {P.errors}")
    # domain gate: in case 3, an unavailable open weight does not make θ unavailable
    allz_u = allz.replace("weight: 0.35", "weight: unavailable | could not be judged")
    code, out, R, V, P = run_with(allz_u)
    ok(isinstance(V["O"], St) and V["O"].kind == "unavailable" and V["theta"].kind == "undefined"
       and str(V["theta"]) == "undefined (nothing kept)" and V["CS"].kind == "undefined",
       "domain gate: with nothing kept, θ and CS are undefined even when an open weight is unavailable")

    # ---- case 4: a traction unavailable
    c4 = sub("band: some\ntraction: 0.45", "band: some\ntraction: unavailable | the record of use could not be weighed")
    code, out, R, V, P = run_with(c4)
    ok(code == 0, f"case 4 computes: {P.errors}")
    ok(isinstance(V["rho"], St) and V["rho"].kind == "unavailable", "case 4: ρ unavailable")
    ok(isinstance(V["E"], St) and isinstance(V["ES"], St) and isinstance(V["CS"], St) and isinstance(V["tally"], St), "case 4: E, ES, CS, tally unavailable")
    ok(V["O"] == F("0.85"), "case 4: O keeps its value")
    ok(len(V["uncl"]) == 1 and V["uncl"][0].id == "S3", "case 4: S3 unclassified, still in N")

    # ---- open weight unavailable
    ou = sub("weight: 0.35", "weight: unavailable | the runner could not judge it")
    code, out, R, V, P = run_with(ou)
    ok(code == 0 and isinstance(V["O"], St) and isinstance(V["theta"], St) and isinstance(V["CS"], St) and V["ES"] == F("0.542"),
       "open weight unavailable: O, θ, CS unavailable; ES keeps its value")

    # ---- Stab 0 and Stab unavailable
    z = sub("claim: 0.70 | 6 |", "claim: 0.00 | 6 |")
    code, out, R, V, P = run_with(z)
    ok(V["Sbar"] == 0, "a Stab_i of 0 gives overall claim stability 0")
    zu = sub("claim: 0.40 | 5 |", "claim: unavailable | not assessable | 5 |", z)
    code, out, R, V, P = run_with(zu)
    ok(isinstance(V["Sbar"], St) and V["Sbar"].kind == "unavailable", "unavailable beats 0 for overall claim stability")

    # ---- raised threshold
    rt = sub("tau: 0.001", "tau: 0.01")
    rt = rt.replace("band: weak\ntraction: 0.08", "band: weak\ntraction: 0.01")
    code, out, R, V, P = run_with(rt)
    ok(code == 0 and [c.id for c in V["aside"]] == ["S4", "S5"] and V["aside"][0].reason_class == "below threshold",
       f"τ 0.01: S4 at 0.01 set aside below threshold ({P.errors})")
    ok("Set aside by the threshold setting" in out, "below-threshold reason states the setting")

    # ---- cut-point ties decided exactly (a value equal to a cut-point is in the higher band)
    one = MILL_ROAD.split("candidate: S1")[0] + "candidate: S1\nstatement: x.\nsource: x.\nfrom_memory: no\ndraft_claims: x.\nEND LOOK BLOCK 1\n"
    for tv, av, band in [("0.50", "0.50", "moderate engagement"), ("0.75", "0.75", "high engagement"),
                         ("0.25", "0.25", "low engagement"), ("0.30", "0.10", "no band (the value is reported alone)")]:
        tb = {"0.50": "some", "0.75": "strong", "0.25": "weak", "0.30": "weak"}[tv]
        txt = (one + f"BEGIN LOOK BLOCK 2A\nmerge: none\ncandidate: S1\nmove: x.\nband: {tb}\ntraction: {tv}\npolarity: x.\n"
               f"direction: for\ndirectness_reason: x.\ndirectness: {av}\nanother_reading: no\nEND LOOK BLOCK 2A\n"
               "BEGIN LOOK BLOCK 2B\nadequacy: x.\ncandidate: S1\nclaim: 0.80 | 1 | x.\ndoubt_note: none raised\n"
               "open_questions: none\nEND LOOK BLOCK 2B\n")
        code, out, R, V, P = run_with(txt)
        ok(code == 0 and V["band"] == band, f"band at ES {d3(V['ES']) if V else '?'}: {band} ({P.errors})")
    ok(F("0.1") + F("0.2") == F("0.3"), "exact decimals (0.1 + 0.2 = 0.3)")

    # ---- What a yield does not confirm: the Recap notes
    close_ = sub("band: some\ntraction: 0.55", "band: strong\ntraction: 1.00").replace(
        "band: weak\ntraction: 0.08", "band: some\ntraction: 0.25".replace("some", "weak"))  # for 1.25, against 1.25
    code, out, R, V, P = run_with(close_)
    ok(code == 0 and V["tally"]["for"][1] == V["tally"]["against"][1] == F("1.25") and V["recap_close"],
       f"for and against equal: the Recap must say they are close ({P.errors})")
    ok("Recap note" in out and "for and against are close" in out, "the close-tally Recap note is printed")
    shaky_ = sub("claim: 0.75 | 6 |", "claim: 0.30 | 6 |")  # S1 (0.80) becomes Shaky: shaky 0.88 of 1.88
    code, out, R, V, P = run_with(shaky_)
    ok(code == 0 and V["shaky"]["of_E"] == F("0.88") / F("1.88") and not V["recap_shaky"],
       f"shaky share 0.468 of E (below 0.50) raises no Recap note ({P.errors})")
    shaky2 = sub("claim: 0.70 | 6 |", "claim: 0.30 | 6 |", shaky_)  # S1 and S3 Shaky: 1.33 of 1.88
    code, out, R, V, P = run_with(shaky2)
    ok(code == 0 and V["recap_shaky"] and "shaky share is 0.707 of E" in out, "shaky share 0.707 of E raises the Recap note")
    code, out, R, V, P = run_with(shaky2 + MILL_ROAD_4, "final")
    ok(code == 0 and "The Recap take must say plainly" in out, "the final assembly reminds the Recap take")
    exact_half = sub("band: some\ntraction: 0.55", "band: some\ntraction: 0.47")  # against 0.55 vs for 1.25: not close
    code, out, R, V, P = run_with(exact_half)
    ok(code == 0 and not V["recap_close"], "for 1.25 against 0.55: not close")
    edge_close = sub("band: strong\ntraction: 0.80", "band: strong\ntraction: 0.76").replace(
        "band: some\ntraction: 0.45", "band: some\ntraction: 0.36")  # for 1.12, against 0.63: 0.5625 not close
    code, out, R, V, P = run_with(edge_close)
    ok(code == 0 and not V["recap_close"], "for 1.12 against 0.63: not close")
    at_3q = sub("band: strong\ntraction: 0.80", "band: some\ntraction: 0.40").replace(
        "band: some\ntraction: 0.45", "band: weak\ntraction: 0.20")  # for 0.60, against 0.63... both > 0
    code, out, R, V, P = run_with(at_3q)
    ok(code == 0 and V["recap_close"], "for 0.60 against 0.63: close")

    # ---- the candidate cap
    capped = sub("left_off: none", "left_off: four further minor reports of traffic counts, left off at the cap")
    code, out, R, V, P = run_with(capped)
    ok(code == 0 and R.cap_reached and "Candidate cap" in out and "four further minor reports" in out
       and any("the cap is twenty" in w for w in P.warnings), "a left_off note is printed, and flagged when fewer than twenty are listed")
    many = MILL_ROAD.split("candidate: S1")[0] + "".join(
        f"candidate: S{i}\nstatement: x{i}.\nsource: x.\nfrom_memory: no\ndraft_claims: x.\n\n" for i in range(1, 22)) + "END LOOK BLOCK 1\n"
    code, out, R, V, P = run_with(many)
    ok(code == 2 and any("at most twenty" in e and "left_off" in e for e in P.errors), "more than twenty candidates is refused, naming left_off")

    # ---- validation errors
    cases = [
        (sub("traction: 0.80", "traction: 0.8"), "exactly two decimals"),
        (sub("band: strong\ntraction: 0.80", "band: some\ntraction: 0.80"), "is not in the band"),
        (sub("band: none\ntraction: 0.00\nzero_reason", "band: none\ntraction: 0.00\ndirection: against\nzero_reason"), "carries only"),
        (sub("zero_reason: No one would argue for or against the bridge's safety from its colour, so even if it holds it makes no difference either way.\n", ""), "needs zero_reason"),
        (sub("weight: 0.35", "weight: 0.00"), "not an open weight"),
        (sub("statement: Visible rust on two supports.", "statement: Visible rust on two supports, etc."), "Nothing is abridged"),
        (sub("direction: against", "direction: mixed"), "not 'mixed'"),
        (sub("concerns: none", "concerns: S5"), "set-aside item"),
        (sub("merge: none", "merge: S3 + S9 into S3 | same point"), "unknown ID"),
        (sub("another_reading: no\n\ncandidate: S2", "another_reading: no\nundecided: between some and strong | unsure\n\ncandidate: S2"), "undecided"),
        (sub("another_reading: no\n\ncandidate: S2", "another_reading: no\nundecided: direction | for or both\n\ncandidate: S2"), "on its direction"),
        (sub("claim: 0.70 | 6 | Loaded", "claim: 0.70 | 9 | Loaded"), "number from 1 to 8"),
        (sub("type: gap\n", "type: hole\n"), "must be clash"),
        (MILL_ROAD.split("BEGIN LOOK BLOCK 2B")[0], "Block 2B: not found"),
    ]
    for text, needle in cases:
        code, out, R, V, P = run_with(text)
        ok(code == 2 and any(needle in e for e in P.errors), f"validation catches: {needle} (got {P.errors[:2]})")

    # ---- --force computes and lists the problem
    code, out, R, V, P = run_with(sub("traction: 0.80", "traction: 0.8"), force=True)
    ok(code == 0 and V["ES"] == F("0.542") and "Input problems left unresolved" in out, "--force uses the recorded value and lists the problem")

    # ---- templates are skipped; later records replace earlier ones
    template = "BEGIN LOOK BLOCK 2A\nmerge: <none, or merge lines>\ncandidate: S1\nmove: <one sentence>\nband: <band>\ntraction: <0.00>\nEND LOOK BLOCK 2A\n"
    code, out, R, V, P = run_with(template + MILL_ROAD)
    ok(code == 0 and any("Prompt templates skipped" in n_ for n_ in P.notes), "a prompt template in the chat is skipped")
    repair = "\nBEGIN LOOK BLOCK 2A\ncandidate: S4\nmove: barely moves it.\nband: weak\ntraction: 0.10\npolarity: pushes against.\ndirection: against\ndirectness_reason: all bridges.\ndirectness: 0.40\nanother_reading: no\nEND LOOK BLOCK 2A\n"
    code, out, R, V, P = run_with(MILL_ROAD + repair)
    ok(code == 0 and V["E"] == F("1.90"), "a later record replaces the earlier one")
    fenced = "Here is the block:\n```\n" + MILL_ROAD.replace("candidate: S1", "**candidate:** S1") + "```\n"
    code, out, R, V, P = run_with(fenced)
    ok(code == 0 and V["ES"] == F("0.542"), "code fences and bold keys are read")

    # ---- halt notes
    code, out, R, V, P = run_with("BEGIN LOOK BLOCK 1\nprimary:\nEND LOOK BLOCK 1\n")
    ok(out == "No primary expression supplied", "no primary: the halt note only")
    code, out, R, V, P = run_with(MILL_ROAD.split("candidate: S1")[0] + "END LOOK BLOCK 1\n")
    ok(out.startswith("Halt at silence") and "Mill Road" in out and "ρ" not in out, "no candidate: halt at silence, naming the primary; nothing reported")

    # ---- Extended
    ext = sub("options: none", "options: Extended").replace("extended: off", "extended: on")
    xb = "BEGIN LOOK BLOCK X\nadequacy_figure: 0.40\nadequacy_reading: how far the list falls short of adequacy for its purpose\n"
    for cid, ov, ss in [("S1", "0.70", "0.20"), ("S2", "0.80", "0.10"), ("S3", "0.50", "0.30"), ("S4", "0.30", "0.40")]:
        xb += f"candidate: {cid}\noverlap_reason: r.\noverlap: {ov}\nself_share_reason: r.\nself_share: {ss}\n"
    for k_, _ in READOUTS:
        xb += f"readout: {k_} | 0.50 | r.\n"
    xb += "END LOOK BLOCK X\n"
    code, out, R, V, P = run_with(ext + xb)
    ok(code == 0, f"Extended computes: {P.errors}")
    ok(V["X1"] == (F("0.70") + F("0.80") + F("0.50") + F("0.30")) / 4, "X1: mean topical overlap 0.575")
    psel = (F("0.80") * F("0.20") + F("0.55") * F("0.10") + F("0.45") * F("0.30") + F("0.08") * F("0.40")) / F("1.88")
    ok(V["X2"] == psel and V["X2o"] == 1 - psel, "X2: traction-weighted self-pointing share")
    ok("Σ tᵢσᵢ" in out, "X2 is written with σ")
    ok(V["X3"] == F("0.40") + F(1, 20) * F(1, 5) and not V["X3_raised"], "X3: u = 0.40 + 0.05 × 0.2 = 0.41")
    low_u = (ext + xb).replace("adequacy_figure: 0.40", "adequacy_figure: 0.10")
    code, out, R, V, P = run_with(low_u)
    ok(code == 0 and V["X3"] == F(1, 4) and V["X3_raised"] and "raised" in out, "X3: a base of 0.10 is raised by the clamp to 0.25, and the run says so")
    code, out, R, V, P = run_with(ext)
    ok(code == 2 and any("Block X" in e for e in P.errors), "Extended on without Block X is refused")
    # domain gate: X1 at m = 1 is undefined even when its input is unavailable
    one_ext = (one.replace("options: none", "options: Extended").replace("extended: off", "extended: on")
               + "BEGIN LOOK BLOCK 2A\nmerge: none\ncandidate: S1\nmove: x.\nband: some\ntraction: 0.50\npolarity: x.\n"
               "direction: for\ndirectness_reason: x.\ndirectness: 0.50\nanother_reading: no\nEND LOOK BLOCK 2A\n"
               "BEGIN LOOK BLOCK 2B\nadequacy: x.\ncandidate: S1\nclaim: 0.80 | 1 | x.\ndoubt_note: none raised\n"
               "open_questions: none\nEND LOOK BLOCK 2B\n"
               "BEGIN LOOK BLOCK X\nadequacy_figure: none\ncandidate: S1\noverlap_reason: r.\n"
               "overlap: unavailable | not judged\nself_share_reason: r.\nself_share: 0.50\n"
               + "".join(f"readout: {k_} | 0.50 | r.\n" for k_, _ in READOUTS) + "END LOOK BLOCK X\n")
    code, out, R, V, P = run_with(one_ext)
    ok(isinstance(V["X1"], St) and V["X1"].kind == "undefined", "domain gate: X1 at m = 1 is undefined even with its input unavailable")

    # ---- decimal commas: read as points everywhere, W8 included (check 106)
    comma = (MILL_ROAD.replace("traction: 0.80", "traction: 0,80").replace("directness: 0.85", "directness: 0,85")
             .replace("claim: 0.75 | 6 |", "claim: 0,75 | 6 |").replace("weight: 0.35", "weight: 0,35"))
    code_c, out_c, R_c, V_c, P_c = run_with(comma)
    code_p, out_p, R_p, V_p, P_p = run_with(MILL_ROAD)
    ok(code_c == 0 and all(r[3] for r in V_c["W8"]) and R_c.fingerprint == R_p.fingerprint
       and all(V_c[k_] == V_p[k_] for k_ in ("ES", "E", "O", "theta", "CS", "Sbar")),
       f"decimal commas (0,80) give the same values, W8 check and fingerprint as points ({P_c.errors})")

    print(f"look.py selftest: {n[0] - len(fails)} of {n[0]} checks passed.")
    for f_ in fails:
        print("  FAILED:", f_)
    if fails:
        print("SELFTEST FAILED")
        return 1
    print("SELFTEST PASSED")
    return 0


# ======================================================================= command line
def main(argv=None):
    ap = argparse.ArgumentParser(description="Calculation script for the Expressionalism Toolkit.")
    ap.add_argument("file", nargs="?", help="a text file holding the run's blocks (the whole chat is fine)")
    ap.add_argument("--final", action="store_true", help="assemble the complete run with Block 4")
    ap.add_argument("--compact", action="store_true", help="a shorter rendering to paste into Stage 4")
    ap.add_argument("--force", action="store_true", help="compute despite input problems, listing each")
    ap.add_argument("--json", metavar="OUT", help="also write the inputs and computed values as JSON")
    ap.add_argument("--example", action="store_true", help="print the Mill Road input blocks")
    ap.add_argument("--selftest", action="store_true", help="run the built-in tests")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.example:
        print(MILL_ROAD + "\n" + MILL_ROAD_4)
        return 0
    if not a.file:
        ap.print_help()
        return 1
    try:
        with open(a.file, encoding="utf-8-sig") as fh:
            text = fh.read()
    except OSError as e:
        print(f"Cannot read {a.file}: {e}")
        return 1
    mode = "final" if a.final else ("compact" if a.compact else "stage3")
    code, out, R, V, P = process(text, mode=mode, force=a.force)
    print(out)
    if a.json and R is not None and V is not None:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(to_json(R, V), fh, ensure_ascii=False, indent=2)
    return code


if __name__ == "__main__":
    sys.exit(main())
