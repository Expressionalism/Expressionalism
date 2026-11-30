#!/usr/bin/env python3
"""
metrics_checks.py: the constructed fixtures and exact bounds of Metrics Checks.

Every figure that Metrics Checks reports outside look.py's own self-test is
recomputed here, in exact arithmetic. Fixture looks are written as runner
blocks and passed through look.py itself, so the values checked are the values
the calculation script produces; algebraic bounds are checked by exact
evaluation and by an exhaustive grid of two-decimal inputs.

Usage
  python3 metrics_checks.py            run every check (look.py must be beside it)

Exit status: 0 every check passed; 1 a check failed.
"""
import itertools
import os
import sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_HALF_EVEN, localcontext
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import look  # noqa: E402

RESULTS = []


def ok(section, cond, label):
    RESULTS.append((section, bool(cond), label))


def r3(x):
    """Display rule: three decimals, half away from zero."""
    return str(look.rnd(x, 3))


def sqrt(x):
    with localcontext() as c:
        c.prec = 50
        return look.to_d(F(x)).sqrt()


# ------------------------------------------------------------------ building fixture looks
HEAD = """BEGIN LOOK BLOCK 1
primary: A constructed fixture.
primary_record: full text as supplied
media: none
tools_used: none
data_type: linguistic
data_type_reason: a constructed check
holding_up_means: giving reason to think it is so
pushing_against_means: giving reason to think it is not
other_readings: none
options: {options}
extended: {extended}
tau: {tau}
rerun: none
coverage_for: constructed.
coverage_against: constructed.
equity: constructed.
narrowed: none
counting_convention: one row per consideration.
left_off: none
"""


def band(t):
    return look.band_of(F(t))


def run(cands, opens=(), tau="0.001", extended=False, xin=None, base_u=None):
    """cands: list of dicts with id, t, dir, a, stabs (list of str), reduction ('minimum'|'maximum').
    opens: list of open-weight strings. Returns (code, out, R, V, P)."""
    txt = HEAD.format(options="Extended" if extended else "none", extended="on" if extended else "off", tau=tau)
    for c in cands:
        txt += f"\ncandidate: {c['id']}\nstatement: {c['id']}.\nsource: constructed.\nfrom_memory: no\ndraft_claims: x.\n"
    txt += "END LOOK BLOCK 1\n\nBEGIN LOOK BLOCK 2A\nmerge: none\n"
    for c in cands:
        if c["t"] == "0.00":
            txt += f"\ncandidate: {c['id']}\nmove: none.\nband: none\ntraction: 0.00\nzero_reason: makes no difference either way.\n"
        else:
            bd = band(c["t"]) if not c["t"].startswith("unavailable") else "some"
            txt += (f"\ncandidate: {c['id']}\nmove: m.\nband: {bd}\ntraction: {c['t']}\npolarity: p.\n"
                    f"direction: {c['dir']}\ndirectness_reason: r.\ndirectness: {c['a']}\nanother_reading: no\n")
    txt += "END LOOK BLOCK 2A\n\nBEGIN LOOK BLOCK 2B\nadequacy: constructed.\n"
    for c in cands:
        if c["t"] == "0.00":
            continue
        txt += f"\ncandidate: {c['id']}\n"
        for s in c["stabs"]:
            txt += f"claim: {s} | 1 | a required claim.\n"
        if c.get("reduction") == "maximum":
            txt += "reduction: maximum | the claims are alternatives\n"
        txt += "doubt_note: none raised\n"
    if opens:
        for j, w in enumerate(opens, 1):
            bw = band(w) if not w.startswith("unavailable") else "some"
            txt += f"\nopen: U{j}\ntype: gap\nquestion: q{j}.\nconcerns: none\nreason: r.\nband: {bw}\nweight: {w}\n"
    else:
        txt += "open_questions: none\n"
    txt += "END LOOK BLOCK 2B\n"
    if extended:
        txt += "\nBEGIN LOOK BLOCK X\n"
        txt += (f"adequacy_figure: {base_u}\nadequacy_reading: how far the list falls short\n" if base_u
                else "adequacy_figure: none\n")
        for c in cands:
            if c["t"] in ("0.00",):
                continue
            ov, ss = (xin or {}).get(c["id"], ("0.50", "0.50"))
            txt += f"candidate: {c['id']}\noverlap_reason: r.\noverlap: {ov}\nself_share_reason: r.\nself_share: {ss}\n"
        for k, _ in look.READOUTS:
            txt += f"readout: {k} | 0.50 | r.\n"
        txt += "END LOOK BLOCK X\n"
    return look.process(txt)


