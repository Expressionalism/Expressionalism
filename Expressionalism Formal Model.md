Volume Two, Part One

# The Formal Model

A Formal Statement of the Presumptions and the Structure of a Look

## Overview and Representational Status

This chapter gives a formal representation of Expressionalism across Presumptions 1–8. It stands alongside *The Expressionalism Framework* (Volume Two, Part One) and *Expressionalism Toolkit* (Volume Two, Part Two) as a technical resource, not as a higher authority or independent foundation. Formalization makes premises, scopes, domains, and status dependencies explicit so that every step can be checked and challenged; it does not prove what the Framework leaves as a starting commitment, and it does not make declared judgments objective.

The chapter has two sections, matching the two scopes kept apart in the Framework.

- **Section A (Formal Statement of the Presumptions)** states the expression-wide claims and the analysis-wide distinctions of Presumptions 1–8 in formal terms, marking each expression-wide claim with its exact epistemic kind: *door-tested*, *definitional*, *stipulated*, *theorem under stated premises*, or *starting commitment*, with one claim, repeatability, marked *conditional*. Each analysis-wide claim is marked as well, by kind and by what it applies to: any look, this framework’s analysis, or the Toolkit’s procedure.

- **Section B (Formal Structure of a Look)** states the abstract structure of a single look — traction and admissibility constraints, threshold classification, status algebra, exceptional populations, abstract forms for the core and Extended quantities, the justification for using formal and numerical structure, bounded sensitivity, governance, and standing limits.

**Authority for default values and procedures.** Section B specifies abstract forms, structural constraints, domains, and status rules. Every default numerical parameter, anchor band, operational procedure, and worked calculation is owned by *Expressionalism Toolkit* (Volume Two, Part Two). Wherever this chapter cites a concrete formula or default value, it cites the Toolkit’s Worksheet step directly and defers to the Toolkit as the sole authority.

**What this model represents — and what it does not.** Section A formalizes the philosophical distinctions of the Framework without claiming to describe what exists apart from expression. Section B models only a single look: an examination of an expression that has already obtained, together with the secondary expressions that look brings to bear. Neither section reconstructs the full web of other expressions an expression stands among, neither measures the edge or meaning, and no operational run tests or proves the Framework’s expression-wide claims. Every element of this model remains provisional and open to re-expression under Presumption 8.

## Section A: Formal Statement of the Presumptions

### A.1 Signature and Primitives

Let *U* be a domain of items. The formal language introduces four unary predicates, two binary relations, a sort of lists with its membership relation, two derived collections, and one structured tuple for an analysis:

- **Expr(*x*)**: *x* is an expression — the fundamental primitive of the schema, anything that registers as a unit. Expression is not defined through secondary synthesis or through anything more basic; the defining axiom below ties it to Unit, which glosses it without reducing it.

- **Disc(*x*)**: *x* is a discursive expression (a claim, denial, or examination), with Disc(*x*) → Expr(*x*). Non-discursive items taken up as units — such as a bird call, a neuron firing, a visual scene, or a moment of silence — may satisfy Expr(*x*) without satisfying Disc(*x*).

- **Obt(*x*)**: *x* has obtained.

- **Unit(*x*)**: *x* registers as a unit: *x* is taken as this rather than anything else in some uptake. What does the taking-up, and whether it must be a mind, is left open (Open Problems, Problems 7 and 8).

- **C(*x*, *y*)**: *x* stands in contrast with *y*. By the definitional claim of A.2, a unit stands in contrast with every item distinct from it.

- **R(*x*, *y*)**: *x* stands among, or co-stands with, *y* in a web of other expressions.

- **Lists, ∈, and items(*λ*)**: a sort Λ of lists, written λ, λ₀, λ₁, …, with the membership relation *x* ∈ λ (*x* is one of the items of λ). For a list λ, items(λ) = {*x* ∈ *U* : *x* ∈ λ}. Whether lists are themselves items of *U*, so that a list can be something an expression is not, is premise (E1) of the edge theorem (A.4); it is not assumed here.

- **Contr(*e*)**: the contrast of *e*, the collection of items *e* stands in contrast with: Contr(*e*) = {*y* ∈ *U* : C(*e*, *y*)}.

The primitive and its gloss are tied by one **defining axiom** (Definitional):

Expr(x) ↔ Unit(x)

To be an expression and to register as a unit are the same. The axiom is a declared definition, not a discovery; a reader who holds a notion of expression that requires no unit uses a different notion, to which the definitional claims below do not apply.

A **look** is represented as a triple:

L = ⟨e, S, b⟩

where *e* ∈ *U* with Expr(*e*) is the primary expression (written *e* throughout Section A to keep it distinct from total established traction *E* in Section B), *S* is the finite set of candidate secondary expressions evaluated in the look, and *b* is the look’s bearing criterion — the stated standard fixing what holding *e* up and pushing against *e* mean in *L*. A look is written *L* and a list λ; the two are never the same kind of object.

### A.2 Labeled Definitions and Stipulations

Several expression-wide claims follow from what it is to register as a unit or from conventions adopted to let the schema operate. Naming them explicitly distinguishes definitions and stipulations from discoveries.

- **Unit obtainability and contrast (Definitional — P1, P2).** Registering as a unit entails obtaining and standing in contrast with every item distinct from it:

Unit(x) → Obt(x) ∧ ∀y (y ≠ x → C(x, y))

The formula makes no existential claim. Its second conjunct is universal: *x* contrasts with whatever else there is, and nothing in it says that anything else is. That *x* is distinct from its own absence is part of what Unit means (this rather than nothing), not a further item that *x* contrasts with; something indistinguishable from its own absence registers as nothing. Any second existing item comes from Presumption 5 (A.5), not from contrast. The claim is definitional for every unit, discursive or not; for discursive expressions the door test illustrates it but does not prove it (A.3). A notion of expression that required no unit — or a non-dual state never expressed in any way — lies outside this claim.

- **Contrast as relation (Definitional — P3).** Because contrast holds between *x* and what *x* is not, C(*x*, *y*) is a binary relation on *U*. Nothing is claimed of C(*x*, *x*); the relation is used only between distinct items.

- **Minimal self-pointing (Definitional — P3).** Every expression stands at least as itself, expressed by reflexive identity *e* = *e*. Minimal self-pointing is identity, named as pointing: a declared definition, not an empirical or metaphysical discovery. It does not establish that every expression refers to itself in a fuller, directed sense, and it fixes no mode reading inside a look. Other-pointing is not claimed of every expression. Self-pointing and other-pointing exhaust the directions pointing can take, since whatever an expression points toward either is that expression or is not; they are not exclusive, and an expression can point both ways at once. Partial self-reference, such as a sentence about the paragraph that contains it, counts as other-pointing toward a whole that includes the expression.

- **Minimal layering: at least a single (Stipulated — P4).** Given Unit(*e*), any expression counts as at least a single (a minimal passive unit), by stipulation. Richer layering — singles, sequences, and nests at a chosen scale — belongs to analysis, not to every expression.

- **Minimal comparability (Stipulated — P6).** Any relation of contrast C(*x*, *y*) counts as a comparison, at least as different, by stipulation and without implying any common unit of measurement.

