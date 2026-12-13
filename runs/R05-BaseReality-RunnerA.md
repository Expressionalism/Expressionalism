I'll read the whole Toolkit first, then carry out one look on the primary and give the result in its Output Template.

I've run the look on your primary. Here is the full output in the Toolkit's Output Template. Every computed figure came from a Python script using exact arithmetic, so none needs the hand-worked label. A second, separate script recomputed the figures from the raw inputs, and they matched.

# **Expressionalism Toolkit — Run Output**

## **Header**

**Primary (recorded exactly as supplied):**

> Base reality: why the simplest account is the right one
>
> The claim defended here is not that a simulated world is logically impossible. It is that, once physics, probability, the nature of mind and the standards of evidence are weighed together, the reasonable position is that the world we measure is the world there is.
>
> Premise 1. Information is physical, so simulating a world costs energy, and for a world like ours the cost is prohibitive. Every bit must be held in some physical state, and erasing one dissipates at least k_B · T · ln 2 of energy (Landauer 1961). The Bekenstein bound caps how much information any region can hold: for a region of radius R and energy E, I ≤ 2πRE / (ħ · c · ln 2) bits (Bekenstein 1981). Applying limits of this kind, Vazza (2025) finds that simulating the visible universe at the finest physical resolution would need more energy than the observable universe contains. Simulating Earth alone at full resolution would need a galactic amount of energy, comparable to the rest-mass energy of a globular star cluster. Even a deliberately coarse Earth, resolved only as finely as our highest-energy neutrino observations require, would need as much energy merely to encode it as the Sun radiates in about two minutes, and its computing times would be geologically long. A universe with our physics cannot simulate a universe like ours. To survive, the hypothesis must posit a parent universe with different physics, about which nothing we can observe tells us anything.
>
> Premise 2. Even if simulations were possible somewhere, the probabilities do not favor our being in one. Kipping (2020) gives the question a Bayesian treatment. He groups the possibilities in which simulations are never produced into one hypothesis and sets it against the hypothesis that they are produced, giving each an equal prior. By Bayes' theorem,
>
> P(Hᵢ \| D) = P(D \| Hᵢ) · P(Hᵢ) / Σⱼ P(D \| Hⱼ) · P(Hⱼ).
>
> Because most simulated realities in any hierarchy would themselves be unable to run simulations, and because we have not yet produced any, the posterior probability that we live in base reality comes out slightly greater than one half. It approaches one half from above only in the limit of infinitely many simulations. The popular claim that the odds of base reality are one in billions holds only if one assumes that simulations are feasible and actually produced, which is the very point in question.
>
> Premise 3. The count of simulated observers assumes that simulations would be conscious, and that assumption is doubtful. Simulated observers count only if a computer running a brain simulation has experiences. That is a contested thesis, not an established one. Searle's Chinese room argument holds that running a program is never by itself enough for understanding (Searle 1980). Integrated information theory, one of the leading scientific theories of consciousness, implies that a digital computer, even one running a faithful simulation of a human brain, would have almost no experience (Tononi and Koch 2015). If either view is right, simulations multiply behavior, not experience, and the share of conscious observers who are simulated falls toward zero.
>
> Premise 4. The case for simulation relies on our evidence selectively, and parsimony favors base reality. Birch (2013) shows that the simulation argument trusts our evidence about the physical limits of computation, gathered by observing this world, while asking us to doubt our evidence about our own physical constitution, gathered in the same way. Nothing justifies trusting the one and doubting the other. The hypothesis also adds an entire unobserved level, simulators with their own world, resources and motives, to explain nothing that our physics does not already explain, and no observation to date has been accepted as evidence of such a level. When two accounts fit the evidence equally well, the one that posits less is to be preferred.
>
> Conclusion. The most economical and empirically adequate position is that we inhabit the base reality whose laws we have been measuring.
>
> References  
> Bekenstein, J. D. (1981). Universal upper bound on the entropy-to-energy ratio for bounded systems. Physical Review D, 23(2), 287–298.  
> Birch, J. (2013). On the 'simulation argument' and selective scepticism. Erkenntnis, 78(1), 95–107.  
> Kipping, D. (2020). A Bayesian approach to the simulation argument. Universe, 6(8), 109.  
> Landauer, R. (1961). Irreversibility and heat generation in the computing process. IBM Journal of Research and Development, 5(3), 183–191.  
> Searle, J. R. (1980). Minds, brains, and programs. Behavioral and Brain Sciences, 3(3), 417–457.  
> Tononi, G., and Koch, C. (2015). Consciousness: here, there and everywhere? Philosophical Transactions of the Royal Society B, 370(1668), 20140167.  
> Vazza, F. (2025). Astrophysical constraints on the simulation hypothesis for this Universe: why it is (nearly) impossible that we live in a simulation. Frontiers in Physics, 13, 1561873.

The primary is a text supplied in the message. None of its cited references was retrieved, because the user excluded web search.

| **Slot**           | **Value**                                                                                                                                                                                                                                                                                                     |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Bearing criterion  | Holding the primary up means giving reason to think the argument gives good reason to accept its conclusion; pushing against it means giving reason to think it does not. (Set by the user.)                                                                                                                  |
| Data Type          | linguistic (set by the user)                                                                                                                                                                                                                                                                                  |
| Options in force   | none                                                                                                                                                                                                                                                                                                          |
| Extended           | off                                                                                                                                                                                                                                                                                                           |
| Traction anchors   | default (None 0.00; Weak 0.01–0.30; Some 0.31–0.65; Strong 0.66–1.00)                                                                                                                                                                                                                                         |
| τ                  | 0.001 (default)                                                                                                                                                                                                                                                                                               |
| Computation method | Calculator: a Python 3.13 script using fractions.Fraction for exact arithmetic and decimal at 50 significant digits for the square root. W8 recheck: a second, independent Python script using 60-digit decimal and a Newton-iteration square root. Not hand-worked, so the hand-worked label does not apply. |

