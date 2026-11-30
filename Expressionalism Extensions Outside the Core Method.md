# Extensions Outside the Core Method

*Outside the core method; untested on real inputs.*

## What This Is

*Expressionalism Toolkit* (Extensions Outside the Core Method) and *The Formal Model* (§B.6) say that several mathematical extensions are kept in the project repository, apart from the method. This file is where they are kept.

None of them is used in a default run, in an Extended run, or in any figure the book reports. No core score, total, setting-aside decision, or yield depends on them, and none has been tried on real inputs. They are recorded so that anyone who wants to compute a quantity the core method declares can see the forms already worked out, test them, or put them down. Where this file and the Toolkit seem to differ, the Toolkit governs.

Every parameter below is a working default, revisable under P8.

## Computed Traction

In the core method, traction is declared by the runner. *The Formal Model* (§B.2) states four constraints that any computed form of traction must meet before it can stand in for a declaration:

- **(T1) Range.** tᵢ lies in [0, 1].
- **(T2) Locality.** With a candidate's own inputs held fixed, its traction does not change when another candidate is added or removed. A normalization shared across candidates, such as dividing each candidate's weight by the sum over all candidates, violates T2 and is excluded.
- **(T3) Direction-neutrality.** Supports and objections of equal bearing strength get equal traction. Direction is recorded separately.
- **(T4) Disclosure.** Every input, assumption, form, and threshold behaviour is stated before the look begins.

### The hybrid form

The general form multiplies a membership value by a normalized evidential weight:

H(x) = clamp(μ(x) × P_norm(x | V), 0, 1)

where μ(x) is a membership function (below), P_norm(x | V) is a normalized posterior weight, and V is the conditioning information available in the look. A computed traction of this form is admissible only when P_norm is formed for each candidate on its own, as in the two-outcome form below, so that T2 holds.

### The membership families

**Linear (default).**

- μ(x) = 0 when x ≤ τ
- μ(x) = clamp((x − τ) / (1 − τ), 0, 1) when τ < x < 1
- μ(x) = 1 when x = 1

**Clamped sigmoid.**

μ(x) = clamp(1 / (1 + e^(−k(x − m))), 0, 1)

with default steepness k = 12 and midpoint m = 0.5.

### The two-outcome Bayesian form

For candidate i, with ωᵢ its membership input (not an open weight) and Bᵢ the event that the candidate bears on the primary under the bearing criterion:

tᵢ = μ(ωᵢ) × P(Bᵢ | Vᵢ)

P(Bᵢ | Vᵢ) is the posterior of a two-outcome model (bears, does not bear) for that candidate alone, under a stated prior (default uniform). Because the posterior is formed for each candidate separately, adding or removing another candidate leaves tᵢ unchanged, so the form meets T1 to T4 once its inputs are disclosed. *The Formal Model* (§B.2) names it as one admissible specialization.

## The Vector Route

These forms represent the primary and each kept secondary as a soft distribution over one shared feature space (the same support for all, normalized to sum to 1, logarithms base 2). How the features are chosen is not part of the core method and must be disclosed.

### Directness and topical overlap

With Pᵢ the distribution for kept secondary i and P_primary the distribution for the primary, and JSD the Jensen–Shannon divergence (range [0, 1] in base 2):

- **Computed directness:** aᵢ = 1 − JSD(Pᵢ ‖ P_primary)
- **Computed topical overlap** (with m kept secondaries):
  - cᵢ = 1 when m = 1
  - cᵢ = (1 / (m − 1)) × Σ over j ≠ i of (1 − JSD(Pᵢ ‖ Pⱼ)) when m ≥ 2

In the core method both are declared. The Toolkit treats topical clustering as undefined at m = 1 (Worksheet X1); a computed overlap of 1 for a lone secondary would not change that.

### Divergence among kept secondaries

The average pairwise Jensen–Shannon divergence over the kept secondaries, computed on the same distributions. It is a reading of how far apart the kept secondaries lie, not a score, and it enters nothing else.

### The directedness differential δ

For each kept secondary i, with KL the Kullback–Leibler divergence and both distributions smoothed if needed:

- D(i → p) = KL(Pᵢ ‖ P_primary)
- D(p → i) = KL(P_primary ‖ Pᵢ)
- δᵢ = clamp(D(i → p) / (D(i → p) + D(p → i) + ε), 0, 1), with ε ≥ 10⁻¹²

δᵢ reads the directed asymmetry between the secondary and the primary. It is not a direction (for, against, both) and enters no score.

## Chunks

### Chunk weights and chunk memberships

The input is divided into k chunks (for example, the clauses of a sentence, the bars of a passage, or the regions of an image), and each chunk is given a membership or weight. Normalized to sum to 1, these give a distribution p₁, …, pₖ over the chunks. How the input is divided, and how each weight is set, is disclosed.

### Tsallis density

On that distribution, with q ≠ 1:

- S_q = (1 − Σ pᵢ^q) / (q − 1)
- S_q^max(k, q) = (1 − k^(1 − q)) / (q − 1)
- φ = S_q / S_q^max(k, q)

with default q = 0.9, near the extensive limit. φ lies in [0, 1] and is a reading of how evenly the weight is spread across the chunks. It is a reading instrument only, with no claim about non-extensive physics, and it enters nothing else.

## What These Extensions Do Not Do

- They do not replace a declaration in any run the book reports.
- They do not measure the edge, transductive loss, or meaning.
- They have not been tested on real inputs, and nothing in *Metrics Checks* checks them (Section 11).
- Whether any of them adds anything beyond declared two-decimal inputs is an open question (*Open Problems*, Problem 17).

The next expression may form within the conditional space these extensions illuminate.