def C(i, t, a, stabs, d="for", reduction="minimum"):
    return dict(id=f"S{i}", t=t, a=a, stabs=list(stabs), dir=d, reduction=reduction)


MILL = [C(1, "0.80", "0.85", ["0.90", "0.75"]), C(2, "0.55", "0.75", ["0.80", "0.60"], "against"),
        C(3, "0.45", "0.60", ["0.70"]), C(4, "0.08", "0.40", ["0.40"], "against"), C(5, "0.00", None, [])]
MILL_OPEN = ["0.50", "0.35"]


def with_(cands, i, **kw):
    out = [dict(c) for c in cands]
    out[i].update(kw)
    return out


# ------------------------------------------------------------------ Section 2
def section2():
    s = "2"
    code, out, R, V, P = run(with_(MILL, 3, t="0.01"), MILL_OPEN)
    ok(s, code == 0 and [c.id for c in V["kept"]] == ["S1", "S2", "S3", "S4"], "τ 0.001: S4 at 0.01 is kept")
    ok(s, (r3(V["rho"]), r3(V["abar"]), r3(V["tbar"])) == ("0.200", "0.650", "0.453"), "τ 0.001, S4 at 0.01: ρ 0.200, ā 0.650, t̄ 0.453")
    ok(s, V["ES"] == F(1063, 2000) and r3(V["ES"]) == "0.532", "τ 0.001, S4 at 0.01: ES = 1063/2000 = 0.532")
    ok(s, r3(V["CS"]) == "0.601" and r3(V["Sbar"]) == "0.577", "τ 0.001, S4 at 0.01: CS 0.601, S̄ 0.577")
    code, out, R, V, P = run(with_(MILL, 3, t="0.01"), MILL_OPEN, tau="0.01")
    ok(s, [c.id for c in V["aside"]] == ["S4", "S5"] and V["aside"][0].reason_class == "below threshold"
       and V["aside"][0].dir == "against", "τ 0.01: S4 set aside below threshold, its direction kept")
    ok(s, V["rho"] == F(2, 5) and r3(V["abar"]) == "0.733" and V["tbar"] == F(3, 5), "τ 0.01: ρ 0.400, ā 0.733, t̄ 0.600")
    ok(s, V["ES"] == F(49, 75) and r3(V["ES"]) == "0.653", "τ 0.01: ES = 49/75 = 0.653")
    ok(s, r3(V["CS"]) == "0.666" and V["Sbar"] == F(21, 31) and r3(V["Sbar"]) == "0.677", "τ 0.01: CS 0.666, S̄ = 21/31 = 0.677")
    base = run(with_(MILL, 3, t="0.01"), MILL_OPEN, tau="0.01")[3]
    changed = run(with_(MILL, 3, t="0.01", a="0.95", stabs=["0.05"], dir="for"), MILL_OPEN, tau="0.01")[3]
    keys = ("abar", "tbar", "ES", "E", "O", "theta", "CS", "Sbar")
    ok(s, all(base[k] == changed[k] for k in keys) and base["shaky"] == changed["shaky"] and base["tally"] == changed["tally"],
       "changing a set-aside item's directness, Stab and direction changes no kept-set quantity, the shaky share, or the tally")