### A.3 The Door-Test Schema and Its Exact Scope

The Framework tests discursive claims with the **door test**: does denying a condition already rely on it? Stating the test as a logical schema fixes both its genuine force and its exact boundary.

Let φ be a candidate condition, and let *d* be a discursive act (Disc(*d*)) asserting a denial. Suppose φ(*d*) is a precondition of performing *d*. Two logical cases must be kept apart.

**Case 1: Universal denial (self-refuting).** If *d* asserts the global negative ∀*x* ¬φ(*x*) — for example, “nothing has obtained” — then performing *d* already instantiates φ(*d*), yielding ∃*x* φ(*x*) and directly refuting the universal denial:

Disc(d) ∧ φ(d) ⊢ ∃x φ(x) (refuting ∀x ¬φ(x))

Presumption 1’s claim that something has obtained is therefore **door-tested** outright against global denial.

**Case 2: Existential or modal denial (not refuted).** If *d* asserts an existential denial ∃*x* (Expr(*x*) ∧ ¬φ(*x*)) or a modal denial ◇∃*x* (Expr(*x*) ∧ ¬φ(*x*)) — for example, “expression needs no contrast” — then the fact that the discursive denial *d* itself satisfies φ(*d*) is logically consistent with the truth of what *d* asserts:

Disc(d) ∧ φ(d) ⊭ ∀x (Expr(x) → φ(x))

Inferring ∀*x* (Expr(*x*) → φ(*x*)) from φ(*d*) alone commits a quantifier-shift fallacy. To obtain the restricted universal ∀*x* (Disc(*x*) → φ(*x*)), one needs the separate premise that φ is a precondition of *every* discursive act; once that premise is granted, the door test illustrates it rather than proving it independently. This is the standing of contrast, relation, and minimal self-pointing: for discursive expressions the door test illustrates them, and their support is definitional (A.2), resting on Unit and the defining axiom, not on the test.

**Conditional repeatability (P3).** For any expression *e* that is taken up again — recalled, compared, denied, or examined — *e* must be recognizable as the same; denying “this expression cannot be recognized again” picks *e* out a second time. The claim is of a sixth kind, *conditional*: it holds of any expression that is taken up again and is not claimed of any other. The door test applies to any discursive denial of re-identification made of such an expression, while leaving expressions never taken up again outside its claim.

**Non-discursive boundary.** Because the door test operates only on discursive acts *d*, it reaches no non-discursive item. The definitional claims of A.2 hold of every unit, so what extends them to a bird call, a neuron firing, or a raw sensation prior to any look is that such an item registers as a unit at all, in an uptake that is not discursive. That is a **starting commitment** about the reach of the primitive, not a door-test result; granted it, obtainability, contrast, and relation follow for such items by the same definitions. Against direct-acquaintance views that posit an unmediated, contrastless given, Presumption 1’s threshold is likewise a starting commitment rather than a proof.

### A.4 The Edge Theorem Under Three Named Premises

Presumption 3 claims that no enumeration completes what an expression is not. Stated formally, this is a theorem conditional on three explicit premises. For any expression *e* ∈ *U*:

- **(E1) Unrestricted, untyped contrast.** Contr(*e*) = *U* \\ {*e*}, and Λ ⊆ *U*: anything in *U* distinct from *e*, including lists themselves, counts as something *e* is not. The unrestricted part follows from the definitional claim of A.2; the premise’s own content is that lists are items of the same domain, untyped.

- **(E2) No self-containment (well-foundedness of list membership ∈).** No list contains itself, either directly (λ ∉ λ) or through any finite chain of lists (λ₀ ∈ λ₁ ∈ … ∈ λ₀ fails for every finite chain). Since an expression may itself be a list, the premise covers any expression that is one.

- **(E3) On-demand singleton formation.** Whenever a list is presented, the one-item list {*e*} containing *e* can be formed.

**Theorem (List-Incompleteness of Contrast).** Under premises (E1)–(E3), no presented list λ contains every contrast of *e*:

∀λ ∈ Λ, items(λ) ≠ Contr(e)

**Proof.** Let λ ∈ Λ be any presented list with member collection items(λ). Two exhaustive cases arise.

- *Case 1 (λ ≠ e).* By (E1), λ ∈ Contr(*e*). By (E2), λ ∉ items(λ). Therefore λ ∈ Contr(*e*) \\ items(λ), so items(λ) ≠ Contr(*e*).

- *Case 2 (λ = e).* By (E3), the one-item list {*e*} can be formed. By (E2), {*e*} ≠ *e* (otherwise *e* ∈ *e*, violating no self-containment), so {*e*} ∈ Contr(*e*) by (E1). If {*e*} ∈ items(λ) = items(*e*), then *e* ∈ {*e*} ∈ *e*, forming a two-step self-containment chain ruled out by (E2). Hence {*e*} ∉ items(λ), so items(λ) ≠ Contr(*e*). ∎

Adding the omitted item produces a new presented list to which the same two-case argument applies.

**Logical character.** This argument is a **well-foundedness (foundation) argument**, close kin to the set-theoretic result that there is no universal set given foundation and singletons. It is *not* a diagonal construction: Cantor’s and Russell’s diagonal arguments require no well-foundedness assumption, whereas this theorem depends directly on (E2).

**Where the theorem fails.** Whenever any of (E1)–(E3) fails, the theorem does not go through:

- in non-well-founded set theories (or systems admitting a universal set, such as Quine’s New Foundations), where (E2) fails;

- in type-stratified systems where lists occupy a higher type than *e* and cannot enter Contr(*e*), where (E1) fails;

- in domain-bounded looks — including every Toolkit run, whose bearing criterion *b* restricts what counts as bearing on *e* — where (E1) is restricted;

- in a fixed, finite stock of lists to which no new list can be added, where (E3) fails.

**Boundary of the theorem.** The stronger claim that *no look of any kind* — including a domain-bounded or non-enumerative look — exhausts an expression’s contrast is a **starting commitment** illustrated by this theorem, not a corollary proved by it.

**Separation of four distinct limits.** The formal model keeps four notions strictly separate: (1) **the edge**, the contrast an expression stands in that no look exhausts — it differs by expression, and it enters every look in the same way: acknowledged, never listed, never weighed — never a row, never a quantity, and never lowering confidence in what an expression establishes (*e* = *e* holds with full certainty while its edge stays unexhausted); (2) **open questions**, particular articulable questions a look could not settle (such as what “*a*” refers to beyond *a* = *a* or how “=” behaves elsewhere); (3) **leftover**, listed candidates judged to make no difference to *e* under *b*; and (4) **transductive loss**, what a representation fails to carry of an original encounter or primary itself. A fuller statement of the primary, and secondaries that report the encounter, can narrow transductive loss; nothing removes the edge.

### A.5 Presumption 5 as a Labeled Axiom

Because *expression* is a primitive and is not defined through secondary synthesis, Presumption 5’s expression-wide claim is stated openly as a labeled axiom (a **starting commitment**, neither definitional nor door-tested):

