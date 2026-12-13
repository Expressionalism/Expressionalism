Volume Three

# Metrics Checks

Consistency, Boundary, and Sensitivity Checks for the Toolkit and the Formal Model

## Overview and Scope

This chapter checks the calculation, classification, status, validation, and sensitivity rules of Expressionalism across *The Expressionalism Framework* (Volume Two, Part One), *The Formal Model* (Volume Two, Part One), and *Expressionalism Toolkit* (Volume Two, Part Two). *Expressionalism Toolkit* is the sole authority for every formula, default value, band, threshold, and operational rule; every formula restated here cites its Toolkit Worksheet step verbatim.

**What these checks show — and do not show.** A passing check shows internal consistency: that the stated rules, applied as written to stated inputs, yield unambiguous, exact, and replayable results, and that the governing chapters agree where they overlap. Passing checks do not show that the formulas are uniquely correct, that the default weights or cut-points are optimal, that a runner’s declared values were well judged, that real inputs behave like constructed fixtures, that any output measures meaning, or that the Framework’s philosophical claims are true. Calculation remains one judgment among others inside a look; exact arithmetic makes that judgment inspectable and repeatable without making it objective.

**Three verification layers.** Every result reported in this chapter comes from one of three sources, kept distinct throughout:

- **The calculation script’s self-test (106 checks).** The calculation script that accompanies the Toolkit online (*look.py*, Python standard library only) includes a built-in self-test (*look.py --selftest*) that executes 106 deterministic checks in exact rational arithmetic, with square roots evaluated to 50 significant decimal digits and a separate decimal recomputation at Worksheet W8. All 106 pass on Python 3.11, 3.12, and 3.13. Each section below names the self-test checks it relies on.

- **The fixture checks (65 checks).** A second script, *metrics_checks.py*, published beside *look.py*, recomputes every constructed fixture and every algebraic bound this chapter reports outside the self-test. Fixture looks are written as runner blocks and passed through *look.py* itself, so the values checked are the values the calculation script produces; algebraic bounds are checked by exact evaluation and, where a bound is claimed to be attained, by exhaustive search over two-decimal inputs. All 65 pass. Each section below names the fixture checks it relies on.

- **Cross-document consistency reading.** A non-computed reading confirms that *The Expressionalism Framework*, *The Formal Model*, and *Expressionalism Toolkit* state matching rules, domains, population cases, and status conventions wherever they overlap (Section 10).

### Summary of Verification Coverage

| **Section**                                 | **Scope**                                                                                                       | **Self-test checks** | **Fixture checks** |
|---------------------------------------------|-----------------------------------------------------------------------------------------------------------------|----------------------|--------------------|
| 1\. Mill Road Worked Example                | Complete replay of W1–W8, displays, and final assembly                                                          | 33                   | —                  |
| 2\. Threshold, Setting Aside, and Means     | W1–W3, reason classes, raised τ = 0.01, set-aside isolation                                                     | 2                    | 9                  |
| 3\. Engagement Score and Cut-Points         | W4 exact ties, record versus display, half-away-from-zero rounding, weak-bearing ceiling                        | 5                    | 12                 |
| 4\. Totals, Open Share, and Combined Score  | W5, p = 0, geometric mean, Step 3.1 non-monotonicity                                                            | 4                    | 10                 |
| 5\. Claim Stability, Shaky Share, and Tally | W6–W7, Stab = 0 versus unavailable, maximum reduction, direction-neutrality                                     | 2                    | 7                  |
| 6\. Exceptional Populations and Statuses    | Cases 1–4, domain gates, status precedence, selective propagation                                               | 17                   | 4                  |
| 7\. Yield, Recap, and Input Validation      | Coherence rules, what a yield does not confirm, the candidate cap, 14 validation errors, --force, block parsing | 35                   | —                  |
| 8\. Extended Readings (X1–X3)               | Topical clustering, two-mode reading, numerical adequacy figure                                                 | 8                    | 9                  |
| 9\. Bounded Sensitivity and Invariance      | Global ±10–20% bounds on weights, τ, β, u_min, u_max; duplication and splitting                                 | —                    | 14                 |
| 10\. Cross-Document Consistency             | Framework, Formal Model, and Toolkit overlap reading                                                            | —                    | —                  |
| Total                                       | All passing                                                                                                     | 106                  | 65                 |

**Arithmetic and display conventions.** Declared runner values are entered to two decimals and read as exact rationals; τ is read exactly as entered within \[0.0001, 0.01\]. Every rational step is evaluated in exact fractional arithmetic, and the square root in Worksheet W5 is evaluated to 50 significant decimal digits. Classifications and flags are always decided on recorded exact values, never on rounded displays: tᵢ ≤ τ sets aside; Stab \< 0.50 flags Shaky (0.50 is not); Stab \< 0.20 triggers the bottom-band reading note; and an engagement score equal to 0.25, 0.50, or 0.75 enters the higher band. Computed figures, θ included, are displayed to three decimals, rounded half away from zero, in the yield line as everywhere, while sums of declared two-decimal values (E, O, the direction tally sums, and the per-direction shaky-share sums) are exact at two decimals (*Expressionalism Toolkit*, Calculation Worksheet and Comparisons at a Threshold).

## 1. Mill Road Worked Example Verification