# ------------------------------------------------------------------ Section 3
def section3():
    s = "3"
    es = lambda a, t: F(2, 5) * F(a) + F(3, 5) * F(t)
    ok(s, es("0.752", "0.748") == F(937, 1250) and r3(es("0.752", "0.748")) == "0.750", "ā 0.752, t̄ 0.748: ES = 937/1250 = 0.7496, shown 0.750")
    ok(s, es("0.752", "0.748") < F(3, 4), "… and it is below 0.75, so moderate")
    ok(s, es("0.748", "0.752") == F(469, 625) and es("0.748", "0.752") > F(3, 4) and r3(es("0.748", "0.752")) == "0.750",
       "swapped: ES = 469/625 = 0.7504, shown 0.750, high")
    # both fixtures reachable with five two-decimal values
    a5 = ["0.76", "0.76", "0.75", "0.75", "0.74"]
    ok(s, sum(F(x) for x in a5) / 5 == F("0.752"), "a mean of 0.752 is reachable with five two-decimal values")
    code, out, R, V, P = run([C(i + 1, t, a, ["0.80"]) for i, (a, t) in enumerate(zip(a5, ["0.75", "0.75", "0.75", "0.75", "0.74"]))])
    ok(s, code == 0 and V["ES"] == F(937, 1250) and V["band"] == "moderate engagement" and "0.750" in out,
       "look.py: ES 0.7496 displayed 0.750, band moderate")
    code, out, R, V, P = run([C(i + 1, t, a, ["0.80"]) for i, (a, t) in enumerate(zip(["0.75", "0.75", "0.75", "0.75", "0.74"], a5))])
    ok(s, code == 0 and V["ES"] == F(469, 625) and V["band"] == "high engagement", "look.py: ES 0.7504 displayed 0.750, band high")
    a8 = ["0.50"] * 7 + ["0.51"]
    code, out, R, V, P = run([C(i + 1, "0.50", a, ["0.80"]) for i, a in enumerate(a8)])
    ok(s, V["abar"] == F(401, 800) and V["ES"] == F(1001, 2000), "ā = 401/800, ES = 1001/2000 = 0.5005")
    ok(s, r3(V["ES"]) == "0.501" and str(look.to_d(V["ES"]).quantize(D("0.001"), rounding=ROUND_HALF_EVEN)) == "0.500",
       "0.5005 displays 0.501 half away from zero (0.500 under half to even)")
    ok(s, es("1.00", "0.30") == F("0.58"), "all kept weak: ES ≤ 0.40 + 0.60 × 0.30 = 0.580")
    worst = max(es(F(a, 100), F(t, 100)) for a in range(0, 101) for t in range(1, 31))
    ok(s, worst == F("0.58") and worst < F(3, 4), "exhaustive two-decimal grid: the weak-bearing maximum is 0.580, never high")
    ok(s, es("0.30", "0.20") == F("0.24"), "a lone weak secondary (0.30, 0.20): ES 0.240, no band")
    ok(s, es("0.98", "0.20") == F("0.512") and F(1, 2) <= es("0.98", "0.20") < F(3, 4), "on-topic but weak (0.98, 0.20): ES 0.512, moderate")