∀x (Expr(x) → ∃y (y ≠ x ∧ Expr(y) ∧ R(x, y)))

This axiom, not contrast, is where the existence of a second item enters Section A. The contrast clause of A.2 is universal and asserts nothing about whether anything other than *x* is. Together with Presumption 1 (∃*x* Expr(*x*), door-tested), the axiom entails that at least two expressions obtain; so the claim that there is more than one expression is exactly as strong as the starting commitment of Presumption 5, and a reader who rejects that commitment does not inherit it from anywhere else in Section A. The relation *R* expresses relational embeddedness and co-standing, not temporal succession and not construction out of prior parts. Crucially, **no well-foundedness is imposed on** ***R***: expressions may co-emerge and mutually co-stand without running back to an unconstituted first expression. Leaving *R* non-well-founded is consistent with premise (E2) of the edge theorem because list membership ∈ and relational co-standing *R* are distinct relations at different levels.

An atomist who holds that genuinely simple, self-standing units exist rejects this axiom at Presumption 5 without being refuted by Section A, and may still apply the look-level structure of Section B.

### A.6 Formal Summary of the Analysis-Wide Distinctions (P1–P8)

Once a look *L* = ⟨*e*, *S*, *b*⟩ begins, the analysis-wide distinctions of Presumptions 1–8 come into play:

- **Open Field and halt (P1).** The Open Field is the synthesis space indexed to *L* (not a prior field). Without a supplied primary no look begins, and a run prints only the halt note. *S* is finite and may be empty: if *S* = ∅, *L* halts at silence; otherwise *L* proceeds.

- **Contrasting parts (P2).** Particular differences emerge among *e* and the candidates in *S*; which differences appear depends on *S*.

- **Bearing, polarity, and functional roles (P3).** Bare contrast C(*e*, *s*) carries no direction. Bearing polarity *dᵢ* ∈ {for, against, both} arises dependently from the triple ⟨*e*, *sᵢ*, *b*⟩ once the bearing criterion *b* is fixed — neither intrinsic to bare contrast apart from a look nor arbitrary once *b* is set, since the expressions’ actual relations constrain it: once *b* is set, how the members of *S* fall under it is not up to *L*. Whether this holds apart from every look is left open (Open Problems, Problems 5 and 6). Candidates judged to make no difference under *b* are *leftover* and take no functional role. Bearing candidates act as relators (active connectors pointing in self-pointing mode, other-pointing mode, or both) toward the primary *e* as related (passive anchor); roles are functional, may change with the scale at which a whole is held, and may invert across looks (Functional Role Shift: a secondary becoming the primary of a new look, or acting as a passive anchor at another scale). The Toolkit reports the pointing modes only in Extended runs (Toolkit, Worksheet X2).

- **Layering (P4).** Within analysis, repeatable entities organize functionally into singles, sequences, and nests, so that analysis can hold a whole as one unit at whatever scale it chooses; an item’s role can change with scale. Presumption 5’s primary-among-secondaries needs a unit held fixed, and layering is how analysis gets one at the scale chosen. The default Toolkit uses layering only through the doubt category for parts and wholes (the level or scale on which a bearing depends) and one Extended readout (how layered the kept secondaries are).

- **Primary-as-anchor asymmetry (P5).** Inside *L*, *e* is held fixed as the subject of examination while members of *S* are brought to bear on it. Holding *e* fixed is a role, never a certification of truth: a false claim may serve as *e*. Secondary synthesis — the assembling and weighing of *S* on *e* inside *L* — is kept distinct from the background web *R*(*e*, *y*), which no look recovers.

- **Fallible measurement and interpretive restraint (P6).** Comparability becomes fallible weighing of how strongly and how squarely each member of *S* bears on *e*, without assuming a natural common unit. Where traction is low or leftover appears, interpretive gestures stay operationally restrained (an overridable heuristic, not an ontological claim).

- **Weighing and provisional yield (P7).** What the kept secondaries establish (in either direction) is weighed against what stays open into one provisional yield describing how *L* came out. Inside *L*, epistemic standing appears as graded, fallible confidence in connectable relations (closer to credence than to a theory of truth), and reflective significance appears as the tension between what *L* establishes and what it leaves open.

- **Return of responsibility (P8).** Once *L* reaches a yield, P1–P7 impose no requirement to continue. Silence on what comes next follows logically; treating three outcomes — **accept for now**, **look again**, and **put it down** — as equally legitimate and returning responsibility to the user is an anti-dogmatic design commitment, not a deductive entailment from P1–P7. Putting the distinctions down ends the analysis; it does not cancel the expression-wide conditions, since putting the book down is itself an expression.

Every analysis-wide claim is graded, as §A.7 grades the expression-wide claims, and marked by what it applies to: any look, whatever method carries it out; this framework’s analysis; or the Toolkit’s procedure. Four kinds occur. A claim is definitional when it follows from what a look is, *L* = ⟨*e*, *S*, *b*⟩, or from how the framework defines its terms; stipulated when the framework fixes a convention of description; a starting commitment of analysis when it is argued from what analysis needs but not proved; and an operational convention when it fixes a detail of how analysis is carried out (such as a default, a formula, an anchor, a setting, or the form of a record) that can be changed under Presumption 8 without rejecting any claim of the other kinds. The Framework’s What a Reader May Deny takes up the starting commitments of analysis.