## **Run Record**

| **Item**                       | **Value**                         |
|--------------------------------|-----------------------------------|
| N (evaluated)                  | 19                                |
| m (kept)                       | 19                                |
| k (set aside), by reason class | 0 (leftover 0; below threshold 0) |
| Unclassified                   | 0                                 |
| ρ                              | 0.000 (computed: 0/19)            |
| p (open questions)             | 8                                 |
| O                              | 2.65 (computed)                   |
| Cap of twenty                  | not reached (19 candidates)       |

**Counting convention.** Each distinct consideration gets one row. A premise of the primary and an objection to it are separate rows bearing in opposite directions. Several sources that make one consideration share a row. A general premise and a restatement of it are never separate rows. Bostrom's simulation argument (the trilemma), from memory and unretrieved, is not a row of its own. Its force against the conclusion runs through feasibility (S10, S11, S12, S13) and substrate-independence of experience (S15), which are listed, so a separate row would count the same bearing twice.

**Merges.**

- M1: Landauer's bound, the Bekenstein bound and Vazza's estimates are joined in S1, because they form one argument chain.

- M2: Searle's Chinese room and integrated information theory are joined in S3, because both say computation is not enough for experience, and the primary presents them together.

- M3: Reversible computing and quantum computing are joined in S12, because both say the costs depend on the computing model.

- M4: The coarse-Earth energy being within reach and simulated time being decoupled from host time are joined in S13, because both say the coarse fallback does not establish infeasibility.

- M5: Computational functionalism (with the systems reply and fading-qualia reasoning) and IIT's allowance for neuromorphic hardware are joined in S15, because both say experience can arise in some simulation substrate.

- M6: Kipping's near-even result, its sensitivity to the prior, and the reversal if we ever produce simulations are joined in S14, because all three say P2 gives little support.

**Kept apart, with reasons.**

- S5 (parsimony) and S6 (no detected signatures) stay apart: one is a theoretical virtue and the other an empirical finding, even though the primary states both in one premise.

- S1 and S7 stay apart: energy and storage limits are a different line from computational complexity.

- S10 and S13 stay apart: Bostrom's minds-only estimate is a different consideration from reading the primary's own coarse-Earth figure.

- Granularity: premise 1 has three supporting rows (S1, S7, S8) and four objecting rows (S10–S13). Each objection targets a different step: scope of resolution, parent physics, computing model, and the coarse fallback.

**Coverage answer.** I looked in both directions. Support came forward from the primary's own four premises and from two further lines: complexity-theoretic obstacles (S7) and the artifact argument against on-demand rendering (S8). The Moorean default (S9) also came forward, but it bears only under another reading. Objections came forward against each premise: P1 (S10–S13), P2 (S14), P3 (S15), P4 (S16, S17). Two further objections did too, the physics-as-optimization claim (S18, weak) and simulation realism (S19, another reading). Neither direction was empty.

**User instructions that narrowed the list.** "Do not search the web." Every candidate is therefore drawn from memory or from the primary itself, and every named source is marked "from memory, unretrieved". The instruction narrowed sourcing rather than which considerations could enter.

**Equity check.** The candidates span physics and computation, Bayesian probability, philosophy of mind, epistemology, and empirical physics. These obvious ones are missing:

- critiques of Bostrom's indifference principle and the reference-class problem (for example, Weatherson's critique, from memory and unretrieved);

- digital-physics programmes (Fredkin, Wolfram, from memory and unretrieved);

- non-Western traditions on whether the world is an appearance (Zhuangzi's butterfly dream, Advaita Vedānta's māyā), which would mostly bear under another reading;

- theological analogues of a world made by a maker.

**Adequacy note** (declared before the threshold check). The list covers each premise from both sides, across physics, probability, mind and epistemology. It is drawn entirely from memory without retrieval, so the primary's own reports of Vazza, Kipping and Birch could not be checked against those papers. It is also thin on traditions outside analytic philosophy and physics.

## **Summary**

**Partly settled — established: for 3.63, against 2.96; open 2.65 (θ 0.287; m 19, p 8).**

*Yield rationale (declared).* E (6.59) is about two and a half times O (2.65), and θ is 0.287, so what is established outweighs what stays open. Even so, more than a quarter of the look's weight is open. The two heaviest open questions decide whether the argument's two strongest supports stand:

- U1 (0.55) gates S1 and its main objection S10.

- U2 (0.50) gates S3 and its objection S15.

Settling either one would move a great deal of the established bearing from one side to the other. That is why the reading is rough balance rather than a clear outweighing. A runner could reasonably declare Mostly settled instead, citing E's clear lead. With m = 19 against p = 8, E is a sum over many rows, so the counts should be kept in view.