# ------------------------------------------------------------------ Section 4
def section4():
    s = "4"
    code, out, R, V, P = run([dict(c) for c in MILL])
    ok(s, code == 0 and V["O"] == 0 and V["theta"] == 0 and r3(V["CS"]) == "0.736", "p = 0 on Mill Road: CS = √0.542 = 0.736")
    fixtures = {
        "A": ([C(1, "0.50", "0.60", ["0.80"]), C(2, "0.50", "0.60", ["0.80"]), C(3, "0.30", "0.50", ["0.80"])], ["1.00", "1.00"],
              ("0.487", "0.438", "0.800"), ("0.540", "0.424", "0.800")),
        "B": ([C(1, "0.50", "0.60", ["0.80"]), C(2, "0.50", "0.60", ["0.80"]), C(3, "0.05", "0.10", ["0.30"])], ["0.50"],
              ("0.383", "0.510", "0.514"), ("0.540", "0.600", "0.800")),
        "C": ([C(1, "0.40", "0.50", ["0.60"]), C(2, "0.40", "0.50", ["0.60"]), C(3, "0.20", "1.00", ["0.95"])], ["0.50"],
              ("0.467", "0.558", "0.684"), ("0.440", "0.520", "0.600")),
    }
    for name, (cands, opens, kept3, aside3) in fixtures.items():
        V3 = run(cands, opens)[3]
        V2 = run(with_(cands, 2, t="0.00"), opens)[3]
        got3 = (r3(V3["ES"]), r3(V3["CS"]), r3(V3["Sbar"]))
        got2 = (r3(V2["ES"]), r3(V2["CS"]), r3(V2["Sbar"]))
        ok(s, got3 == kept3 and got2 == aside3, f"Case {name}: kept {got3} vs set aside {got2}")
        ok(s, look.band_of(F(cands[2]["t"])) == "weak", f"Case {name}: the toggled item bears weakly")
    VA3, VA2 = run(fixtures["A"][0], fixtures["A"][1])[3], run(with_(fixtures["A"][0], 2, t="0.00"), fixtures["A"][1])[3]
    ok(s, VA2["ES"] > VA3["ES"] and VA2["CS"] < VA3["CS"], "Case A: ES rises, CS drops")
    VB3, VB2 = run(fixtures["B"][0], fixtures["B"][1])[3], run(with_(fixtures["B"][0], 2, t="0.00"), fixtures["B"][1])[3]
    ok(s, VB2["ES"] > VB3["ES"] and VB2["CS"] > VB3["CS"] and VB2["Sbar"] > VB3["Sbar"], "Case B: ES, CS and S̄ all rise")
    VC3, VC2 = run(fixtures["C"][0], fixtures["C"][1])[3], run(with_(fixtures["C"][0], 2, t="0.00"), fixtures["C"][1])[3]
    ok(s, VC2["ES"] < VC3["ES"] and VC2["CS"] < VC3["CS"] and VC2["Sbar"] < VC3["Sbar"], "Case C: ES, CS and S̄ all drop")


# ------------------------------------------------------------------ Section 5
def section5():
    s = "5"
    pillars = [C(i, "0.80", "0.80", ["0.90"]) for i in (1, 2, 3)]
    V = run(pillars + [C(4, "0.02", "0.80", ["0.10"])])[3]
    ok(s, V["Sbar"] == F(3, 10) and V["shaky"]["of_E"] == F(1, 121) and r3(V["shaky"]["of_E"]) == "0.008",
       "three pillars and a weak remark: S̄ 0.300, shaky share 1/121 = 0.008 of E")
    W = run(pillars + [C(4, "0.80", "0.80", ["0.10"])])[3]
    ok(s, W["Sbar"] == F(3, 10) and W["shaky"]["of_E"] == F(1, 4), "a collapsing fourth pillar: S̄ 0.300, shaky share 0.250 of E")
    ok(s, W["shaky"]["of_E"] / V["shaky"]["of_E"] == F(121, 4), "the shaky share grows 30.25-fold while S̄ is unchanged")
    V = run([C(1, "0.60", "0.60", ["0.80", "0.30"], reduction="maximum"), C(2, "0.60", "0.60", ["0.80"])])[3]
    ok(s, V["kept"][0].stab_i == F(4, 5) and V["shaky"]["total"] == 0 and V["shaky_count"] == 1,
       "maximum rule: Stabᵢ 0.80, no shaky share, the 0.30 claim still counted Shaky")
    base = run(MILL, MILL_OPEN)[3]
    swapped = [dict(c, dir={"for": "against", "against": "for"}.get(c["dir"], c["dir"])) for c in MILL]
    sw = run(swapped, MILL_OPEN)[3]
    keys = ("rho", "abar", "tbar", "ES", "E", "O", "theta", "CS", "Sbar")
    ok(s, all(base[k] == sw[k] for k in keys) and base["shaky"]["total"] == sw["shaky"]["total"],
       "swapping for and against leaves every score and total unchanged")
    ok(s, sw["tally"]["for"] == (2, F("0.63")) and sw["tally"]["against"] == (2, F("1.25"))
       and sw["shaky"]["for"] == F("0.08") and sw["shaky"]["against"] == 0, "… and swaps the tally and the shaky share's side")
    V = run([C(1, "0.90", "0.90", ["0.80"], "against"), C(2, "0.90", "0.90", ["0.80"], "against"), C(3, "0.90", "0.90", ["0.80"], "for")])[3]
    ok(s, V["ES"] == F(9, 10) and V["band"] == "high engagement" and r3(V["CS"]) == "0.949"
       and V["tally"]["against"] == (2, F("1.80")) and V["tally"]["for"] == (1, F("0.90")),
       "opposition-dominated look: ES 0.900 high, CS 0.949, tally against 1.80, for 0.90")