| **Presumption** | **Claim**                                                                                                                                        | **Epistemic kind**              | **Applies to** | **Boundary**                                                                                                                                                                                            |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| —               | A look has a supplied primary *e*, a finite set *S* of evaluated secondaries, possibly empty, and a bearing criterion *b*: *L* = ⟨*e*, *S*, *b*⟩ | Definitional                    | Any look       | Without *e* or *b* no look begins; a different *b* makes a different look; with *S* = ∅ the look halts at silence                                                                                       |
| P1              | The Open Field is the space of analysis indexed to *L*                                                                                           | Definitional                    | Any look       | Opens when *L* begins; not a prior field                                                                                                                                                                |
| P2              | Which particular differences appear depends on *S*                                                                                               | Definitional                    | Any look       | Concerns what *L* lists, not what *e* is not                                                                                                                                                            |
| P3              | Bearing direction is read against *b*; bare contrast C(*e*, *s*) carries none                                                                    | Definitional                    | Any look       | Whether logical incompatibility carries polarity before any look is left open (Problem 6)                                                                                                               |
| P3              | Once *b* is set, how the members of *S* fall under it is not up to *L*                                                                           | Starting commitment of analysis | Any look       | Not “fixed apart from every look”; Problems 5 and 6 stay open                                                                                                                                           |
| P3              | No look fully takes in where it is taken from while it is under way                                                                              | Starting commitment of analysis | Any look       | Not a theorem; self-pointing and self-description are not denied; a later look can examine *L*; any other kind of grasp is left open (Problem 12)                                                       |
| P3              | Bearing is defined to include opposition, so objections are weighed alongside support                                                            | Starting commitment of analysis | This framework | A choice about what bearing covers; a reader may count only support                                                                                                                                     |
| P3, P6          | Bearing comes in degrees, with no difference (leftover) as the bottom of the scale, weighed without a natural common unit                        | Starting commitment of analysis | This framework | A provision of analysis, not required by contrast                                                                                                                                                       |
| P3, P7          | Leftover, open questions, and the edge are kept apart                                                                                            | Starting commitment of analysis | This framework | The edge is never a row or a quantity                                                                                                                                                                   |
| P3              | Relateds and relators are functional roles and may shift across looks (Functional Role Shift)                                                    | Definitional                    | This framework | Roles, not intrinsic properties                                                                                                                                                                         |
| P4              | *L* holds its primary as one unit at a chosen scale                                                                                              | Definitional                    | Any look       | The choice of scale belongs to *L* and is open to challenge                                                                                                                                             |
| P4              | The layers analysis builds are named singles, sequences, and nests                                                                               | Stipulated                      | This framework | The names are fixed by convention; the layering they name is a functional organization, not a prior structure                                                                                           |
| P5              | *e* is held fixed as the subject, and the members of *S* are brought to bear on it                                                               | Definitional                    | Any look       | Holding *e* fixed certifies nothing about its truth; *S* is not the background web *R*(*e*, *y*)                                                                                                        |
| P6              | Interpretive gestures stay restrained where traction is low or leftover appears                                                                  | Operational convention          | This framework | An overridable default, not an ontological claim                                                                                                                                                        |
| P7              | What the kept secondaries establish is weighed against what stays open in one provisional yield                                                  | Starting commitment of analysis | This framework | A choice about how a look closes; the yield describes *L*, not the truth or meaning of *e*, and meaning is never quantified                                                                             |
| P8              | Once *L* reaches a yield, nothing further is required inside *L*                                                                                 | Definitional                    | This framework | Follows from what a yield is: the close of a look                                                                                                                                                       |
| P8              | Three outcomes stand level, no verdict is issued, and responsibility returns to the user                                                         | Starting commitment of analysis | This framework | An anti-dogmatic design commitment, not a deduction from P1–P7                                                                                                                                          |
| —               | How *b* is recorded: in one line, in the Header                                                                                                  | Operational convention          | The Toolkit    | That *L* has one *b*, fixed before any direction is read against it, is definitional (first row and the P3 direction row; the Framework’s A Note on Words); only the form of the record is a convention |
| —               | Formulas, anchors, bands, weights, the threshold τ, and the open share                                                                           | Operational convention          | The Toolkit    | Owned by the Toolkit; abstract forms in Section B                                                                                                                                                       |

### A.7 Master Classification of Expression-Wide Claims

Every claim the Framework makes beyond analysis is sorted by its exact epistemic kind. Five labels cover all but one claim — door-tested, definitional, stipulated, theorem under stated premises, and starting commitment — and one claim, repeatability, is *conditional*. The Framework’s What a Reader May Deny takes up the claims a reasonable reader could reject.

| **Presumption** | **Claim**                                                                           | **Epistemic kind**                                          | **Scope and boundary**                                                                                                                       |
|-----------------|-------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| —               | Expr(*x*) ↔︎ Unit(*x*)                                                               | Definitional (defining axiom)                               | Glosses the primitive without reducing it; what does the taking-up is left open                                                              |
| P1              | Something has obtained                                                              | Door-tested (global denial); definitional (each expression) | The global denial “nothing has obtained” refutes itself; that each expression has obtained follows from Unit                                 |
| P1              | Whatever bears in an inquiry bears as something expressed                           | Starting commitment                                         | The threshold against direct-acquaintance views; not settled by the door test, which reaches only the report                                 |
| P2              | Every expression stands in contrast with every item distinct from it                | Definitional (every unit, discursive or not)                | Universal, not existential; the door test illustrates it for discursive expressions but does not prove it; unexpressed states lie outside it |
| P3              | Contrast is a relation                                                              | Definitional                                                | Follows directly from P2                                                                                                                     |
| P3              | Minimal self-pointing (*e* = *e*)                                                   | Definitional                                                | Declared definition; fixes no directed mode reading inside a look                                                                            |
| P3              | Recognizability as the same when taken up again                                     | Conditional                                                 | Holds only of expressions taken up again; the door test applies to its denial made of such an expression                                     |
| P3              | No presented list completes an expression’s contrast                                | Theorem under stated premises                               | Requires (E1)–(E3); foundation argument; fails in non-well-founded, typed, domain-bounded, and fixed finite settings                         |
| P3              | No look of any kind exhausts an expression’s contrast                               | Starting commitment                                         | Illustrated, not proved, by the list-incompleteness theorem                                                                                  |
| P4              | Any expression is at least a single                                                 | Stipulated                                                  | Minimal unit convention, given Unit                                                                                                          |
| P5              | Every expression stands among other expressions                                     | Starting commitment (labeled axiom)                         | Non-temporal relational embeddedness; *R* need not be well-founded                                                                           |
| P6              | Contrasting expressions are comparable, at least as different                       | Stipulated                                                  | Implies no common unit of measurement                                                                                                        |
| P1–P6           | Non-discursive items register as units prior to a look (the reach of the primitive) | Starting commitment                                         | Beyond the reach of the discursive door test; granted it, the definitional claims apply to such items                                        |

### A.8 What Section A Does Not Prove

Section A explicitly declines to prove eight claims, each carried in *Open Problems* (Volume Two, Part Three):

- Presumption 5’s relational embeddedness against logical, semantic, or phenomenal atomism;

- Presumption 1–2’s expression threshold against direct-acquaintance views positing a contrastless given;

- whether non-discursive items register as units prior to any look, and what does the taking-up in which anything registers;

- whether domain-bounded or non-enumerative looks have an inexhaustible edge in any sense stronger than practical incompleteness;

- whether logical incompatibility among plain assertions carries polarity prior to a look’s bearing criterion;

- that once *b* is set, how the members of *S* fall under it is not up to the look, which §A.6 states and grades but does not prove;

- that no look fully takes in where it is taken from while it is under way, and whether a look grasps where it is taken from in some way other than by examining it;

- what distinguishes an expression capable of judgment and responsibility at Presumption 8 from one that is not.

## Section B: Formal Structure of a Look

### B.1 Object of Section B and the Staging Axiom

Section B formalizes the structure of a single look *L* = ⟨*e*, *S*, *b*⟩. Its quantities lie in \[0, 1\] unless another domain is stated, and every quantity is explicitly marked as *declared* (supplied by the runner with a rationale), *computed* (derived deterministically from declared inputs by a stated rule), or *deliberately without value*.

**Staging Axiom (Bootstrap and Origination Asymmetry).** The formal apparatus is defined only for a primary expression *e* already supplied to a look; it never claims to generate the first expression or the first secondary. Given a supplied primary *e* and bearing criterion *b*, the first operational act is to fix a finite set of evaluated candidate secondaries *S* = {*s*₁, …, *s_(N)*} (after any duplicate merges) and assign each *sᵢ* a traction *tᵢ* ∈ \[0, 1\] (or status *unavailable*).

- If no primary is supplied, no look begins: the run prints only the halt note (Population Case 1). If *S* = ∅ (*N* = 0), the look halts at silence (Population Case 1); only the halt note prints, and no quantity is reported.