The Mill Road bridge look (*Expressionalism Toolkit*, Calculation Worksheet, A Worked Example) serves as the canonical end-to-end fixture across all eight core Worksheet steps (W1–W8). Its evaluated set holds N = 5 candidates (S1–S5), τ = 0.001, two open questions (U1 = 0.50, U2 = 0.35), and S5 declared 0.00 as leftover. The self-test executes 33 checks on this fixture: 29 covering W1–W8 arithmetic, band classification, the displayed line, the yield line with θ to three decimals, the Set Aside table, and the absence of a Recap note, a cap note, and any edition stamp in the output (self-test checks 1–29); and 4 verifying complete final assembly with every default output slot in template order (checks 30–33). The Extended fixture, which applies topical overlaps (0.70, 0.80, 0.50, 0.30), self-pointing shares (0.20, 0.10, 0.30, 0.40), and base adequacy figure u = 0.40 to the same four kept secondaries, is counted in Section 8; its values are listed here for completeness.

| **Step / Quantity**           | **Exact Rational / Algebraic Value**      | **Six-Digit Truncation**   | **Display**            | **Status** |
|-------------------------------|-------------------------------------------|----------------------------|------------------------|------------|
| W1 Classification             | S5 set aside (leftover); S1–S4 kept       | N = 5, m = 4, k = 1, p = 2 | —                      | Pass       |
| W2 Set-aside share ρ          | 1 / 5                                     | 0.2                        | 0.200                  | Pass       |
| W3 Mean directness ā          | 13 / 20                                   | 0.65                       | 0.650                  | Pass       |
| W3 Mean traction t̄            | 47 / 100                                  | 0.47                       | 0.470                  | Pass       |
| W4 Engagement score ES        | 271 / 500 (0.26 + 0.282)                  | 0.542                      | 0.542 (moderate)       | Pass       |
| W5 Established total E        | 47 / 25                                   | 1.88                       | 1.88                   | Pass       |
| W5 Open total O               | 17 / 20                                   | 0.85                       | 0.85                   | Pass       |
| W5 Open share θ               | 85 / 273                                  | 0.311355…                  | 0.311                  | Pass       |
| W5 Established share 1 − θ    | 188 / 273                                 | 0.688644…                  | 0.689                  | Pass       |
| W5 Product ES × (1 − θ)       | 12737 / 34125                             | 0.373245…                  | —                      | Pass       |
| W5 Combined score CS          | √(12737 / 34125)                          | 0.610938…                  | 0.611                  | Pass       |
| W6 Reciprocal sum Σ 1/Stabᵢ   | 97 / 14                                   | 6.928571…                  | —                      | Pass       |
| W6 Overall claim stability S̄  | 56 / 97                                   | 0.577319…                  | 0.577                  | Pass       |
| W6 Lowest Stabᵢ & Shaky count | 2 / 5 (S4); 1 Shaky claim                 | 0.40                       | 0.40 (S4); 1           | Pass       |
| W6 Shaky share                | against 2 / 25; ratio 2 / 47 of E         | 0.042553…                  | 0.08; 0.043 of E       | Pass       |
| W7 Direction tally            | for 2 (5/4); against 2 (63/100); both 0   | exact                      | for 1.25; against 0.63 | Pass       |
| W8 Check                      | 8 quantities recomputed from raw inputs   | discrepancy \< 10⁻³⁰       | all 8 agree            | Pass       |
| X1 Topical clustering c̄       | 23 / 40                                   | 0.575                      | 0.575                  | Pass       |
| X2 Two-mode reading           | P(self) = 191 / 940; P(other) = 749 / 940 | 0.203191… / 0.796808…      | 0.203 / 0.797          | Pass       |
| X3 Numerical adequacy u       | 41 / 100 (0.40 + 0.05 × 0.2)              | 0.41                       | 0.410                  | Pass       |

Every displayed figure matches *Expressionalism Toolkit* exactly, including the one-line yield display: “Partly settled — established: for 1.25, against 0.63; open 0.85 (θ 0.311; m 4, p 2).” The self-test asserts that θ is printed to three decimals in that line and never to two (checks 23–24). At W8, recomputing all eight quantities from the raw declared strings by a separate 50-digit decimal routine reproduces every value to within 10⁻³⁰, confirming that recomputing from raw inputs avoids the rounding drift that occurs when recomputing CS from displayed θ (√(0.542 × 0.689) = 0.611095… versus 0.610938…).

## 2. Threshold Check, Setting Aside, and Kept-Set Means (W1–W3)

**Rules (*Expressionalism Toolkit*, Worksheets W1–W3).** Each evaluated item’s recorded traction tᵢ is compared with τ ∈ \[0.0001, 0.01\] (default 0.001). Items with tᵢ ≤ τ are set aside (reason class *leftover* if tᵢ = 0.00; *below threshold* if 0 \< tᵢ ≤ τ); items with tᵢ \> τ form the kept set of size m; items with unavailable traction are *unclassified* and remain counted in N. Set-aside share and kept-set means are:

ρ = k / N

ā = (1/m) Σᵢ aᵢ

t̄ = (1/m) Σᵢ tᵢ

**Default anchors versus raised threshold.** Under default two-decimal anchors, a declared traction is either 0.00 or at least 0.01. Consequently, at every τ in \[0.0001, 0.01), only a declared 0.00 is set aside, as *leftover*. Raising τ to its upper bound 0.01 is the sole way a declared positive traction (0.01) enters the *below threshold* class. What is self-tested and what is a fixture are kept apart:

- **Self-tested (checks 61–62).** On the Mill Road fixture with S4’s traction set to 0.01 and τ raised to 0.01, S4 is set aside as *below threshold*, and its reason states that the setting, not a judgment of no difference, set it aside.