| **Reading**             | **Value (provenance)**                                                                                                                                              |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Engagement score        | **0.455**, band **low** (computed). ā = 11.75/19 = 0.618421…; t̄ = 6.59/19 = 0.346842…; ES = 0.40 × 0.618421… + 0.60 × 0.346842… = 0.247368… + 0.208105… = 0.455473… |
| E, O, θ, m, p           | E 6.59; O 2.65; θ = 2.65/9.24 = 0.286796… (0.287); m 19; p 8 (computed)                                                                                             |
| Combined score          | **0.570** (computed). ES × (1 − θ) = 0.455473… × 0.713203… = 0.324845…; CS = √0.324845… = 0.569952…                                                                 |
| Overall claim stability | **0.408** (computed: 19/46.596181… = 0.407758…). Lowest Stabᵢ 0.15 (S18); Shaky claims 9                                                                            |
| Shaky share             | for 2.37; against 1.18; both 0.00; total 3.55 = **0.539 of E** (computed)                                                                                           |
| Direction tally         | for 9 (Σ 3.63); against 10 (Σ 2.96); both 0 (Σ 0.00) (computed)                                                                                                     |
| Declared 0.00           | none                                                                                                                                                                |

Because one claim's Stab is below 0.20 (S18, 0.15), the lowest Stabᵢ, the Shaky count and the shaky share should be read ahead of overall claim stability.

The kept secondaries address the argument fairly squarely (ā 0.618), but most of them bear only moderately (t̄ 0.347), so engagement falls in the low band. That is a reading of engagement, not of support. The supporting and objecting sides carry close totals. What stays open centres on two clashes: whether a coarse or on-demand simulation could reproduce our observations, and whether computation can support experience.

## **What Bears on It**