- If *N* ≥ 1 and every evaluated candidate has *tᵢ* ≤ τ, every candidate is set aside (Population Case 3); kept-set calculation stops, the yield is forced to *No settled reading*, and reporting continues in full.

- If *N* ≥ 1 and some traction is *unavailable*, that candidate is unclassified and the kept set is undetermined (Population Case 4).

- Otherwise, the kept set *K* is non-empty (*m* ≥ 1) and weighing proceeds in fixed sequence (Population Case 2).

The bootstrap and origination asymmetry is thereby registered as a permanent, labeled operational limit. No prior field is installed and no ex-nihilo generation is claimed.

### B.2 Traction and Admissibility Constraints (T1–T4)

For each candidate *sᵢ* ∈ *S*, **traction** *tᵢ* ∈ \[0, 1\] represents the degree to which *sᵢ* bears on *e* under *b* — strictly conditionally, answering one question: if *sᵢ* holds, how much would that alone change how *e* stands, in the sense *b* gives? It measures bearing whether by holding *e* up or by pushing against it, and it is not a measure of whether *sᵢ* holds; that is the stability of its required claims (B.4, item 4).

**Declared default.** In the core method, *tᵢ* is declared directly by the runner with a conditional-move rationale (Toolkit, Making the Judgments; two-decimal anchor bands). Declaration is the default because no computed construction yet satisfies the Framework’s requirements with fewer assumptions than a disclosed judgment, and recording the rationale keeps every declaration inspectable and challengeable across reruns.

**Admissibility constraints for computed traction.** Computed specializations of traction are admissible outside the core method provided every candidate specialization satisfies four jointly necessary constraints:

- **(T1) Range.** *tᵢ* ∈ \[0, 1\] for all admissible inputs.