- **Fixture checks (*metrics_checks.py*, Section 2, 9 checks).** With S4 at 0.01 and τ = 0.001, S4 stays kept: ρ = 0.200, ā = 0.650, t̄ = 0.453, ES = 1063/2000 = 0.532, CS = 0.601, S̄ = 0.577. Raising τ to 0.01 sets S4 aside with its declared direction preserved in the record, stepping ρ to 0.400, ā to 0.733, t̄ to 0.600, ES to 49/75 = 0.653, CS to 0.666, and S̄ to 21/31 = 0.677. Changing a set-aside item’s directness, Stab, and direction leaves ā, t̄, ES, E, O, θ, CS, S̄, the shaky share, and the direction tally identically unchanged.

**Set-aside share isolation.** ρ is the set-aside share, the share of evaluated items set aside (k / N), and nothing more. When N = 0 the run halts and ρ is not reported; ρ is never substituted with 0, never enters E, O, θ, ES, CS, or S̄, and stays outside the Extended two-mode reading (X2).

## 3. Engagement Score, Cut-Points, and Rounding (W4)

**Rule (*Expressionalism Toolkit*, Worksheet W4).** Over the m ≥ 1 kept secondaries:

ES = clamp(0.40 ā + 0.60 t̄, 0, 1)

Engagement bands (provisional working conventions, revisable under P8) are read from the exact recorded ES: 0.75 or above, *high engagement*; 0.50 to below 0.75, *moderate*; 0.25 to below 0.50, *low*; below 0.25, no band (value reported alone).

- **Exact cut-point ties (self-test checks 63–67).** Single-secondary looks with (a₁, t₁) equal to (0.75, 0.75), (0.50, 0.50), (0.25, 0.25), and (0.10, 0.30) produce exact ES values of 0.75, 0.50, 0.25, and 0.22, classifying as *high*, *moderate*, *low*, and *no band* respectively — verifying that equality at a cut-point enters the higher band and that exact decimal arithmetic avoids binary floating-point drift (0.1 + 0.2 = 0.3 exactly).

- **Record-versus-display band separation (fixture checks).** Take m = 5 kept secondaries with ā = 0.752 and t̄ = 0.748, a pair of means reachable with five two-decimal values: exact ES = 0.40(0.752) + 0.60(0.748) = 937/1250 = 0.7496, which displays as 0.750 yet classifies as *moderate* because 0.7496 \< 0.75. Swapping the two means (ā = 0.748, t̄ = 0.752) yields exact ES = 469/625 = 0.7504, which also displays as 0.750 yet classifies as *high*. Both looks are run through *look.py*, which reports each band from the recorded value.

- **Half-away-from-zero display rounding (fixture checks).** With m = 8 kept secondaries, seven directnesses at 0.50 and one at 0.51 (ā = 401/800 = 0.50125) and t̄ = 0.50 give exact ES = 1001/2000 = 0.5005, which displays as 0.501 under half away from zero (whereas half-to-even rounding would display 0.500). Exact rational storage guarantees that the display rule is applied to the exact half rather than a binary approximation.

- **Weak-bearing ceiling and single-item behavior (fixture checks).** Because traction carries weight 0.60, any look whose kept secondaries all bear weakly (tᵢ ≤ 0.30) satisfies ES ≤ 0.40(1.00) + 0.60(0.30) = 0.580; an exhaustive search over two-decimal means confirms that 0.580 is the maximum, so uniformly weak bearing can never reach *high engagement*, even at perfect directness. A weak lone kept secondary at (a₁ = 0.30, t₁ = 0.20) yields ES = 0.240 (*no band*), and an on-topic weak-bearing look at (ā = 0.98, t̄ = 0.20) yields ES = 0.512 (*moderate*), which is why ā and t̄ are always reported beside ES so a reader sees at once whether bearing itself is strong.

## 4. Totals, Open Share, and Combined Score (W5)

**Rules (*Expressionalism Toolkit*, Worksheet W5).** Over the m kept secondaries and p open questions (excluding set-aside items and the edge):

E = Σᵢ tᵢ

O = Σⱼ oⱼ

θ = O / (E + O)

CS = √(ES × (1 − θ))

For every look with m ≥ 1, every kept traction satisfies tᵢ \> τ \> 0, so E \> 0 holds strictly and E + O \> 0 never divides by zero, placing θ ∈ \[0, 1) and CS ∈ \[0, 1\]. Because every open weight satisfies oⱼ \> 0, O = 0 holds if and only if p = 0. E totals the bearing the kept secondaries would have if they hold; it is not a measure of whether they hold, which is claim stability (Section 5).

- **No open questions (self-test checks 39–41 and 43).** Removing U1 and U2 from Mill Road with the explicit line “open_questions: none” gives O = 0, θ = 0 (shown 0.000 in the yield line), 1 − θ = 1, and CS = √0.542 = 0.736206… (displayed 0.736); omitting the explicit line is refused. Because CS is a geometric mean, it exceeds ES whenever 1 − θ \> ES — confirming *Expressionalism Toolkit*’s reading rule that CS balances engagement and established share rather than discounting ES.

- **Non-monotonicity when setting aside a weak bearing item (fixture checks, 10).** *Expressionalism Toolkit* (Step 3.1) states that setting aside a weak bearing item *often* inflates ES and *can* inflate S̄ or CS, rather than claiming unconditional increase. In each fixture below the toggled item S3 bears weakly, so the rules forbid setting it aside; the right-hand column shows what a wrongly declared 0.00 would do. Three exact three-candidate fixtures confirm all three directions:

| **Fixture (S1, S2 kept; S3 toggled)**                                      | **Kept (m = 3): ES / CS / S̄** | **S3 Set Aside (m = 2): ES / CS / S̄** | **Behavior Verified**                                           |
|----------------------------------------------------------------------------|-------------------------------|---------------------------------------|-----------------------------------------------------------------|
| Case A: S1–S2 (a 0.60, t 0.50, Stab 0.80); S3 (0.50, 0.30, 0.80); O = 2.00 | 0.487 / 0.438 / 0.800         | 0.540 / 0.424 / 0.800                 | ES rises; CS drops (the drop in 1 − θ outweighs the rise in ES) |
| Case B: S1–S2 (0.60, 0.50, 0.80); S3 (0.10, 0.05, 0.30); O = 0.50          | 0.383 / 0.510 / 0.514         | 0.540 / 0.600 / 0.800                 | ES, CS, and S̄ all rise                                          |
| Case C: S1–S2 (0.50, 0.40, 0.60); S3 (1.00, 0.20, 0.95); O = 0.50          | 0.467 / 0.558 / 0.684         | 0.440 / 0.520 / 0.600                 | ES, CS, and S̄ all drop (high directness and high Stab lost)     |

## 5. Claim Stability, Shaky Share, and Direction Tally (W6–W7)

**Rules (*Expressionalism Toolkit*, Worksheets W6–W7).** Each kept secondary’s required claims reduce to one value Stabᵢ by taking their minimum (or a declared alternative rule when claims are alternatives). Overall claim stability is the unclamped harmonic mean over the kept set, paired with the lowest Stabᵢ, the count of Shaky claims (Stab \< 0.50), and the shaky share of E (reported per direction, in total, and as a ratio of E):

S̄ = m / Σᵢ (1 / Stabᵢ)

shaky share = (Σ of tᵢ over i with Stabᵢ \< 0.50) / E

- **Zero limit versus unavailable precedence (self-test checks 59–60).** Setting one required claim’s Stab to 0.00 drives S̄ to 0 by continuity (no division-by-zero error). When another claim’s Stab is *unavailable* in the same look, *unavailable* takes strict precedence over 0, so S̄, lowest Stabᵢ, and shaky share all report *unavailable* (while the Shaky count still counts declared claims below 0.50 and notes the count of claims without a Stab). Missing claim stabilities never affect ES, E, O, θ, CS, or the direction tally (Section 6, fixture checks).

- **Weak-link sensitivity versus shaky share (fixture checks).** Take three strong pillars at (t = 0.80, Stab = 0.90) plus one weak remark at (t = 0.02, Stab = 0.10): overall claim stability drops sharply to S̄ = 4 / (10/3 + 10) = 3/10 = 0.300, while the shaky share is only 0.02 / 2.42 = 1/121 = 0.008 of E. Replacing the weak remark with a collapsing fourth pillar at (t = 0.80, Stab = 0.10) produces the identical S̄ = 0.300, while the shaky share grows to 0.80 / 3.20 = 0.250 of E, 30.25 times as large. This confirms the Toolkit’s reading rule: read lowest Stabᵢ, the Shaky count, and the shaky share ahead of S̄ whenever any claim sits below 0.20 or any kept secondary bears weakly.

- **Alternative reduction rule (*maximum*) and Shaky count (fixture checks).** For a kept secondary whose two alternative claims carry Stab 0.80 and 0.30 under declared *maximum* reduction, Stabᵢ = 0.80 (≥ 0.50), so its traction does not enter the shaky share, while the 0.30 claim is still flagged Shaky and counted in the Shaky count (1). Both quantities answer their stated definitions cleanly.

- **Direction-neutrality and opposition-dominated engagement (W7, fixture checks).** Swapping every *for* and *against* label in Mill Road leaves ρ, ā, t̄, ES, E, O, θ, CS, S̄, and total shaky share identically unchanged while swapping the directional tallies (for 2, 0.63; against 2, 1.25) and moving the shaky share from *against* to *for*. On a three-secondary look with all inputs at 0.90 (Stab 0.80, p = 0) — two *against* and one *for* — ES = 0.900 (*high engagement*) and CS = √0.90 = 0.949 sit beside a tally dominated by opposition (for 1, 0.90; against 2, 1.80), verifying that high engagement never implies support.

## 6. Exceptional Populations and Status Propagation

*The Formal Model* (§B.3) and *Expressionalism Toolkit* (Exceptional Populations; Status of Values) define four population cases, mutually exclusive and jointly exhaustive, and four value statuses (*available*, *unavailable*, *undefined*, *not applicable*). Domain gates come first: a quantity whose domain excludes the case is *undefined* whatever its other inputs (θ and CS at m = 0; X1 at m = 1). Where the domain admits the case, statuses propagate along actual dependencies with strict precedence *unavailable* ≻ *undefined* ≻ *not applicable*. A quantity undefined because nothing is kept reads “undefined (nothing kept)”, and the engagement score in that case reads “undefined (all items set aside)”. Seventeen self-test checks and four fixture checks confirm that every case and dependency behaves as specified; the self-test counts in the table below sum to 17.