# ------------------------------------------------------------------ Section 6
def section6():
    s = "6"
    code, out, R, V, P = run([C(1, "0.50", "0.50", ["0.80"]), C(2, "0.40", "0.60", ["0.70"])])
    ok(s, V["k"] == 0 and V["rho"] == 0 and "Nothing set aside (ρ = 0); no leftover is required." in out, "Case 2 with ρ = 0")
    code, out, R, V, P = run(with_(MILL, 1, a="unavailable | not judged"), MILL_OPEN)
    ok(s, all(isinstance(V[k], look.St) and V[k].kind == "unavailable" for k in ("abar", "ES", "CS")) and V["band"] is None,
       "directness unavailable: ā, ES, its band and CS unavailable")
    ok(s, V["tbar"] == F("0.47") and V["E"] == F("1.88") and V["O"] == F("0.85") and V["theta"] == F(85, 273)
       and V["Sbar"] == F(56, 97) and V["rho"] == F(1, 5) and V["tally"]["for"] == (2, F("1.25")),
       "… while t̄, E, O, θ, S̄, the tally and ρ keep their values")
    code, out, R, V, P = run(with_(MILL, 2, stabs=["unavailable | not assessable"]), MILL_OPEN)
    ok(s, isinstance(V["Sbar"], look.St) and isinstance(V["shaky"], look.St) and V["ES"] == F("0.542")
       and V["CS"] is not None and not isinstance(V["CS"], look.St), "a claim's Stab unavailable: S̄ and shaky share unavailable; ES and CS keep values")


