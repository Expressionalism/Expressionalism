# How to Read Toolkit Outputs

*A guide to the full output of one run of the Expressionalism Toolkit*

## What This Guide Covers

A run of *Expressionalism Toolkit* carries out one look at one expression and writes it out in a fixed layout. The layout is the same for every run: a person working by hand, an AI following the Runner Prompts, and the calculation script look.py all produce the same sections in the same order. This guide walks through that layout section by section and says what each part tells you and what it does not.

The examples use the Toolkit's worked example: the primary *The bridge on Mill Road is safe to cross*, with five candidates and two open questions. *Expressionalism Toolkit* is the authority for every rule, formula, and default value; where this guide and the Toolkit seem to differ, the Toolkit governs.

If you want a short report in plain words rather than a full output, use the Simple Prompt Set instead. Its report is a summary drawn from a run, not an output in this layout.

## Six Things to Keep in Mind

1. **The scores measure engagement, not truth.** A strong objection that addresses the primary squarely raises the engagement score exactly as much as a strong support does. A high score means the look found strong, direct bearing, in either direction. It does not mean the primary holds up.
2. **Read the direction tally beside every score.** The tally shows how much of the bearing holds the primary up and how much pushes against it. Every score is direction-neutral; the tally is where direction shows.
3. **The yield compares what was established with what stayed open.** *Mostly settled* means the look left little open, not that the question is decided. "Established" means what the kept secondaries would establish if they hold; whether they hold is what Checking the Claims reports.
4. **Read the weakest claim before the average.** Overall claim stability is an average that every kept secondary counts in equally. When a claim's stability is below 0.20, or a kept secondary bears only weakly, read the lowest stability, the Shaky count, and the shaky share first.
5. **Leftover, open questions, and the edge are three different things.** Leftover is an item judged to make no difference. An open question is a particular question the look could not settle. The edge is the limit of every look, acknowledged in the Closing and never listed or weighed.
6. **Every number is a judgment or is computed from judgments.** The runner declares each input with a reason; the arithmetic only makes those judgments checkable and repeatable. Another runner may declare differently. The Toolkit recommends three or more runs of a primary.

## The Sections, in Order

### Header

The Header says what was looked at and under what settings.

- **Primary.** The expression as supplied, or an exact statement of its claims. For an image, audio, or video, the Header says whether the content was actually viewed or heard with a tool.
- **Bearing criterion.** What holding the primary up and pushing against it mean in this run. Every direction in the run is read against this line, so read it first. A different criterion is a different look.
- **Data Type.** Whether the input is read as linguistic, non-linguistic, or phenomenal.
- **Settings.** The options in force, whether Extended is on, the traction anchors, the threshold τ (default 0.001), and the computation method. A run worked out by hand carries the label "hand-worked; unverified until independently recomputed".

### Run Record

The Run Record gives the counts and the decisions behind the list.

- **N, m, k, p.** N is the number of candidates evaluated, m the number kept, k the number set aside, and p the number of open questions. Mill Road: N 5, m 4, k 1, p 2.
- **ρ, the set-aside share.** k divided by N (Mill Road 0.200). It describes the listing, not the primary, and enters no score. A ρ of 0 is a normal result.
- **Merges and counting convention.** How duplicated or split candidates were counted. These matter because the totals change when one consideration is split into several rows.
- **Coverage answer and equity check.** Whether the runner looked both for support and for objections, which fields and traditions the list draws on, and which obvious ones are missing.
- **Adequacy note.** One or two sentences on how well the list serves the look, and its limits. Mill Road: no engineering report was available, so the list is thin on structure.

### Summary

The Summary gathers the figures. It opens with the yield line:

> Partly settled — established: for 1.25, against 0.63; open 0.85 (θ 0.311; m 4, p 2).

Read it from left to right:

- **Partly settled** is the yield, one of four: Mostly settled, Partly settled, Mostly open, No settled reading.
- **established: for 1.25, against 0.63** is the total traction of the kept secondaries in each direction. Together they make E, the established total (1.88).
- **open 0.85** is O, the total weight of the open questions.
- **θ 0.311** is the open share, O divided by E + O: about a third of the look's weight is open.
- **m 4, p 2** are the counts behind those totals.

A rationale follows, citing E, O, θ, m, and p. It may say that a neighboring yield could also be argued; Mill Road's says a runner could reasonably declare Mostly settled instead. The yield is never read from the split between for and against, from the engagement score, or from claim stability.

The other figures:

- **Engagement score (ES).** How strongly and how directly the kept secondaries engage the primary, for or against: 0.40 times mean directness (ā) plus 0.60 times mean traction (t̄). It is always shown with both means, so you can see whether the bearing itself is strong. Mill Road: 0.542, moderate. The bands are provisional: 0.75 and above high, 0.50 moderate, 0.25 low, below 0.25 no band.
- **Combined score (CS).** The square root of ES times the established share (1 − θ). It lies between the two and is not the yield. It has no bands of its own. With nothing open, it equals the square root of ES, so it comes out higher than ES unless ES is 1. Mill Road: 0.611.
- **Overall claim stability (S̄).** The harmonic mean of each kept secondary's lowest claim stability. It drops sharply with any low value. It is shown with the lowest stability, the Shaky count, and the shaky share, and it never multiplies or discounts the combined score. Mill Road: 0.577; lowest 0.40 (S4); one Shaky claim.
- **Shaky share.** How much of E rests on kept secondaries whose stability is below 0.50, by direction and in total. Mill Road: 0.08, all against, which is 0.043 of E. Little of what was established rests on doubtful ground.
- **Direction tally.** The count and summed traction for, against, and both. Mill Road: for 2 (1.25), against 2 (0.63), both 0. A tally is not a weighing: one decisive objection can matter more than several supports.
- **Declared 0.00.** Each item judged to make no difference, with its reason, or "none".
- **Reading note and Recap note.** A reading note appears when a claim is below 0.20 or a kept secondary bears weakly; it tells you to read the lowest stability, the Shaky count, and the shaky share ahead of S̄. A Recap note appears when the for and against sums are close (both above 0, and the smaller at least three-quarters of the larger) or when the shaky share is 0.50 of E or more. Either means that even a settled yield does not confirm the primary. Mill Road raises neither: 0.63 is well under three-quarters of 1.25, and 0.043 is well under 0.50.

### What Bears on It

Every kept secondary: its statement as its own proponents would put it, a sourcing note, its direction, traction, directness, and the reasons for each.

- **Traction** answers one question: if this secondary holds, how much would that alone change how the primary stands under the bearing criterion? Bands: weak 0.01 to 0.30, some 0.31 to 0.65, strong 0.66 to 1.00. It is not how likely the secondary is to hold.
- **Directness** is how squarely the secondary addresses the primary as stated, not whether it agrees.
- **"From memory, unretrieved"** marks a source the runner named without looking it up.
- **"Bears under another reading"** marks a secondary that bears only if the primary is read differently. It keeps its direction, takes low traction, and that reading is named in Next Steps.

In Mill Road, the online comment (S4) is kept at 0.08: weak, unsupported, but someone would argue from it, so it bears.

### Set Aside

Every item set aside, with its recorded traction, reason class, and reason, or "Nothing set aside (ρ = 0); no leftover is required."

- **Leftover** is a declared 0.00: the runner's judgment that the item makes no difference either way. Mill Road's paint color (S5) is leftover.
- **Below threshold** appears only when a run raises τ, and the reason says that the setting, not a judgment, set the item aside.

An item is never set aside for disagreeing with the primary. Set-aside items enter no score or total.

### What Stays Open

Every open question, with its type, open weight, reason, and the secondaries it concerns, or "No open questions listed."

- **Clash:** two kept secondaries that cannot both hold, where the look could not settle which does.
- **Unsettled reading or contrast:** a reading or contrast the look could not settle, including a runner's undecided choice between two bands.
- **Gap:** something that would make a difference but that the look could not supply.

Open weight uses the traction bands and answers the same kind of question: if this were settled one way or the other, how much would it change how the primary stands? Mill Road: whether the rust is structural (0.50), and the bridge's rated load (0.35). An objection is never an open question; it bears and is weighed with the kept secondaries.

### Checking the Claims

Every claim each kept secondary's bearing requires, with its doubt category, its stability (Stab), whether it is Shaky, and a note on how the doubt bears.

- **Stab** asks how well the claim would stand up to informed scrutiny: 0.80 to 1.00 well established; 0.50 to 0.79 defensible but contested; 0.20 to 0.49 doubtful; 0.00 to 0.19 very doubtful. Below 0.50 is Shaky; 0.50 itself is not.
- **The claims include the contestable step,** for example that an inspection was competent, not only that it took place. A list of uncontested facts alone would overstate stability.
- **The notes** say whether the secondary stands undisturbed, holds with qualification, stalls in this framing, or fails under scrutiny.
- **Each secondary's Stabᵢ** is the lowest of its claims, unless the run declares that its claims are alternatives.

### Calculation Record

The record anyone can use to replay the run.

- **(A) Settings:** τ, the anchors, the claim-reduction rule, the counting convention, the options, the computation method, and the display rounding.
- **(B) Inputs:** every declared value at full precision, including values for set-aside items, marked "not used: set aside".
- **(C) Worksheet:** each step from W1 to W8 with its value or status. W8 recomputes the main figures from the raw inputs and shows them beside the reported ones; a disagreement is corrected everywhere and recorded.