| **Population / Input Fault**                                            | **Expected Formal State**                                                                                                                                                                                                   | **Verification**                                                           |
|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| Case 1a: No primary supplied                                            | Only the halt note “No primary expression supplied”; no quantity is reported                                                                                                                                                | Self-test (1 check: 96)                                                    |
| Case 1b: Primary given, N = 0                                           | Halt at silence naming the primary; ρ, scores, totals, and yield are not reported                                                                                                                                           | Self-test (1 check: 97)                                                    |
| Case 2: Evaluated, not all set aside (N ≥ 1, k \< N, none unclassified) | An ordinary run; ρ may be 0, and then “Nothing set aside (ρ = 0); no leftover is required”                                                                                                                                  | Fixture check                                                              |
| Case 3: All set aside (k = N ≥ 1, m = 0)                                | ρ = 1; yield forced to No settled reading; ES “undefined (all items set aside)”; θ, CS, S̄, ā, t̄, shaky share, X1, X2 “undefined (nothing kept)”; no “N/A” anywhere; E = 0 and tally = 0; O reported; X3 applies if declared | Self-test (8 checks: 44–51); X3 in Section 8                               |
| Case 3 with an unavailable open weight                                  | O is unavailable; the domain gate makes θ and CS “undefined (nothing kept)”, not unavailable                                                                                                                                | Self-test (1 check: 52)                                                    |
| Case 4: One traction unavailable                                        | Item unclassified (remains in N); ρ, kept-set quantities, E, θ, CS, S̄, shaky share, tally, X1–X3 unavailable; O keeps its value; yield not forced                                                                           | Self-test (5 checks: 53–57)                                                |
| One open weight unavailable (m ≥ 1)                                     | O, θ, and CS unavailable; ES, E, S̄, shaky share, tally, and ρ retain values                                                                                                                                                 | Self-test (1 check: 58)                                                    |
| One kept secondary’s directness unavailable                             | ā, ES, band, and CS unavailable; t̄, E, O, θ, S̄, shaky share, tally, and ρ retain values                                                                                                                                     | Fixture checks (2)                                                         |
| One kept secondary’s claim Stab unavailable                             | S̄, lowest Stabᵢ, and shaky share unavailable; ES, E, O, θ, CS, tally, and ρ retain values                                                                                                                                   | Self-test check 60, counted in Section 5; retained values by fixture check |

**Note on Case 3 with a missing open weight.** θ is defined only for looks with at least one kept secondary (m ≥ 1). In Case 3 the domain gate is checked before any input, so θ and CS read “undefined (nothing kept)” even when an open weight is unavailable, and O is reported as *unavailable* in its own right. This is not an exception to the precedence rule *unavailable* ≻ *undefined* ≻ *not applicable*, which governs only quantities whose domain admits the case; it is the domain-gate rule stated in *The Formal Model* (§B.3) and *Expressionalism Toolkit* (Status of Values), and the self-test asserts it (check 52).

## 7. Yield, Recap, and Input Validation

Yield is a declared judgment chosen solely from established weight E against open weight O (with m and p in view), never from the direction tally, engagement band, or claim stability (*Expressionalism Toolkit*, Yield). Thirty-five self-test checks verify the coherence rules, what a yield does not confirm, the candidate cap, input validation, and block-parsing discipline:

- **Yield coherence rules (self-test checks 34–38 and 42).** Declaring *Mostly settled* when O \> E (θ \> 0.50; tested at O = 2.00, E = 1.88, θ = 200/388 = 0.515) is refused as incoherent. When O = 0 and m ≥ 1, any yield other than *Mostly settled* triggers a coherence warning requiring an explicit rationale. Declaring *Mostly open* when θ \< 0.25 triggers a rationale check (tested at θ = 0.30/2.18 = 0.138), and declaring *No settled reading* when every value is available triggers a rationale check; both warnings are self-tested. Declaring *Mostly open* at θ = 0.311 is permitted without a warning (no fixed θ cutoff). The Case 3 rule — any yield other than *No settled reading* is refused when every evaluated item is set aside — is counted in Section 6 (checks 50–51).

- **What a yield does not confirm (self-test checks 68–75).** *Expressionalism Toolkit* (Yield) requires the Recap take to say so plainly when for and against are close — both sums above 0 and the smaller at least three-quarters of the larger, the *both* sum counting toward neither — or when the shaky share is 0.50 of E or more. The script raises the note at for 1.25 against 1.25 and at for 0.60 against 0.63, and not at for 1.25 against 0.55 or for 1.12 against 0.63; it raises the shaky note at 0.707 of E and not at 0.468 of E; and the final assembly reminds the runner to say so in the Recap. Mill Road raises neither note (check 27).

- **The candidate cap (self-test checks 76–77).** More than twenty candidates is refused with a message naming the field *left_off*; a *left_off* note is printed in the Run Record, and flagged when fewer than twenty candidates are listed.

- **Input validation (self-test checks 78–91).** The script refuses computation (exit status 2) with plain-language repair messages on every malformed input tested: non-two-decimal traction (0.8); traction outside its named band (0.80 labeled *some*); a 0.00 carrying a direction; a 0.00 lacking a zero reason; a 0.00 open weight; abridging language (“etc.”); a disallowed direction label (“mixed” instead of “both”); an open question referencing a set-aside item (S5); a merge naming an unknown ID (S9); an undecided traction band lacking a matching open question; an undecided direction lacking a matching open question; an out-of-range doubt category (9); an invalid open-question type (“hole”); and a missing required block (Block 2B).

- **Override and parsing resilience (self-test checks 92–95 and 106).** Running with *--force* computes from the recorded values while printing every unresolved input problem in the Run Record. Prompt templates holding unfilled angle-bracket placeholders are skipped cleanly; a repair block with a matching ID overrides the initial record (S4 changed from 0.08 to 0.10 shifts E from 1.88 to 1.90); and Markdown code fences and bold field keys parse without error. A declared value written with a decimal comma, such as 0,80, is read as 0.80 throughout, so the values, the W8 check, and the input fingerprint match the same run written with points (check 106).

## 8. Extended Readings (X1–X3)