# ------------------------------------------------------------------ Section 8
def section8():
    s = "8"
    kept4 = [c for c in MILL if c["t"] != "0.00"]
    for val in ("0.00", "1.00"):
        xin = {c["id"]: ("0.50", val) for c in kept4}
        V = run(MILL, MILL_OPEN, extended=True, xin=xin)[3]
        ok(s, V["X2"] == F(val) and V["X2"] + V["X2o"] == 1, f"X2 with every σᵢ = {val}: P(self-pointing) = {val}")
    xin = {"S1": ("0.70", "0.20"), "S2": ("0.80", "0.10"), "S3": ("0.50", "0.30"), "S4": ("0.30", "0.40")}
    V = run(MILL, MILL_OPEN, extended=True, xin=xin, base_u="0.40")[3]
    dup = MILL[:4] + [dict(c, id=c["id"].replace("S", "T")) for c in MILL[:4]] + [MILL[4]]
    xin2 = dict(xin, **{k.replace("S", "T"): v for k, v in xin.items()})
    Vd = run(dup, MILL_OPEN * 2, extended=True, xin=xin2, base_u="0.40")[3]
    ok(s, Vd["X1"] == V["X1"] and Vd["X2"] == V["X2"], "X1 and X2 are unchanged when every kept secondary is duplicated")
    clampu = lambda u, rho: look.clamp(F(u) + F(1, 20) * F(rho), F(1, 4), F(9, 10))
    ok(s, clampu("0.15", 1) == F(1, 4) and F("0.15") + F(1, 20) == F(1, 5), "floor: base 0.15 with ρ 1 gives 0.20, clamped to 0.250")
    ok(s, all(clampu(F(u, 100), 1) == F(1, 4) for u in range(0, 21)), "floor: every base up to 0.20 stays at 0.250 even with ρ 1")
    ok(s, clampu("0.10", 0) == F(1, 4), "floor: a base of 0.10 is raised to 0.250 (reported higher than declared)")
    ok(s, clampu("0.95", 0) == F(9, 10), "ceiling: base 0.95 with ρ 0 is lowered to 0.900")
    allz = [dict(c, t="0.00") for c in MILL]
    code, out, R, V, P = run(allz, MILL_OPEN, extended=True, base_u="0.40")
    ok(s, code == 0 and V["X3"] == F(9, 20) and str(V["X1"]) == "undefined (nothing kept)", "Case 3: X3 = 0.450 from ρ alone; X1 undefined (nothing kept)")
    code, out, R, V, P = run(MILL, MILL_OPEN, extended=True)
    ok(s, isinstance(V["X3"], look.St) and V["X3"].kind == "not applicable", "no base figure declared: X3 not applicable")