| **ID** | **Proponent statement**                                                                                                                                                                                                                                                                                                                                                                                  | **Sourcing note**                                                                                                                                                     | **Dir** | **Traction**  | **Directness** | **Rationale**                                                                                                                                                                                                                                                                                                                               |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|---------------|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S1     | Information is physical. Landauer's erasure cost and the Bekenstein storage bound, applied as Vazza applies them, make a full-resolution simulation of a world like ours cost more energy than a universe with our physics can supply. So a universe like ours cannot simulate one like ours.                                                                                                            | Premise 1 of the primary. Landauer 1961, Bekenstein 1981 and Vazza 2025 are cited there; all from memory, unretrieved.                                                | for     | 0.70 (Strong) | 0.80           | Traction: if no universe with our physics can afford a world like ours, the argument's main pillar stands and every simulation hypothesis is pushed to an unobservable parent, which would move the argument's support a great deal. Directness: it addresses a premise the conclusion rests on directly, though not the conclusion itself. |
| S2     | Treated in Bayesian terms with equal priors on "simulations are produced" and "simulations are never produced", and with most simulated realities unable to run simulations, our not having produced any gives base reality a posterior slightly above one half.                                                                                                                                         | Premise 2. Kipping 2020, from memory, unretrieved.                                                                                                                    | for     | 0.25 (Weak)   | 0.75           | Traction: if the posterior holds, it adds only a slight probabilistic lean toward base reality, which barely moves how well the argument supports its conclusion. Directness: it addresses the probability of the conclusion head-on.                                                                                                       |
| S3     | Running a program is not by itself enough for understanding or experience (Searle). On integrated information theory, a digital computer running even a faithful brain simulation has almost no experience. If simulations lack experience, conscious observers like us are not among them.                                                                                                              | Premise 3. Searle 1980 and Tononi & Koch 2015, from memory, unretrieved.                                                                                              | for     | 0.72 (Strong) | 0.80           | Traction: if simulations lack experience, conscious observers like us cannot be simulated ones, which would come close to settling the conclusion by itself. Directness: it addresses the observer count the opposing case depends on.                                                                                                      |
| S4     | The simulation argument trusts our evidence about the physical limits of computation while asking us to doubt our evidence about our own physical constitution. Both are gathered the same way, so this selective scepticism is unjustified.                                                                                                                                                             | Premise 4. Birch 2013, from memory, unretrieved.                                                                                                                      | for     | 0.45 (Some)   | 0.70           | Traction: if the selective trust is unjustified, the main case for simulation loses its footing, which moves the argument's support partway. Directness: it addresses the rival case that the conclusion rejects.                                                                                                                           |
| S5     | When two accounts fit the evidence equally well, the one positing less is to be preferred. The simulation hypothesis adds an unobserved level of simulators that explains nothing our physics does not.                                                                                                                                                                                                  | Premise 4 and the Conclusion; the parsimony tradition (Ockham).                                                                                                       | for     | 0.50 (Some)   | 0.85           | Traction: if parsimony rightly breaks the tie between empirically equivalent accounts, the conclusion's stated ground ("most economical") holds, which moves support partway. Directness: it is the conclusion's own stated basis.                                                                                                          |
| S6     | Proposed observational signatures of a simulated universe, such as lattice-spacing artifacts in the ultra-high-energy cosmic-ray spectrum, have not been found, and no observation has been accepted as evidence of a simulator level.                                                                                                                                                                   | Premise 4's last clause. Beane, Davoudi & Savage's proposed test, from memory, unretrieved.                                                                           | for     | 0.25 (Weak)   | 0.55           | Traction: if proposed simulation signatures are absent, that tells against only the simulation designs the tests target, which barely moves overall support. Directness: partial, because it addresses one empirical clause.                                                                                                                |
| S7     | Some quantum phenomena (certain gravitational-anomaly and thermal Hall responses) carry a sign problem that makes classical Monte Carlo simulation of them exponentially costly. This is an obstacle to classically simulating our world beyond raw energy.                                                                                                                                              | Complexity-theoretic literature; Ringel & Kovrizhin 2017 (Science Advances), from memory, unretrieved. Came forward as further support for P1.                        | for     | 0.30 (Weak)   | 0.45           | Traction: if some quantum phenomena are intractable to classical simulation, P1's infeasibility case gains a second line, but only against classical simulators, so support moves little. Directness: it bears through a side issue (one class of computing method).                                                                        |
| S8     | A simulation that renders coarsely or on demand would have to keep our precise quantum and relativistic regularities consistent everywhere they could be measured. Approximations would leave detectable inconsistencies, so a cheap simulation is not shown to be possible.                                                                                                                             | Physics commentary; Hossenfelder's critique of the simulation hypothesis, from memory, unretrieved. Came forward as the reply to S10.                                 | for     | 0.40 (Some)   | 0.55           | Traction: if coarse or on-demand simulation would leave detectable artifacts, the main loophole in P1 closes, which moves support partway. Directness: partial, because it shores up one premise through a reply to an objection.                                                                                                           |
| S9     | Perceptual and scientific beliefs are justified by default. A hypothesis that by design changes no observation does not defeat that default.                                                                                                                                                                                                                                                             | Common-sense epistemology tradition (Moore; phenomenal conservatism); runner's consideration. Bears under another reading.                                            | for     | 0.06 (Weak)   | 0.25           | Traction: it supports the conclusion independently of the argument, so under this criterion it barely moves whether the argument gives good reason; bears under another reading. Directness: little, because it addresses the conclusion rather than the argument.                                                                          |
| S10    | An ancestor simulation need not compute the world at full physical resolution. It need compute only the simulated minds and whatever environment they actually observe, rendering detail on demand. Bostrom estimated the cost of simulating all human mental history at roughly 10³³–10³⁶ operations, within reach of a planet-sized computer. Full-resolution estimates miss the simulations at issue. | Bostrom 2003, Philosophical Quarterly, from memory, unretrieved; the standard reply to cost arguments.                                                                | against | 0.60 (Some)   | 0.80           | Traction: if a simulation need only compute observers' minds and what they observe, P1's full-resolution costs miss the simulations at issue, which moves the argument's support down partway, near the strong boundary. Directness: it addresses P1's central scope assumption.                                                            |
| S11    | P1 shows at most that a universe with our physics cannot host a full copy of itself. A simulation hypothesis with a parent of different physics and resources is untouched. The primary concedes this, so P1 does no work against such hypotheses and the load moves to parsimony.                                                                                                                       | Runner's consideration of the primary; the primary's own concession in P1.                                                                                            | against | 0.40 (Some)   | 0.75           | Traction: if P1 leaves simulations from parents with other physics untouched, the argument against those rests on P4 alone, which moves support partway. Directness: it addresses the reach of P1 as stated.                                                                                                                                |
| S12    | The costs in P1 assume one model of computation. Logically reversible computation can in principle avoid Landauer's erasure cost, and quantum computation can avoid classical sign-problem blow-ups, so infeasibility under our methods does not show infeasibility for a simulator.                                                                                                                     | Reversible-computing literature (Bennett, from memory, unretrieved) and quantum-simulation literature; runner's consideration.                                        | against | 0.20 (Weak)   | 0.45           | Traction: if reversible or quantum computation sidesteps these costs, part of P1's arithmetic weakens, though Bekenstein's storage limit remains, which barely moves support. Directness: it bears through a side issue (computing model).                                                                                                  |
| S13    | The primary's own coarse-Earth figure, the energy the Sun radiates in about two minutes, is within reach of a civilization that harvests a star's output. Long computing times are invisible to the simulation's inhabitants, because simulated time need not track host time. So the coarse fallback does not show infeasibility.                                                                       | Runner's reading of the primary's figures; the Kardashev-scale and Dyson-sphere tradition.                                                                            | against | 0.30 (Weak)   | 0.60           | Traction: if the coarse-Earth costs are within a star-harvesting civilization's reach and long runtimes go unnoticed inside, P1's coarse fallback fails while its full-resolution claim stands, which is a small move. Directness: partial, because it addresses one sentence of P1.                                                        |
| S14    | Kipping's posterior for base reality is only slightly above one half. It rests on a choice of equal priors, and it reverses sharply toward simulation if we ever produce simulations. P2 therefore gives at most marginal and fragile support.                                                                                                                                                           | Kipping 2020's own reported result and caveat, from memory, unretrieved; runner's consideration.                                                                      | against | 0.28 (Weak)   | 0.75           | Traction: if P2's posterior is near-even and prior-sensitive, P2 contributes little, which barely lowers support because P2 was a minor pillar. Directness: it addresses P2 as stated.                                                                                                                                                      |
| S15    | Both cited views are contested. Computational functionalism holds that the right organization suffices for experience, and the systems reply and fading-qualia reasoning answer Searle. IIT itself allows a neuromorphic machine with brain-like causal structure to be conscious. Simulators could run their simulations on such hardware.                                                              | Philosophy-of-mind literature (functionalism; Chalmers' fading qualia; the systems reply). Tononi & Koch 2015 on neuromorphic hardware. All from memory, unretrieved. | against | 0.45 (Some)   | 0.75           | Traction: if computation on some feasible substrate suffices for experience, P3 drops out, which moves support partway. Directness: it addresses P3 as stated.                                                                                                                                                                              |
| S16    | In an ancestor simulation, the simulated physics is built to match the base physics. Evidence about computational limits gathered inside therefore still tracks the limits outside, while evidence about our substrate does not. The asymmetric trust is principled, not selective.                                                                                                                      | Runner's reconstruction of a reply open to proponents of the simulation argument; not attributed to a specific author.                                                | against | 0.25 (Weak)   | 0.60           | Traction: if the trust asymmetry is principled for ancestor simulations, P4's Birch point loses force there, which barely moves overall support. Directness: partial, because it addresses one half of P4.                                                                                                                                  |
| S17    | The simulation hypothesis is not offered as an explanation of data competing with physics. It is reached by self-location reasoning from premises about what civilizations do. Parsimony about posited entities does not defeat a conclusion reached that way.                                                                                                                                           | Runner's consideration; Bostrom's framing of the argument via an indifference principle, from memory, unretrieved.                                                    | against | 0.35 (Some)   | 0.80           | Traction: if parsimony cannot decide between accounts when one is reached by self-location reasoning, the conclusion's "most economical" ground falls away, which moves support partway. Directness: it addresses the conclusion's stated basis.                                                                                            |
| S18    | Features of our physics (a maximum speed, quantization, outcomes fixed only on measurement) look like the economies a simulation designer would build in. They are signs that we are simulated.                                                                                                                                                                                                          | Popular simulation literature (for example, Virk 2019, from memory, unretrieved).                                                                                     | against | 0.08 (Weak)   | 0.35           | Traction: if our physics' features were computational economies, that would hint at simulation, but they fit unsimulated physics equally, so it barely moves support. Directness: little, because it bears through a side issue.                                                                                                            |
| S19    | A simulated world would still be real, made of digital processes rather than illusions. So "not base reality" does not mean "not the world there is".                                                                                                                                                                                                                                                    | Chalmers, *Reality+* (2022), simulation realism, from memory, unretrieved. Bears under another reading.                                                               | against | 0.05 (Weak)   | 0.20           | Traction: it challenges the opening's equation of base reality with "the world there is", not whether the argument supports "we inhabit base reality", so under this criterion it barely moves support; bears under another reading. Directness: little.                                                                                    |

## **Set Aside**

Nothing set aside (ρ = 0); no leftover is required.

## **What Stays Open**

| **ID** | **Type**                      | **Open question**                                                                                                                                                                                                                                | **Open weight** | **Reason**                                                                                                                                                        | **Cross-reference**      |
|--------|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| U1     | clash                         | Whether a coarse or on-demand simulation could reproduce everything observers measure without detectable inconsistencies                                                                                                                         | 0.55 (Some)     | If it could, P1 misses the simulations at issue. If it could not, P1's infeasibility case largely stands. Either way the argument's main pillar moves a lot.      | S8 vs S10; S1            |
| U2     | clash                         | Whether running a computation, on some feasible substrate, suffices for experience                                                                                                                                                               | 0.50 (Some)     | Settling it either way would turn P3 into a near-decisive support or remove it.                                                                                   | S3 vs S15                |
| U3     | clash                         | Whether parsimony can decide between base reality and a simulation hypothesis reached by self-location reasoning                                                                                                                                 | 0.35 (Some)     | The conclusion's stated ground ("most economical") depends on the answer.                                                                                         | S5 vs S17                |
| U4     | clash                         | Whether trusting evidence about computational limits while doubting evidence about our constitution is principled in the ancestor-simulation case                                                                                                | 0.25 (Weak)     | It decides whether P4's Birch point holds, a moderate part of the case.                                                                                           | S4 vs S16                |
| U5     | gap                           | Whether the primary's reports of Vazza 2025, Kipping 2020 and Birch 2013 match those sources; no source was retrieved in this look                                                                                                               | 0.25 (Weak)     | A misreport would weaken the premises that rest on them. The reports agree with the runner's unretrieved recollection, so the expected change is small.           | S1, S2, S4, S14          |
| U6     | unsettled reading or contrast | Whether the four premises are independent lines that add up, or fail together in one scenario: a parent universe with other physics running consciousness-supporting hardware would defeat P1 and P3 at once, leaving P2's near-even odds and P4 | 0.30 (Weak)     | It concerns how the argument combines, not any premise's truth. If the premises fail together, the cumulative case is weaker than its count of premises suggests. | S1, S2, S3, S5, S11, S15 |
| U7     | unsettled reading or contrast | Whether equal priors are warranted in Kipping's model                                                                                                                                                                                            | 0.15 (Weak)     | It moves only P2, a minor pillar.                                                                                                                                 | S2, S14                  |
| U8     | gap                           | Whether resources and run-times on the scale of the coarse-Earth figures are within reach of any plausible simulator                                                                                                                             | 0.30 (Weak)     | It decides whether P1's fallback claim stands; no listed secondary supplies it. Kept apart from U1 because it asks about resources, not fidelity.                 | S1, S13                  |

Merges among open questions: none. U1 and U8 were checked for duplication and kept apart for the reason given.

## **Checking the Claims**

| **Secondary (dir)** | **Required claim**                                                                             | **Doubt category**                       | **Stab** | **Shaky** | **Note**                                                                                             |
|---------------------|------------------------------------------------------------------------------------------------|------------------------------------------|----------|-----------|------------------------------------------------------------------------------------------------------|
| S1 (for)            | The Landauer and Bekenstein bounds hold as stated                                              | What the primary rests on (P1)           | 0.90     | no        | none raised                                                                                          |
| S1 (for)            | Vazza's estimates are correct as the primary reports them                                      | What the look can bring in (P1)          | 0.65     | no        | Holds with qualification: one recent paper, unretrieved                                              |
| S1 (for)            | Any simulation yielding our observations must operate near these resolutions                   | Level or scale (P4)                      | 0.40     | **yes**   | Holds with qualification: stands for full-resolution simulation, stalls for coarse or on-demand ones |
| S2 (for)            | Kipping's model and result are as reported                                                     | What the look can bring in (P1)          | 0.75     | no        | none raised                                                                                          |
| S2 (for)            | The model's assumptions (equal priors, nulliparity structure) are appropriate                  | How bearing is weighed (P6)              | 0.50     | no        | Holds with qualification                                                                             |
| S3 (for)            | Searle's and IIT's positions are accurately represented                                        | What the look can bring in (P1)          | 0.80     | no        | none raised                                                                                          |
| S3 (for)            | At least one is right, so that a digital simulation lacks experience                           | Whose standpoint counts (P5)             | 0.35     | **yes**   | Stalls in this framing: the primary itself calls the thesis contested                                |
| S4 (for)            | Birch's argument is as the primary represents it                                               | What the look can bring in (P1)          | 0.65     | no        | Holds with qualification: unretrieved                                                                |
| S4 (for)            | The trust asymmetry is unjustified                                                             | Whether things are compared fairly (P6)  | 0.50     | no        | Holds with qualification: contested by S16                                                           |
| S5 (for)            | Base reality and the simulation hypothesis fit the evidence equally                            | What it is set against (P2)              | 0.75     | no        | none raised                                                                                          |
| S5 (for)            | Parsimony is a reliable tiebreaker for this kind of hypothesis                                 | What counts as settled (P7)              | 0.50     | no        | Holds with qualification: contested by S17                                                           |
| S6 (for)            | No proposed signature has been detected or accepted                                            | What the primary rests on (P1)           | 0.90     | no        | none raised                                                                                          |
| S6 (for)            | That absence counts against simulation broadly, not only the designs tested                    | Level or scale (P4)                      | 0.40     | **yes**   | Holds with qualification: tells only against the simulation types the tests target                   |
| S7 (for)            | The sign-problem result holds                                                                  | What the look can bring in (P1)          | 0.70     | no        | none raised                                                                                          |
| S7 (for)            | It constrains any simulator, not only classical Monte Carlo methods                            | Level or scale (P4)                      | 0.30     | **yes**   | Stalls in this framing: quantum or other hardware is not covered                                     |
| S8 (for)            | The artifact argument is as represented                                                        | What the look can bring in (P1)          | 0.70     | no        | none raised                                                                                          |
| S8 (for)            | Approximate simulation would leave detectable inconsistencies                                  | Parts and wholes (P4)                    | 0.40     | **yes**   | Holds with qualification: depends on how cleverly rendering is managed                               |
| S9 (for)            | Default justification is not defeated by a hypothesis resting on empirical premises            | What the primary rests on (P1)           | 0.60     | no        | Holds with qualification; bears under another reading                                                |
| S10 (against)       | Bostrom's resource estimate is as represented and roughly right                                | What the look can bring in (P1)          | 0.55     | no        | Holds with qualification: unretrieved, order-of-magnitude                                            |
| S10 (against)       | A minds-plus-on-demand-environment simulation yields consistent experience                     | Parts and wholes (P4)                    | 0.45     | **yes**   | Holds with qualification: contested by S8                                                            |
| S11 (against)       | P1 leaves parents with different physics untouched                                             | What it is set against (P2)              | 0.90     | no        | Stands undisturbed: conceded by the primary                                                          |
| S11 (against)       | Such unobservable-parent hypotheses deserve non-negligible credence                            | How bearing is weighed (P6)              | 0.55     | no        | Holds with qualification                                                                             |
| S12 (against)       | Reversible or quantum computation can in principle avoid these specific costs                  | What the look can bring in (P1)          | 0.75     | no        | none raised                                                                                          |
| S12 (against)       | The savings matter at this scale, given Bekenstein's storage limit                             | Level or scale (P4)                      | 0.40     | **yes**   | Holds with qualification: storage limits remain                                                      |
| S13 (against)       | Two minutes of solar output is within reach of a star-harvesting civilization                  | Whose standpoint counts (P5)             | 0.55     | no        | Holds with qualification: speculative                                                                |
| S13 (against)       | Simulated time is decoupled from host time                                                     | Level or scale (P4)                      | 0.85     | no        | none raised                                                                                          |
| S13 (against)       | Simulators would accept geologically long run-times                                            | Whose standpoint counts (P5)             | 0.35     | **yes**   | Stalls in this framing: rests on unknowable motives                                                  |
| S14 (against)       | The near-even posterior is Kipping's own result                                                | What the look can bring in (P1)          | 0.80     | no        | none raised                                                                                          |
| S14 (against)       | The result is sensitive to the prior                                                           | How bearing is weighed (P6)              | 0.85     | no        | none raised                                                                                          |
| S14 (against)       | A near-even posterior is too weak to make base reality "the reasonable position" on P2 alone   | What counts as settled (P7)              | 0.65     | no        | Holds with qualification                                                                             |
| S15 (against)       | Searle's and IIT's positions are contested                                                     | What it is set against (P2)              | 0.85     | no        | none raised                                                                                          |
| S15 (against)       | Experience can arise from computation on some feasible substrate                               | Whose standpoint counts (P5)             | 0.50     | no        | Holds with qualification: contested by S3                                                            |
| S16 (against)       | This reply is available to proponents                                                          | What the look can bring in (P1)          | 0.65     | no        | none raised                                                                                          |
| S16 (against)       | In ancestor simulations the simulated physics mirrors the base, so the asymmetry is principled | Whether things are compared fairly (P6)  | 0.55     | no        | Holds with qualification: applies to ancestor simulations only                                       |
| S17 (against)       | The simulation hypothesis is reached by self-location reasoning, not offered as explanation    | Framings that could be re-expressed (P8) | 0.70     | no        | none raised                                                                                          |
| S17 (against)       | Parsimony therefore does not settle the matter                                                 | What counts as settled (P7)              | 0.50     | no        | Holds with qualification: contested by S5                                                            |
| S18 (against)       | Our physics has these features (a maximum speed, quantization, measurement-dependent outcomes) | What the primary rests on (P1)           | 0.90     | no        | none raised                                                                                          |
| S18 (against)       | These features are best read as computational economies                                        | How a secondary bears (P3)               | 0.15     | **yes**   | Fails under scrutiny: they fit unsimulated physics equally                                           |
| S19 (against)       | A simulated world would still be real                                                          | Framings that could be re-expressed (P8) | 0.55     | no        | Holds with qualification                                                                             |
| S19 (against)       | This bears on the opening's equation of base reality with "the world there is"                 | How a secondary bears (P3)               | 0.70     | no        | Holds; bears under another reading                                                                   |

**Stabᵢ (minimum rule):**

| **ID** | **S1** | **S2** | **S3** | **S4** | **S5** | **S6** | **S7** | **S8** | **S9** | **S10** | **S11** | **S12** | **S13** | **S14** | **S15** | **S16** | **S17** | **S18** | **S19** |
|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| Stabᵢ  | 0.40   | 0.50   | 0.35   | 0.50   | 0.50   | 0.40   | 0.30   | 0.40   | 0.60   | 0.45    | 0.55    | 0.40    | 0.35    | 0.65    | 0.50    | 0.55    | 0.50    | 0.15    | 0.55    |

- Overall claim stability: 0.408.

- Lowest Stabᵢ: 0.15 (S18). This is below 0.20, so the bottom-band reading note applies.

- Shaky claims: 9.

- Shaky share: for 2.37, against 1.18, both 0.00; total 3.55, which is 0.539 of E.

## **Calculation Record**

**(A) Settings**

- τ = 0.001.

- Default anchors and bands.

- Claim-reduction rule: the minimum, for every secondary, because each listed claim is necessary to its bearing.

- Counting convention: as in the Run Record.

- Options: none. Extended off.

- Method: Python 3.13 script with fractions.Fraction exact arithmetic and decimal at 50 significant digits for the square root. Independent recheck script with 60-digit decimal and a Newton square root.

- Display rounding: three decimals, half away from zero. Sums of declared inputs are exact at two decimals.

**(B) Inputs at full precision**

| **ID** | **Direction** | **Traction** | **Directness** | **Claim Stabs**  |
|--------|---------------|--------------|----------------|------------------|
| S1     | for           | 0.70         | 0.80           | 0.90, 0.65, 0.40 |
| S2     | for           | 0.25         | 0.75           | 0.75, 0.50       |
| S3     | for           | 0.72         | 0.80           | 0.80, 0.35       |
| S4     | for           | 0.45         | 0.70           | 0.65, 0.50       |
| S5     | for           | 0.50         | 0.85           | 0.75, 0.50       |
| S6     | for           | 0.25         | 0.55           | 0.90, 0.40       |
| S7     | for           | 0.30         | 0.45           | 0.70, 0.30       |
| S8     | for           | 0.40         | 0.55           | 0.70, 0.40       |
| S9     | for           | 0.06         | 0.25           | 0.60             |
| S10    | against       | 0.60         | 0.80           | 0.55, 0.45       |
| S11    | against       | 0.40         | 0.75           | 0.90, 0.55       |
| S12    | against       | 0.20         | 0.45           | 0.75, 0.40       |
| S13    | against       | 0.30         | 0.60           | 0.55, 0.85, 0.35 |
| S14    | against       | 0.28         | 0.75           | 0.80, 0.85, 0.65 |
| S15    | against       | 0.45         | 0.75           | 0.85, 0.50       |
| S16    | against       | 0.25         | 0.60           | 0.65, 0.55       |
| S17    | against       | 0.35         | 0.80           | 0.70, 0.50       |
| S18    | against       | 0.08         | 0.35           | 0.90, 0.15       |
| S19    | against       | 0.05         | 0.20           | 0.55, 0.70       |

Open weights: U1 0.55; U2 0.50; U3 0.35; U4 0.25; U5 0.25; U6 0.30; U7 0.15; U8 0.30.

No item is set aside, so no input is marked "not used: set aside".

**(C) Worksheet steps**

- **W1.** Every traction exceeds τ = 0.001, so all 19 are kept: S1 0.70, S2 0.25, S3 0.72, S4 0.45, S5 0.50, S6 0.25, S7 0.30, S8 0.40, S9 0.06, S10 0.60, S11 0.40, S12 0.20, S13 0.30, S14 0.28, S15 0.45, S16 0.25, S17 0.35, S18 0.08, S19 0.05. Result: m = 19, k = 0, unclassified 0, p = 8.

- **W2.** ρ = 0/19 = 0 (0.000).

- **W3.** Σa = 11.75, so ā = 11.75/19 = 0.618421052632. Σt = 6.59, so t̄ = 6.59/19 = 0.346842105263.

- **W4.** 0.40 × ā = 0.247368421053; 0.60 × t̄ = 0.208105263158. ES = 0.455473684211, within \[0, 1\] so the clamp changes nothing. Displayed 0.455; band low (0.25 ≤ ES \< 0.50).

- **W5.**

  - E = 6.59; O = 2.65; E + O = 9.24.

  - θ = 2.65/9.24 = 0.286796536797 (0.287); 1 − θ = 0.713203463203.

  - ES × (1 − θ) = 0.324845408977; CS = √0.324845408977 = 0.569952111126 (0.570).

- **W6.**

  - Reciprocals 1/Stabᵢ: S1 2.5; S2 2; S3 2.857142857143; S4 2; S5 2; S6 2.5; S7 3.333333333333; S8 2.5; S9 1.666666666667; S10 2.222222222222; S11 1.818181818182; S12 2.5; S13 2.857142857143; S14 1.538461538462; S15 2; S16 1.818181818182; S17 2; S18 6.666666666667; S19 1.818181818182.

  - Σ = 46.596181596182, so S̄ = 19/46.596181596182 = 0.407758733637 (0.408).

  - Lowest Stabᵢ 0.15 (S18).

  - Shaky claims (Stab \< 0.50), 9 in all: S1 0.40, S3 0.35, S6 0.40, S7 0.30, S8 0.40, S10 0.45, S12 0.40, S13 0.35, S18 0.15. No claim lacks a Stab.

  - Kept secondaries with Stabᵢ \< 0.50:

    - for: S1, S3, S6, S7, S8, summing to 0.70 + 0.72 + 0.25 + 0.30 + 0.40 = 2.37;

    - against: S10, S12, S13, S18, summing to 0.60 + 0.20 + 0.30 + 0.08 = 1.18;

    - both: 0.

  - Total 3.55; shaky share = 3.55/6.59 = 0.538694992413 (0.539).

- **W7.** For 9 (Σ 3.63); against 10 (Σ 2.96); both 0 (Σ 0.00). Closeness test: 2.96/3.63 = 0.815426997245, which is at least 0.75, so for and against are close. Shaky share ≥ 0.50: yes.

- **W8. Check.** A second script that does not import the first recomputed the figures from the raw inputs in (B). It entered the rows in reverse order and used a different square-root method. Its results: ā 0.6184210526…, t̄ 0.3468421052…, ES 0.4554736842…, E 6.59, O 2.65, θ 0.2867965367…, CS 0.5699521111…, S̄ 0.4077587336…, shaky share 0.5386949924…. All match the reported values, and no correction was needed.

## **The Four Takes**

**What bears.** Nine secondaries hold the argument up and ten push against it, all kept. The heaviest supports are the argument's own premises on consciousness (S3, 0.72) and on the physical cost of information (S1, 0.70), then parsimony (S5, 0.50). The heaviest objections are on-demand rendering (S10, 0.60), functionalism and IIT's own hardware allowance (S15, 0.45), and the point that P1 leaves parents with other physics untouched (S11, 0.40). The engagement score of 0.455 (low band) records that the look engages the argument fairly squarely but with modest force per row. It is engagement, not proof.

**What stays open.** The open share is θ 0.287. The weightiest questions are U1 (0.55), whether a coarse or on-demand simulation could reproduce our observations without artifacts, and U2 (0.50), whether computation can support experience. Each sits directly under one of the argument's two strongest supports. Next come U3 (0.35), whether parsimony applies to a conclusion reached by self-location, and U6 (0.30), whether the premises fail together. Nothing was set aside: no leftover and nothing below threshold.

**Checking the claims.** Overall claim stability is 0.408. Because the lowest Stabᵢ is 0.15 (S18's reading of physics as computational economy), the Shaky count and shaky share should be read first. Nine claims are Shaky. They include the contestable step under each of the two strongest supports: that any simulation yielding our observations must run near full resolution (S1, 0.40), and that digital simulation lacks experience (S3, 0.35). They also include the contestable step under the strongest objection, that on-demand rendering yields consistent experience (S10, 0.45). The shaky share is 0.539 of E: for 2.37, against 1.18.

**Recap.** The yield is Partly settled, with combined score 0.570, θ 0.287, direction tally for 3.63 against 2.96, and S̄ 0.408. Stated plainly:

- For and against are close: the smaller sum is 0.815 of the larger.

- More than half the established bearing (0.539 of E) rests on Shaky claims, and most of that shaky weight sits under the supports.

- What this look establishes would be established only if doubtful claims hold, and it describes a near-standoff, not a confirmation of the argument.

Neither the scores nor the yield say whether the argument gives good reason for its conclusion.

## **Decide**

**Yield ≠ meaning; what comes next is yours.**

- **Accept for now:** take this record as one look that found the argument closely contested, hinging on U1 and U2, and use it as it stands.

- **Look again:** run the primary again, ideally with the cited papers retrieved to settle U5, and with the omitted candidates from the equity check added.

- **Put it down:** leave this look behind and turn to something else, the base-reality question included.

## **Next Steps**

- Rerun the same primary under the same bearing criterion at least twice more, by you or another runner, to see which bands, directions and open questions recur. The Toolkit recommends three or more runs in total.

- Rerun with the references retrieved (Vazza 2025, Kipping 2020, Birch 2013, Tononi & Koch 2015), which could close gap U5.

- In that rerun, consider the candidates the equity check named as missing: critiques of the indifference principle and the reference-class problem, digital-physics programmes, and non-Western traditions on appearance and reality.

- Run under another reading in which the conclusion itself is the primary ("we inhabit base reality"), with holding it up meaning reason to think it true. S9 named this reading.

- Run under another reading that takes the opening sentence as the primary ("the world we measure is the world there is"). S19's simulation realism would bear directly there.

## **Closing**

This look recorded nineteen secondaries bearing on whether the argument gives good reason for base reality: nine for and ten against, with close totals and more than half the established bearing resting on doubtful claims. Nothing was set aside, because every listed item would make some difference. Eight questions stay open, chiefly whether cheap simulations could reproduce our physics and whether computation can support experience. The edge, the contrast this argument stands in that no look exhausts, is acknowledged here as a limit and was neither listed nor weighed.