When the Extended option is off, every Extended reading carries status *not applicable (Extended off)* and enters no core calculation. When Extended is on, three computed quantities apply (*Expressionalism Toolkit*, Extended Readings, Worksheets X1–X3). Eight self-test checks (98–105) and nine fixture checks cover them:

c̄ = (1/m) Σᵢ cᵢ

P(self-pointing) = (Σᵢ tᵢ σᵢ) / (Σᵢ tᵢ)

u ← clamp(u + 0.05 ρ, 0.25, 0.90)

- **Topical clustering (X1).** On the Mill Road Extended fixture (self-test), overlaps (0.70, 0.80, 0.50, 0.30) yield exact c̄ = 23/40 = 0.575. At m = 1 no peer exists to compare with, so X1 is *undefined* by its domain gate, even when its input is unavailable (self-test check 105); at m = 0 it reads “undefined (nothing kept)” (fixture check). X1 is unchanged when every kept secondary is duplicated (fixture check). Missing or undefined topical overlap affects only X1, never ES or CS.

- **Two-mode reading (X2).** On the Mill Road Extended fixture (self-test), self-pointing shares σᵢ = (0.20, 0.10, 0.30, 0.40) weighted by tractions (0.80, 0.55, 0.45, 0.08) yield exact P(self-pointing) = 191/940 = 0.203191… (0.203) and P(other-pointing) = 749/940 = 0.796808… (0.797), summing to 1 with ρ = 0.200 outside the pair; the script writes the share as σᵢ, matching the Toolkit and the Formal Model. Because the rule is a linear traction-weighted mean on \[0, 1\], boundary shares are admissible: every σᵢ = 0.00 gives exact P(self-pointing) = 0.000, and every σᵢ = 1.00 gives exact 1.000; the reading is unchanged under uniform duplication of kept secondaries (fixture checks).

- **Numerical adequacy figure (X3).** The base figure u has one fixed reading: a shortfall figure, how far the listing falls short of adequacy for its stated purpose, so a higher value means the list falls further short. On the Mill Road Extended fixture (self-test), base u = 0.40 with ρ = 1/5 yields exact u = 0.410. Four boundary behaviors are verified: (1) *floor raising* — a base below 0.25 is raised by the clamp, so the reported figure exceeds the declared base (base 0.10 gives 0.250, and the run says so; self-test check 103); (2) *floor masking* — for any base up to 0.20, even ρ = 1 cannot lift u above the 0.25 floor (base 0.15 with ρ = 1 gives 0.20, clamped to 0.250; fixture checks over every two-decimal base from 0.00 to 0.20), which is why ρ and k are always reported separately; (3) *ceiling lowering* — a base above 0.90 is lowered by clamping (base 0.95 with ρ = 0 gives 0.900; fixture check); and (4) *Case 3 validity* — when all items are set aside (ρ = 1) and base u = 0.40 is declared, X3 still computes cleanly to 0.450 because it depends on ρ alone (fixture check). When Extended is on and no base figure is declared, X3 takes status *not applicable* (fixture check).

- **Missing Extended block (self-test check 104).** Enabling Extended without supplying Block X is refused with a plain repair message.

## 9. Bounded Sensitivity and Structural Properties

*The Formal Model* (§B.5) places a bounded-sensitivity design requirement on every continuous parameter of the operational model: a ±10% to ±20% perturbation should violate no structural invariant (range confinement to \[0, 1\], kept-set exclusivity, two-mode normalization, direction-neutrality) and produce no runaway divergence, apart from expected discrete steps where a moved threshold τ crosses a candidate’s traction or m falls to one or zero.

Because the active formulas are linear or clamped compositions on \[0, 1\], worst-case sensitivity does not rely on random sampling: every continuous parameter admits an **exact global upper bound** valid across every admissible look. For the engagement score, moving weights from (0.40, 0.60) to (w′ₐ, w′ₜ) with w′ₐ + w′ₜ = 1 gives ΔES = (w′ₐ − 0.40)(ā − t̄), whose global maximum over ā, t̄ ∈ \[0, 1\] is exactly \|w′ₐ − 0.40\|. For CS = √(ES × (1 − θ)), the worst-case shift occurs at θ = 0 and a corner (ā, t̄) ∈ {(1, 0), (0, 1)}, yielding max \|ΔCS\| = max(\|√w′ₐ − √0.40\|, \|√w′ₜ − √0.60\|). An exhaustive search over a grid of means confirms that both closed forms are attained.

Two renormalization conventions are checked for single-weight perturbations: **divide-by-sum** (perturbing one weight and dividing both by their new sum) and **complementary** (holding the perturbed weight fixed and setting the other to 1 minus it). Both are reported below alongside the Mill Road shift, which is the ±20% bound multiplied by Mill Road’s ā − t̄ = 0.18. Every figure in the table is a fixture check (*metrics_checks.py*, Section 9, 14 checks).