# ------------------------------------------------------------------ Section 9
def section9():
    s = "9"
    WA, WT = F(2, 5), F(3, 5)

    def schemes(which, frac):
        """New (wa, wt) for a ±frac move of one weight, under both conventions."""
        out = {}
        for sign in (1, -1):
            k = 1 + sign * frac
            if which == "a":
                na = WA * k
                out[("sum", sign)] = (na / (na + WT), WT / (na + WT))
                out[("comp", sign)] = (na, 1 - na)
            else:
                nt = WT * k
                out[("sum", sign)] = (WA / (WA + nt), nt / (WA + nt))
                out[("comp", sign)] = (1 - nt, nt)
        return out

    def max_des(ws):
        return max(abs(w[0] - WA) for w in ws)

    def max_dcs(ws):
        return max(max(abs(sqrt(w[0]) - sqrt(WA)), abs(sqrt(w[1]) - sqrt(WT))) for w in ws)

    expected = {  # (param, scheme): (ΔES 10%, ΔES 20%, ΔCS 10%, ΔCS 20%, Mill Road ΔES at 20%)
        ("a", "sum"): ("0.025", "0.052", "0.020", "0.043", "0.009"),
        ("t", "sum"): ("0.026", "0.055", "0.020", "0.042", "0.010"),
        ("a", "comp"): ("0.040", "0.080", "0.032", "0.067", "0.014"),
        ("t", "comp"): ("0.060", "0.120", "0.049", "0.103", "0.022"),
    }
    for (which, sch), exp in expected.items():
        w10 = [v for k, v in schemes(which, F(1, 10)).items() if k[0] == sch]
        w20 = [v for k, v in schemes(which, F(1, 5)).items() if k[0] == sch]
        got = (r3(max_des(w10)), r3(max_des(w20)), r3(max_dcs(w10)), r3(max_dcs(w20)), r3(max_des(w20) * F("0.18")))
        ok(s, got == exp, f"w{which} {sch}: max |ΔES| {got[0]}/{got[1]}, max |ΔCS| {got[2]}/{got[3]}, Mill Road |ΔES| ≤ {got[4]}")
    # the closed forms are attained: check by brute force over a two-decimal grid at θ = 0
    w = schemes("t", F(1, 5))[("comp", -1)]
    grid = [(F(a, 20), F(t, 20)) for a in range(21) for t in range(21)]
    bf_es = max(abs((w[0] - WA) * (a - t)) for a, t in grid)
    bf_cs = max(abs(sqrt(w[0] * a + w[1] * t) - sqrt(WA * a + WT * t)) for a, t in grid)
    ok(s, bf_es == abs(w[0] - WA) and abs(bf_cs - max_dcs([w])) < D("1e-40"), "grid search attains the closed-form maxima (wt −20%, complementary)")
    ok(s, schemes("t", F(1, 5))[("comp", -1)] == (F(13, 25), F(12, 25)), "complementary −20% on wt inverts the ranking: (0.52, 0.48)")
    ok(s, all(v[1] > v[0] > 0 for k, v in schemes("a", F(1, 5)).items() if k[0] == "sum")
       and all(v[1] > v[0] > 0 for k, v in schemes("t", F(1, 5)).items() if k[0] == "sum"), "divide-by-sum keeps wt > wa > 0 at ±20%")
    ok(s, look.rnd(F(1, 20) * F(1, 10), 3) == D("0.005") and look.rnd(F(1, 20) * F(1, 5), 3) == D("0.010"), "β ±10%/±20%: |Δu| ≤ 0.005/0.010")
    ok(s, F(9, 10) * F(6, 5) > 1, "u_max +20% would exceed 1, so the upward move is capped at 1.00 (+11.1%)")
    tauvals = [F(1, 1000) * k for k in (F(4, 5), F(9, 10), F(11, 10), F(6, 5))]
    declared = [F(n, 100) for n in range(0, 101)]
    ok(s, all((t <= tv) == (t == 0) for tv in tauvals for t in declared), "τ ±10%/±20%: no two-decimal traction changes class")
    # duplication invariance and splitting
    base = run(MILL, MILL_OPEN)[3]
    dup = MILL[:4] + [dict(c, id=c["id"].replace("S", "T")) for c in MILL[:4]] + [MILL[4], dict(MILL[4], id="T5")]
    Vd = run(dup, MILL_OPEN * 2)[3]
    ok(s, all(Vd[k] == base[k] for k in ("rho", "abar", "tbar", "ES", "theta", "CS", "Sbar"))
       and Vd["shaky"]["of_E"] == base["shaky"]["of_E"], "duplicating every row leaves ρ, the means, ES, θ, CS, S̄ and the shaky ratio unchanged")
    ok(s, Vd["E"] == 2 * base["E"] and Vd["O"] == 2 * base["O"] and Vd["tally"]["for"][1] == 2 * base["tally"]["for"][1],
       "… and doubles E, O and the tally sums")
    split = MILL[:4] + [dict(MILL[0], id="S6")] + [MILL[4]]
    Vs = run(split, MILL_OPEN)[3]
    ok(s, Vs["E"] > base["E"] and Vs["theta"] < base["theta"], "splitting one kept secondary raises E and lowers θ")
    Vo = run(MILL, MILL_OPEN + ["0.50"])[3]
    ok(s, Vo["O"] > base["O"] and Vo["theta"] > base["theta"], "splitting one open question raises O and θ")


def main():
    for f in (section2, section3, section4, section5, section6, section8, section9):
        f()
    by = {}
    for sec, good, label in RESULTS:
        by.setdefault(sec, []).append((good, label))
    total = len(RESULTS)
    passed = sum(1 for _, g, _ in RESULTS if g)
    for sec in sorted(by):
        n = len(by[sec])
        print(f"Section {sec}: {sum(g for g, _ in by[sec])} of {n} fixture checks passed")
        for g, label in by[sec]:
            if not g:
                print("  FAILED:", label)
    print(f"metrics_checks.py: {passed} of {total} fixture checks passed.")
    print("ALL PASSED" if passed == total else "SOME CHECKS FAILED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