- **(T2) Locality.** With *sᵢ*’s own inputs held fixed, *tᵢ* does not change when another candidate is added to or removed from *S*. Locality is not statistical independence: adding a candidate may lead a runner to revise a judgment about an existing item, which is then declared. Shared L1 normalization across candidates violates (T2) because it forces Σ *tᵢ* ≤ 1, capping mean kept traction at 1/*m* and making it impossible for two independent strong supports — or a strong support and a strong objection — to each bear fully.

- **(T3) Direction-neutrality.** Supporting and opposing considerations of equal bearing strength under *b* yield equal traction; opposition never lowers traction and never triggers setting aside. Direction *dᵢ* is recorded separately.

- **(T4) Disclosure.** Every input, assumption, functional form, threshold behavior, and mapping from exclusions to reason classes is stated before the look begins.

### B.3 Threshold, Setting Aside, Status Algebra, and Exceptional Populations

**Threshold check and kept set.** Let τ ∈ \[0.0001, 0.01\] be the run’s threshold, fixed before any traction is declared (default τ = 0.001; Toolkit, Worksheet W1). The threshold check partitions evaluated candidates whose tractions are available into the **kept set** *K* (size *m*) and the **set-aside set** (size *k*):

K = {sᵢ ∈ S : tᵢ \> τ}

Every candidate with *tᵢ* ≤ τ is set aside and excluded from every kept-set mean, total, score, direction tally, shaky share, and Extended kept-set reading; it remains counted in *N*. Any candidate whose traction is *unavailable* is **unclassified** and remains counted in *N*.

**Reason classes.** Each set-aside item receives exactly one reason class: **leftover** (declared *tᵢ* = 0, recording the runner’s judgment that the item makes no difference to *e* either way under *b*) or **below threshold** (0 \< *tᵢ* ≤ τ, arising under a raised τ or custom/computed traction; the item keeps its declared direction in the record and notes that the setting, not a judgment of no difference, set it aside). Under the Toolkit’s default two-decimal anchors, a declared traction is either 0.00 or at least 0.01, so at default τ = 0.001 only 0.00 is set aside, as leftover. Setting aside never records disagreement and never claims that no relation of any kind exists.

**Exact comparisons.** All classifications, flags, and band assignments are decided on exact recorded values, never on rounded display figures. Declared decimals are read as exact rationals; every boundary inequality is evaluated exactly (*tᵢ* ≤ τ sets aside; Stab \< 0.50 flags Shaky; Stab \< 0.20 triggers the bottom-band reading note; engagement score equal to a cut-point enters the higher band; Toolkit, Comparisons at a Threshold).

**Status algebra.** Every quantity in a look carries one of four statuses:

- **available**: the quantity has a valid value;

- **unavailable**: a required input is missing or was not actually calculated;

- **undefined**: all required inputs are present, but they yield no mathematical value or lie outside the quantity’s defined domain (for example, a mean at *m* = 0, θ at *m* = 0, or topical clustering at *m* = 1);

- **not applicable**: the quantity does not apply to the look’s active configuration (for example, an Extended reading when Extended is off).

**Domain gates come first.** A quantity whose domain excludes the case at hand is *undefined* whatever its other inputs: θ and CS at *m* = 0, the kept-set means and every kept-set score at *m* = 0, and topical clustering (X1) at *m* = 1. An unavailable input to such a quantity does not make it unavailable; the gate is checked before any input.

When the quantity’s domain admits the case, statuses propagate strictly along actual dependency edges; a quantity unaffected by a missing input retains its own value. When its inputs carry mixed non-available statuses, precedence is strictly ordered:

*unavailable ≻ undefined ≻ not applicable*

with every contributing cause listed. No missing value is ever replaced by zero; a printed 0 always denotes a genuine zero. A quantity undefined because nothing is kept displays as “undefined (nothing kept)”, and the engagement score in that case as “undefined (all items set aside)”; the four statuses keep their names.

**Exceptional population cases.** Four population cases, mutually exclusive and jointly exhaustive, govern every run (matching Toolkit, Exceptional Populations). They are exhaustive because, once *N* ≥ 1, either some traction is unavailable (Case 4) or every item is classified, in which case either all are set aside (Case 3) or not (Case 2):

| **Case** | **Condition**                                                         | **Required formal state**                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|----------|-----------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Case 1   | *S* = ∅ (*N* = 0); or no primary supplied                             | Halt at silence when *S* = ∅; with no primary supplied, no look begins. Either way only the halt note prints: ρ, every score, the totals (*E*, *O*, θ), and the yield are *not reported*. No report is fabricated.                                                                                                                                                                                                                                               |
| Case 2   | Evaluated, not all set aside (*N* ≥ 1, *k* \< *N*, none unclassified) | An ordinary run; ρ may be 0. ρ = 0 states only that no evaluated item was set aside; no leftover is required.                                                                                                                                                                                                                                                                                                                                                    |
| Case 3   | *k* = *N* ≥ 1 (all set aside; *m* = 0)                                | ρ = 1. Kept-set calculation stops; yield forced to *No settled reading*. The engagement score reads “undefined (all items set aside)”, and θ, CS, overall claim stability, the shaky share, and the Extended kept-set readings read “undefined (nothing kept)”. *E* = 0 and direction tally counts/sums = 0 (genuine empty sums). Open questions and *O* are still reported. Extended numerical adequacy figure (if declared) still applies, as it uses ρ alone. |
| Case 4   | At least one *tᵢ* is *unavailable*                                 | Unclassified item(s) remain in *N*. *K* is undetermined, so ρ, every kept-set quantity, *E*, θ, CS, and direction tally are *unavailable*. *O* and classifications of other items retain their own values or statuses. Yield is not forced.                                                                                                                                                                                                                      |

### B.4 Abstract Forms of the Core and Extended Quantities

All default numerical constants, anchor bands, and step-by-step calculations are owned by *Expressionalism Toolkit* (Volume Two, Part Two). Each form below cites its corresponding Toolkit Worksheet step.

**1. Set-aside share (Toolkit, Worksheet W2).** For *N* ≥ 1 with no unclassified item:

ρ = k / N

ρ ∈ \[0, 1\] is the set-aside share: the share of evaluated items set aside, and nothing more. It is not the edge, not a pointing mode, and enters no core score or total (*E*, *O*, θ, ES, CS, or overall claim stability).

**2. Kept-set means and engagement form (Toolkit, Worksheets W3–W4).** Each kept secondary *sᵢ* ∈ *K* carries a declared directness *aᵢ* ∈ \[0, 1\] (how squarely *sᵢ* addresses *e* as stated, independent of agreement) and traction *tᵢ* ∈ (τ, 1\]. Over *K* (*m* ≥ 1):

ā = (1/m) Σᵢ aᵢ

t̄ = (1/m) Σᵢ tᵢ

The **engagement score** has the convex linear form:

ES = clamp(w_a ā + w_t t̄, 0, 1), w_a + w_t = 1, w_t \> w_a \> 0

The structural ranking *wₜ* \> *wₐ* ensures that substantive bearing force outweighs mere on-topic directness, preventing weak but squarely on-topic commentary from dominating the score. *Expressionalism Toolkit* (Worksheet W4) instantiates *wₐ* = 0.40 and *wₜ* = 0.60, with provisional engagement-band cut-points at 0.25, 0.50, and 0.75. ES is direction-neutral and measures engagement, not confirmation.

**3. Established and open totals, open share, and combined form (Toolkit, Worksheet W5).** Let *Q_(L)* = {*q*₁, …, *qₚ*} be the finite set of distinct open questions (types: *clash*, *unsettled reading or contrast*, *gap*) arising in *L*, each with declared open weight *oⱼ* ∈ (0, 1\] answering the same conditional-impact question as traction under *b*. Set-aside items and the edge never enter *Q_(L)*. (The open-question set is written *Q_(L)* to keep it apart from the domain *U* of Section A.) The totals and **open share** θ are:

E = Σᵢ tᵢ

O = Σⱼ oⱼ

θ = O / (E + O) (m ≥ 1)

Because *m* ≥ 1 implies *tᵢ* \> τ \> 0 for every *i* ∈ *K*, *E* \> 0 holds strictly whenever θ is defined, guaranteeing *E* + *O* \> 0 and θ ∈ \[0, 1). When *p* = 0, *O* = 0 and θ = 0. The **established share** is 1 − θ ∈ (0, 1\].

*What E measures.* *E* totals the bearing the kept secondaries would have if they hold, since each *tᵢ* is judged on that assumption (B.2). It is not a measure of whether they hold; that is claim stability (item 4). So a yield of *Mostly settled* means the look left little open, not that the question is decided, and “established” names what the kept secondaries would establish, in either direction, if they hold. The **combined score** is the geometric mean of engagement and established share:

CS = √(ES × (1 − θ))

*Structural properties.* Because CS is a geometric mean, it always lies between ES and 1 − θ; whenever 1 − θ \> ES (including *p* = 0 when ES \< 1, where CS = √ES), CS exceeds ES, so CS must be read as the balance of both factors rather than as ES discounted. The combined score has no bands of its own and is never read on the engagement bands. Recording a leftover item does not alter *E*, *O*, θ, or CS. Adding an open question or increasing *oⱼ* raises θ and lowers CS. Because *E* and *O* are additive sums, *E*, *O*, θ, and CS are **not splitting-invariant**: splitting one consideration into multiple rows without reducing their tractions raises *E* and lowers θ without adding evidence, while splitting one open question can raise θ. Counts *m* and *p* (and recorded merges) are therefore mandatory companions.

**4. Claim stability and shaky share (Toolkit, Worksheet W6).** Each kept secondary *sᵢ* ∈ *K* carries a non-empty list of required claims, each with declared stability Stab ∈ \[0, 1\]. By default, *sᵢ*’s reduced stability is Stab*ᵢ* = min*ᵣ* Stabᵢ,ᵣ (justified when every listed claim is necessary for the bearing to stand; where claims are alternatives, a look declares an alternative reduction rule). **Overall claim stability** is the unclamped harmonic mean over *K*:

S̄ = m / Σᵢ (1 / Stabᵢ)

*Precedence, granularity, and boundary behavior.* If any Stab*ᵢ* is *unavailable* (including when a kept secondary has no required claim listed), overall claim stability is *unavailable*, even if another Stab*ᵢ* equals 0. Otherwise, if any Stab*ᵢ* = 0, the harmonic mean is taken at its continuous limit, 0. Repeating the same claim under one secondary leaves the minimum unchanged, whereas splitting a claim into parts with different stabilities or splitting a secondary into separate rows changes S̄; no splitting invariance is claimed, and the look’s counting convention governs. Overall claim stability sits beside CS and never multiplies or discounts CS or any other score. Because the harmonic mean is unweighted by traction and drops sharply near zero, it is always paired with the lowest Stab*ᵢ*, the count of Shaky claims (Stab \< 0.50), and the **shaky share** of *E* (Toolkit, Worksheet W6), reported both per direction and in total:

shaky share = (Σ of tᵢ over i with Stabᵢ \< 0.50) / E

**5. Direction tally (Toolkit, Worksheet W7).** Each kept secondary carries a declared direction *dᵢ* ∈ {for, against, both} read against *b*. The direction tally reports, for each direction *d*, the count \|{*i* ∈ *K* : *dᵢ* = *d*}\| and summed traction Σ_(i ∈ K, dᵢ = d) *tᵢ*. Direction enters no score and no setting-aside decision; the tally is a descriptive count and sum, never a net subtraction or weighing of evidence.

**6. Yield and coherence constraints (Toolkit, Yield).** The **yield** is a declared label from {*Mostly settled*, *Partly settled*, *Mostly open*, *No settled reading*}, judged solely from how established bearing (*E*, in either direction) compares with what stays open (*O*), with *m* and *p* in view — never from the direction tally, engagement band, or claim stability. No fixed numeric cutoffs map θ to a yield. The coherence rules are three, plus the Case 3 rule, which comes first:

- the Case 3 rule: Case 3 (*m* = 0, *N* ≥ 1) forces *No settled reading*; outside Case 3, *No settled reading* applies only when missing inputs, unclassified items, or severe incoherence prevent a reading;

- when *O* = 0 and *m* ≥ 1, *Mostly settled* applies unless the rationale explains why very low engagement leaves the look unsettled;

- when *O* \> *E* (θ \> 0.50), *Mostly settled* is incoherent;

- when *E* clearly dominates *O* (for example, θ \< 0.25), *Mostly open* requires an explicit structural rationale (such as a single gating open question on which most kept secondaries depend).

The yield is never read from claim stability or direction, and a *Mostly settled* yield does not confirm the primary: not when its kept secondaries mostly push against it, not when strong support and strong objection both bear with nothing open, and not when the kept secondaries rest mostly on Shaky claims. The Toolkit’s Recap take says so whenever the shaky share is 0.50 of *E* or more, or when the bearing for and against is close (Toolkit, Yield).

**7. Extended forms (Toolkit, Extended Readings, Worksheets X1–X3).** Activated only when the Extended option is on; none enters any core score, total, setting-aside decision, or yield.

- *Topical clustering (Toolkit, Worksheet X1).* Each kept secondary carries a declared topical overlap *cᵢ* ∈ \[0, 1\] (topical connection with the other kept secondaries, independent of agreement). Defined for *m* ≥ 2 (undefined at *m* = 1, where no peer exists):

c̄ = (1/m) Σᵢ cᵢ (m ≥ 2)

- *Two-mode reading (Toolkit, Worksheet X2).* Each kept secondary carries a declared self-pointing share *σᵢ* ∈ \[0, 1\] (written σ*ᵢ* here to keep it apart from the candidate *sᵢ*). The traction-weighted linear mean gives the share of established bearing running through self-pointing, with *P*(other-pointing) = 1 − *P*(self-pointing):

P(self-pointing) = (Σᵢ tᵢ σᵢ) / (Σᵢ tᵢ)

Set-aside share ρ stays strictly outside the two-mode pair and receives no probability mass (*P*(self-pointing) + *P*(other-pointing) = 1 on *K*). Linear traction-weighted pooling keeps boundary values 0 and 1 admissible, avoids nonlinear log-odds blow-up near the boundaries, and is invariant under uniform duplication of kept secondaries.

- *Numerical adequacy figure (Toolkit, Worksheet X3).* An optional declared base figure *u*_(base) ∈ \[0, 1\] has one fixed reading: a shortfall figure, how far the listing falls short of adequacy for its stated purpose, so that a higher value means a greater shortfall. It is never the probability that *e* is false, that *L* fails, or a measure of unlisted items or the edge. It is stepped once by ρ and clamped within reporting bounds:

u ← clamp(u_base + β ρ, u_min, u_max), β \> 0, 0 ≤ u_min \< u_max ≤ 1

*Expressionalism Toolkit* (Worksheet X3) instantiates β = 0.05, *u*ₘᵢₙ = 0.25, and *u*ₘₐₓ = 0.90. Three boundary behaviors follow from the clamp and are disclosed openly: whenever *u*_(base) + βρ \< *u*ₘᵢₙ, the clamp raises the figure to *u*ₘᵢₙ, so a declared base below 0.25 is reported higher than declared; whenever *u*_(base) ≤ *u*ₘᵢₙ − β, even full setting aside (ρ = 1) cannot raise *u* above *u*ₘᵢₙ; and whenever *u*_(base) \> *u*ₘₐₓ, clamping lowers the declared base. Because ρ and *k* are always reported separately, none of these behaviors hides setting aside.

- *Declared readouts and Meaning.* Extended also permits nine declared \[0, 1\] readouts entering no calculation. Meaning is deliberately assigned no quantity or formula: *Yield ≠ meaning*.

### B.5 Justification of Formalization, Bounded Sensitivity, and Governance

**Licensed specialization and explicit declaration.** Every mathematical element in Section B is either an explicit specialization of the Framework’s analysis-side distinctions or a declared input with a stated domain and rationale. Formal parameters are *licensed*, not uniquely deduced: the presumptions constrain structural roles (primary as anchor, opposition as bearing, leftover excluded from totals and kept apart from open questions and the edge, two pointing modes outside ρ, return of responsibility at P8) without fixing unique decimal weights or cut-points.

**What calculation adds — and does not add.** Calculation is itself an expression and a judgment. Applying exact arithmetic to declared values does not convert subjective judgments into calibrated physical measurements or guarantee that two runners declare the same inputs. What it guarantees is narrower and testable: given the same recorded inputs, settings, and rules, every calculation and classification replays identically, and changing a single input produces an inspectable, reproducible consequence.

**Structural rationale for core design choices.**

- *Traction weighted above directness (wₜ \> wₐ):* Under default anchors, surviving the threshold filters out only non-bearing (0.00) items, not weakly bearing ones. Giving traction the larger weight prevents a list of closely on-topic yet trivial remarks from scoring as high engagement.

- *Set-aside share excluded from θ and CS:* Listing an irrelevant candidate is a fact about what came forward, not an unresolved question about the primary. Excluding set-aside items from *E*, *O*, and θ prevents trivia from lowering the combined score or distorting the yield.

- *Unclamped harmonic mean paired with shaky share:* An unweighted harmonic mean exposes any single collapsing premise or cluster of weak premises without saturating at an artificial clamp ceiling, while the traction-weighted shaky share by direction shows whether shakiness sits under major pillars or minor remarks.

- *Two-decimal declarations with exact computation and three-decimal display:* Coarse two-decimal declarations match band-anchored judgment without inviting false precision. They also leave no declarable traction strictly between 0 and 0.01, so at the default τ = 0.001 only a declared 0.00 can be set aside, and setting aside an item that bears requires raising τ openly. Exact rational and full-precision computation eliminates floating-point tie flips at thresholds and cut-points.

**Bounded-sensitivity test requirement.** Any continuous parameter of the operational model (such as the engagement weights *wₐ*, *wₜ*, the adequacy step β, or the adequacy bounds *u*ₘᵢₙ, *u*ₘₐₓ within \[0, 1\]) is subject to a bounded-sensitivity design requirement: a ±10–20% perturbation should produce no violation of structural invariants (range confinement to \[0, 1\], kept-set exclusivity, two-mode normalization, direction-neutrality) and no runaway divergence in computed outputs, apart from expected discrete steps where a moved threshold τ crosses a candidate’s traction or the kept count *m* drops to one or zero. Consistency and sensitivity behavior on constructed test inputs are documented in *Metrics Checks* (Volume Three).

**Governance under Presumption 8.** No weight, threshold, cut-point, clamp, or functional form is canonical. Any modification to a parameter or formula can be declared in Calculation Record (A) and treated as a new primary expression subject to examination under Presumptions 1–8.

### B.6 Extensions Outside the Core Method

Several mathematical extensions of this formal structure are kept in the project repository, outside the core method and untested on real inputs: the general hybrid form *H*(*x*) = clamp(μ(*x*) × *P*ₙₒᵣₘ(*x* \| *V*), 0, 1); linear and sigmoid fuzzy membership families μ(*x*); the two-outcome Bayesian computed-traction form *tᵢ* = μ(ω*ᵢ*) × *P*(*Bᵢ* \| *Vᵢ*), where ω*ᵢ* is the candidate’s membership input (not an open weight) (one admissible specialization satisfying T1–T4); vector-route soft feature distributions with Jensen–Shannon divergence for directness and topical overlap, pairwise divergence, and Kullback–Leibler directedness differential δ; chunk weights with Tsallis density ϕ; and chunk memberships. None enters any core look or default calculation.

### B.7 Master Inventory of Quantities

Every active quantity in a look is classified below by provenance, domain, status behavior, and its governing step in *Expressionalism Toolkit* (Volume Two, Part Two):

| **Quantity**                                                | **Provenance**           | **Domain**             | **Status and dependency notes**                                                                   | **Toolkit citation**                                |
|-------------------------------------------------------------|--------------------------|------------------------|---------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| Evaluated candidate set *S* (size *N*)                      | Declared                 | Finite set             | *N* = 0 halts at silence (Case 1); merges recorded                                                | Stage 1; Phase 1                                    |
| Bearing criterion *b*                                       | Declared                 | Text                   | Recorded before any direction                                                                     | Step 1.3                                            |
| Traction *tᵢ*                                            | Declared (core)          | \[0, 1\]               | Two decimals; *unavailable* yields unclassified (Case 4)                                          | Phase 2; W1                                         |
| Threshold τ                                                 | Declared setting         | \[0.0001, 0.01\]       | Fixed before declarations; default 0.001                                                          | W1                                                  |
| Kept set *K* (size *m*) and set-aside count *k*             | Computed                 | Integers ≥ 0           | *m* + *k* = *N* when no item is unclassified                                                      | W1                                                  |
| Set-aside share ρ                                           | Computed                 | \[0, 1\]               | Not reported in Case 1; *unavailable* in Case 4                                                   | W2                                                  |
| Directness *aᵢ*                                          | Declared                 | \[0, 1\]               | Declared when tᵢ \> 0; used for kept items only; independent of agreement                         | Phase 2; W3                                         |
| Direction *dᵢ*                                           | Declared                 | {for, against, both}   | Declared when tᵢ \> 0; only kept items enter the tally                                            | Phase 2; W7                                         |
| Kept-set means ā, t̄                                         | Computed                 | \[0, 1\]               | *Undefined* (nothing kept) if *m* = 0; otherwise *unavailable* if any input missing               | W3                                                  |
| Engagement score ES                                         | Computed                 | \[0, 1\]               | Convex mean (*wₜ* \> *wₐ*); direction-neutral; *undefined* (all items set aside) if *m* = 0 | W4                                                  |
| Open questions *Q_(L)* (size *p*) and open weights *oⱼ*  | Declared                 | (0, 1\] per item       | Excludes set-aside items and the edge                                                             | Step 3.4; W5                                        |
| Established total *E* and open total *O*                    | Computed                 | \[0, ∞)                | *E* = 0 in Case 3; *O* = 0 if *p* = 0; not splitting-invariant                                    | W5                                                  |
| Open share θ and established share 1 − θ                    | Computed                 | \[0, 1) and (0, 1\]    | Defined for *m* ≥ 1; *undefined* (nothing kept) in Case 3, whatever its other inputs              | W5                                                  |
| Combined score CS                                           | Computed                 | \[0, 1\]               | Geometric mean of ES and 1 − θ; *undefined* (nothing kept) in Case 3                              | W5                                                  |
| Required-claim stabilities Stab and reduced Stab*ᵢ*      | Declared / reduced       | \[0, 1\]               | Default reduction: min over required claims; Shaky if \< 0.50                                     | Phase 4; W6                                         |
| Overall claim stability S̄                                   | Computed                 | \[0, 1\]               | Harmonic mean; *unavailable* beats 0; never multiplies CS                                         | W6                                                  |
| Shaky share                                                 | Computed                 | Counts, sums, \[0, 1\] | Traction of kept items with Stab*ᵢ* \< 0.50, by direction and over *E*                         | W6                                                  |
| Direction tally                                             | Computed                 | Counts and sums        | Genuine 0s in Case 3; *unavailable* in Case 4                                                     | W7                                                  |
| Adequacy note                                               | Declared                 | Text                   | Written before threshold check; cites no set-aside item or edge                                   | Phase 2                                             |
| Yield                                                       | Declared                 | Four labels            | Read from *E* vs. *O* under coherence rules; forced in Case 3                                     | Phase 5; Yield                                      |
| Topical overlap *cᵢ* and clustering c̄ (Extended)         | Declared / computed      | \[0, 1\]               | Defined for *m* ≥ 2; *undefined* at *m* = 1; *not applicable* if Extended off                     | Extended; X1                                        |
| Self-pointing share σ*ᵢ* and two-mode reading (Extended) | Declared / computed      | \[0, 1\]               | Linear traction-weighted mean on *K*; ρ strictly outside                                          | Extended; X2                                        |
| Numerical adequacy figure *u* (Extended)                    | Declared base / computed | \[0, 1\] clamped       | Stepped once by βρ; applies in Case 3; *not applicable* if undeclared                             | Extended; X3                                        |
| Declared readouts (Extended)                                | Declared                 | \[0, 1\] (nine items)  | Enter no calculation; *not applicable* if Extended off                                            | Extended                                            |
| Meaning; the edge; transductive loss                        | No value                 | —                      | Marked as limits; deliberately never measured                                                     | Rules a Run Never Breaks; Step 1.1; Output Template |

### B.8 Standing Limits of Formalization

Four structural limits are registered openly within this model:

- **Bootstrap and origination asymmetry.** The apparatus presupposes an already-obtained primary expression and cannot derive the first expression or the first secondary without unexamined posits that violate Presumption 1.

- **Background web not modeled.** Section B represents one look *L* = ⟨*e*, *S*, *b*⟩, never the full web *R* an expression stands among; no look recovers everything that bears on *e*’s coming about.

- **Edge, transductive loss, and meaning unquantified.** No quantity in this model measures the edge, transductive loss, or meaning. ρ measures only the share of listed items set aside, θ measures only the ratio of listed open weight to listed total weight, and *u* (in Extended) is a declared adequacy diagnostic.

- **Direction-neutrality and list-granularity sensitivity.** Engagement score, combined score, and overall claim stability do not determine whether the primary holds up, and additive totals and the shares built from them (*E*, *O*, θ, direction tally, shaky share) depend on how finely a runner divides considerations and open questions.

Further empirical and measurement-theoretic limits — including the uncalibrated status of declared judgments, applying ratio arithmetic to band-anchored declarations, shared background priors across runners, and the fact that consistency checks verify deterministic arithmetic rather than truth or usefulness — are treated in full in *Open Problems* (Volume Two, Part Three).

## Closing

Section A gives the Framework’s presumptions a formal statement that keeps definitions, stipulations, door-tested claims, the three-premise edge theorem, and starting commitments strictly apart, and on the side of analysis keeps what holds of any look apart from this framework’s design choices and from operational conventions. Section B gives the Toolkit’s look-level procedure an abstract mathematical structure, status algebra, admissibility framework, and justification without claiming that formalization takes the place of judgment or proves the philosophy. Under Presumption 8, either section may be accepted for now, looked at again, used in part, or put down.

The next expression may form within the conditional space this formal model illuminates.