| **Parameter Moved**       | **Scheme / Domain**    | **Max \|ΔES\| (±10% / ±20%)** | **Max \|ΔCS\| (±10% / ±20%)** | **Max \|Δu\| (±10% / ±20%)**   | **Structural Check**                                                                                                 |
|---------------------------|------------------------|-------------------------------|-------------------------------|--------------------------------|----------------------------------------------------------------------------------------------------------------------|
| wₐ = 0.40 (Directness)    | Divide-by-sum          | 0.025 / 0.052                 | 0.020 / 0.043                 | 0 / 0                          | w′ₜ \> w′ₐ \> 0 preserved; Mill Road \|ΔES\| ≤ 0.010                                                                 |
| wₜ = 0.60 (Traction)      | Divide-by-sum          | 0.026 / 0.055                 | 0.020 / 0.042                 | 0 / 0                          | w′ₜ \> w′ₐ \> 0 preserved; Mill Road \|ΔES\| ≤ 0.010                                                                 |
| wₐ = 0.40 (Directness)    | Complementary          | 0.040 / 0.080                 | 0.032 / 0.067                 | 0 / 0                          | w′ₜ \> w′ₐ \> 0 preserved (0.52 \> 0.48); Mill Road \|ΔES\| ≤ 0.015                                                  |
| wₜ = 0.60 (Traction)      | Complementary          | 0.060 / 0.120                 | 0.049 / 0.103                 | 0 / 0                          | At −20%, w′ₜ = 0.48 \< 0.52 = w′ₐ (ranking inverts); Mill Road \|ΔES\| ≤ 0.022                                       |
| τ = 0.001 (Threshold)     | Two-decimal anchors    | 0 / 0                         | 0 / 0                         | 0 / 0                          | No two-decimal traction changes class for τ within ±20% of 0.001; a discrete step only at τ = 0.01 if some tᵢ = 0.01 |
| β = 0.05 (X3 step)        | β \> 0                 | 0 / 0                         | 0 / 0                         | 0.005 / 0.010                  | Range \[0, 1\] preserved everywhere                                                                                  |
| u_min = 0.25 (X3 floor)   | 0 ≤ u_min \< u_max ≤ 1 | 0 / 0                         | 0 / 0                         | 0.025 / 0.050                  | Domain \[0.20, 0.30\] \< 0.90 preserved                                                                              |
| u_max = 0.90 (X3 ceiling) | 0 ≤ u_min \< u_max ≤ 1 | 0 / 0                         | 0 / 0                         | 0.090 / 0.180 down; ≤ 0.100 up | Upward move capped at u_max = 1.00 (+11.1%) by the \[0, 1\] domain                                                   |

**Key sensitivity findings.** Under divide-by-sum renormalization, all ±10% and ±20% weight perturbations preserve the structural ranking w′ₜ \> w′ₐ \> 0 strictly, keep global worst-case \|ΔES\| ≤ 0.055 and \|ΔCS\| ≤ 0.043, and move Mill Road’s engagement score by at most 0.010 (well inside the moderate band). Under complementary adjustment, a −20% move on wₜ = 0.60 crosses 0.50 to (w′ₐ, w′ₜ) = (0.52, 0.48), inverting the intended ranking — an exact mathematical consequence of placing defaults at 0.40/0.60 rather than wider apart. For Extended X3, the domain constraint 0 ≤ u_min \< u_max ≤ 1 (*The Formal Model* §B.4; *Expressionalism Toolkit*, Extended Readings) caps upward perturbation of u_max at 1.00, preventing u from ever leaving \[0, 1\]. No NaN, infinity, or out-of-range output can arise on any admissible input.

### Duplication Invariance and Splitting Non-Invariance

Two exact structural properties govern list granularity across every active formula (fixture checks):

- **Uniform duplication invariance.** Duplicating every evaluated candidate (with identical traction, directness, direction, claim stabilities, and Extended inputs) and duplicating every open question leaves ρ, ā, t̄, ES, θ, CS, S̄, the total shaky share of E, X1, X2, and X3 identically invariant, while doubling the additive totals E, O, the direction tally sums, and the per-direction shaky-share sums.

- **Single-item splitting non-invariance.** Splitting one kept secondary into two separate rows with the same traction raises E and lowers θ without adding new evidence; splitting one open question into two rows raises O and θ; and splitting a kept secondary or its claims into rows with distinct stabilities alters S̄. No splitting invariance is claimed for E, O, θ, CS, S̄, the direction tally, or the shaky share; every run therefore reports m, p, its counting convention, and its recorded merges alongside those totals.

## 10. Cross-Document Consistency Reading

This section records a direct, non-computed reading of *The Expressionalism Framework* (Volume Two, Part One), *The Formal Model* (Volume Two, Part One), and *Expressionalism Toolkit* (Volume Two, Part Two) wherever their rules, symbols, and boundaries overlap. Where only two of the three treat a matter, the row says so.