A run computed with look.py also prints an input fingerprint. Running look.py on the same blocks gives the same numbers and the same fingerprint, so a reader can check a run without asking the runner.

### Extended Diagnostics

These appear only when the Extended option is on, and none of them enters a score, a total, the yield, or any setting-aside decision.

- **Topical clustering:** how closely the kept secondaries address the same issues as one another.
- **The two-mode reading:** how much of the established bearing runs through the primary's standing as itself rather than through what it points toward.
- **The numerical adequacy figure:** a shortfall figure. Higher means the list falls further short of adequacy for its purpose; it is not the probability that the primary is false.
- **Nine declared readouts and a flow diagram.**

With Extended off, each of these reads "not applicable (Extended off)".

### The Four Takes

The runner's reading of the record, in four short passages:

- **What bears:** what the kept secondaries establish, with their directions.
- **What stays open:** the open questions that weigh most, θ, and the leftover.
- **Checking the claims:** stability, the weakest claims, and the shaky share.
- **Recap:** the yield read with the combined score, θ, the tally, and claim stability.

No take may treat a high score as confirmation. If the Summary carries a Recap note, the Recap must say it plainly.

### Decide

"Yield ≠ meaning; what comes next is yours." One sentence each on what accepting for now, looking again, and putting it down would mean for this run. None is ranked above the others, and the run does not choose.

### Next Steps

Optional suggestions, such as a rerun of the same primary, and any other reading of the primary the run named as a candidate for its own run.

### Run Checklist

This appears only when the Run Checklist option is on: each rule of the run marked done or not done.

### Closing

Two or three sentences: what the look recorded, what it set aside and why, and what stays open, with the edge acknowledged as a limit. For an image, audio, video, or phenomenal primary, the Closing also acknowledges transductive loss: what putting the encounter into words leaves out.

## Statuses in Place of Numbers

Where a figure has no value, the output prints its status instead, never a 0. A printed 0 is always a genuine zero.

- **unavailable:** an input it needs is missing, or it was not actually calculated ("unavailable (not calculated)").
- **undefined:** its inputs are present but give no value, or the case is outside its domain, such as an average over nothing. When every item is set aside, most figures read "undefined (nothing kept)" and the engagement score reads "undefined (all items set aside)".
- **not applicable:** the figure does not apply to this run, such as an Extended reading with Extended off.

## Three Special Outputs

- **A halt note.** If no primary was supplied, the run prints only "No primary expression supplied". If a primary was supplied but no candidate came forward, the run halts at silence and prints only a note naming the primary. No scores are reported, because none exist.
- **Everything set aside.** If every evaluated item was set aside, the run still prints in full: ρ is 1, E and the tally are 0, the open questions and O are still reported, and the yield is No settled reading.
- **Light Output.** With the Light Output option on, the tables are given as prose. Every item, figure, status, and the Calculation Record are still there.

## Comparing Runs

- **Compare like with like.** Runs compared as reruns keep the same primary and the same bearing criterion. A run under a different criterion is a different look.
- **Compare bands, directions, and yields first,** then which secondaries and open questions recur.
- **Small differences in value are expected.** Values in adjacent bands count as near-agreement when each lies within 0.03 of the cut-point between them: 0.28 and 0.33 are in near-agreement; 0.26 and 0.33 are not. A 0.00 is never in near-agreement with a positive value.
- **Keep m and p in view.** The engagement score is an average while E and O are sums, so a run with more rows can show larger totals without adding evidence.
- **Read disagreement as information.** A recurring disagreement about a secondary's band or direction can become an open question in a later run.

## A Short Reference

| Figure | What it says | What it does not say |
|---|---|---|
| ρ, set-aside share | The share of listed items judged to make no difference | Anything about the primary |
| ES, engagement score | How strongly and directly the kept secondaries engage the primary, either way | Whether the primary holds up |
| E, established total | The bearing the kept secondaries would have if they hold, either way | Whether they hold |
| O, open total | The weight of what the look could not settle | The edge, or what was never listed |
| θ, open share | How much of the look's weight is open | A yield by itself |
| CS, combined score | Engagement balanced with the established share | The yield, or support |
| S̄, overall claim stability | How well the required claims stand up, on average | Which claim is weakest (read the lowest Stabᵢ) |
| Shaky share | How much of E rests on doubtful claims, and on which side | A verdict on either side |
| Direction tally | How much bearing runs for, against, and both | A weighing of evidence |
| Yield | How the look came out: established against open | Whether the primary is true |

The next expression may form within the conditional space this guide illuminates.