| **Shared Element**                             | **Framework / Formal Model / Toolkit Agreement**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Authority and scope                            | All three state that the Toolkit owns every formula and default value, that no operational run tests or proves the Framework’s expression-wide claims, and that calculation is a judgment whose value lies in deterministic replay. The Framework and the Toolkit share an architecture without one proving the other.                                                                                                                                                                                                                                                                                                                               |
| Traction                                       | All three state the same question: if this secondary holds, how much would that alone change how the primary stands, in the sense the bearing criterion gives. Traction is not a measure of whether the secondary holds; that is claim stability.                                                                                                                                                                                                                                                                                                                                                                                                    |
| Core formulas (W1–W8)                          | Formal Model §B.4 and Toolkit Worksheets W1–W8 state matching forms and cite the same steps: ρ = k/N (W2), ā and t̄ (W3), ES = clamp(0.40 ā + 0.60 t̄, 0, 1) with wt \> wa (W4), E, O, θ = O/(E + O) for m ≥ 1, and CS = √(ES × (1 − θ)) (W5), unclamped harmonic mean S̄ with unavailable ≻ 0 and shaky share (W6), direction tally (W7), and raw-input recomputation check (W8). The Framework names these quantities and cites the Worksheet steps without restating the formulas.                                                                                                                                                                   |
| Extended forms (X1–X3)                         | Formal Model §B.4 and Toolkit Extended Readings agree on topical clustering c̄ for m ≥ 2 and undefined at m = 1 (X1); the linear traction-weighted two-mode reading with the self-pointing share written σᵢ and ρ outside (X2); and the clamped numerical adequacy figure u with its fixed shortfall reading, 0 ≤ floor \< ceiling ≤ 1, its three disclosed clamp effects, and Case 3 applicability (X3).                                                                                                                                                                                                                                             |
| Exceptional populations and statuses           | Formal Model §B.3 and Toolkit Exceptional Populations and Status of Values agree on Cases 1–4 (Case 1 not reported; Case 2 with k \< N, ρ possibly 0), the four statuses, domain gates first, precedence unavailable ≻ undefined ≻ not applicable where the domain admits the case, and the labels “undefined (nothing kept)” and “undefined (all items set aside)”.                                                                                                                                                                                                                                                                                 |
| Exact comparisons and display                  | Formal Model §B.3 and Toolkit Comparisons at a Threshold and Calculation Worksheet agree on exact rational comparison of recorded values, two-decimal declared inputs, three-decimal half-away-from-zero display for computed values (θ included, in the yield line too), and exact two-decimal display for sums of declared values.                                                                                                                                                                                                                                                                                                                 |
| What E measures; what a yield does not confirm | Framework P7, Formal Model §B.4 (items 3 and 6), and Toolkit The Established and Open Totals and Yield agree that E totals the bearing the kept secondaries would have if they hold, that Mostly settled means the look left little open and not that the question is decided, and that a Mostly settled yield confirms nothing when opposition dominates, when strong support and objection stand with nothing open, or when the kept secondaries rest mostly on Shaky claims. The Formal Model and the Toolkit state the Recap triggers (shaky share 0.50 of E or more; for and against close); the Framework names the Recap without the numbers. |
| Yield and Decide                               | Framework P7–P8, Formal Model §A.6 and §B.4, and Toolkit Yield and Output Template agree on the four yield labels read strictly from E against O under three coherence rules plus the Case 3 rule, and on the three equal P8 outcomes (accept for now, look again, put it down).                                                                                                                                                                                                                                                                                                                                                                     |
| Limits and exclusions                          | All three keep leftover, open questions, transductive loss, and the edge apart and assign no value to meaning or the edge. All three state that the edge enters every look in the same way — acknowledged, never listed, never weighed — and name transductive loss (Framework P6; Formal Model §A.4; Toolkit Step 1.1 and the Closing slot). The Formal Model (§B.6) and the Toolkit (Extensions Outside the Core Method) point to the same extensions, outside the core method and untested on real inputs; the Framework, which states no formulas, does not discuss them.                                                                        |

Where the three chapters overlap, they state the same rules and boundaries. A reading confirms textual agreement; it does not establish that any rule or convention is optimal.

## 11. Not Tested

Consistency checks have a narrow reach. The checks in this chapter do not test, and contain no evidence for, any of the following:

- **Optimality of parameter choices.** Whether 0.40 and 0.60 are the right engagement weights, whether 0.25 / 0.50 / 0.75 are the best provisional band cut-points, whether τ = 0.001 is the ideal threshold, whether 0.50 and 0.20 are the right stability flags, whether three-quarters is the right test for for and against being close, or whether 0.05, 0.25, and 0.90 are the best Extended adequacy defaults. Section 9 bounds how far outputs can move when parameters shift; it does not identify best values.

- **Quality or calibration of declared judgments.** Whether a runner’s chosen bearing criterion, candidate set, merges, tractions, directnesses, open weights, claim stabilities, adequacy note, or declared yield are well judged, or whether declared values behave as ratio-scale measurements.

- **Large-scale random sweeps.** Section 9 proves exact global worst-case sensitivity bounds over the full parameter domain rather than reporting distributions across randomized synthetic ensembles.

- **Real, non-text, and mixed inputs.** All checks here use constructed fixtures, exact algebraic bounds, and the Mill Road worked example — not live runs on real prose, images, audio, video, or phenomenal inputs. What the AI test runs found belongs to the Test Report, and worked runs to the Sample Runs (Volume Three).

- **The runner prompts.** Whether a runner following the staged runner prompts writes blocks the script accepts, or writes the prose slots as the Toolkit requires. The script checks the blocks it is given; it does not check the prompts.

- **Other platforms.** The self-test and the fixture checks were run on Python 3.11, 3.12, and 3.13; other Python releases are not checked here.

- **Extensions outside the core method.** Computed traction specializations, vector-route feature spaces and divergences, chunk weights with Tsallis density, and chunk memberships are untested on real inputs and sit outside the core method (*The Formal Model* §B.6; *Expressionalism Toolkit*, Extensions Outside the Core Method).

- **Prose quality, human usability, meaning, and philosophical truth.** Whether a run’s Four Takes or Closing read clearly, whether human readers find the procedure useful beyond Volume One’s pen-and-paper page, whether any score captures meaning, or whether the Framework’s philosophical commitments hold.

## Closing

Across 106 self-test checks, 65 fixture checks, exact global sensitivity bounds, and a cross-document reading, the calculation and classification rules of *Expressionalism Toolkit* and *The Formal Model* behave as written. Every core quantity stays within its stated domain, respects kept-set exclusivity and direction-neutrality, resolves boundary ties in exact arithmetic, takes its status by domain gate first and then along active dependencies, and responds smoothly to bounded parameter perturbations apart from expected discrete threshold and population steps. What these checks confirm is deterministic internal consistency; judgment, empirical usefulness, and philosophical evaluation remain open under Presumption 8.

The next expression may form within the conditional space these checks illuminate.
