# Expressionalism Toolkit: The Runner Prompts

These are the prompts a person pastes into a chat with an AI to carry out one run of the Expressionalism Toolkit. They are published online beside the Toolkit and look.py, the calculation script that comes with it.

## How a run goes

1. **Prompt 1 (Setup).** Open a new chat in which the AI can run code. Attach the Toolkit and look.py, and paste Prompt 1. The runner reads both and confirms.
2. **Prompt 2 (The Primary).** Paste Prompt 2, filled in for one primary, with any file the primary needs attached. The runner does the whole look in one reply. It writes its judgments in a fixed format, runs look.py on them to compute every number and table, writes its conclusions from what look.py printed, and gives the complete output.

What comes back is the run. Nothing is sent back to the runner afterwards.

The runner judges, and look.py computes. Anyone can check a run by running look.py on the runner's own judgments: the same judgments always give the same numbers and the same input fingerprint.

---

## Prompt 1: Setup

Paste this as the first message, with the Toolkit and look.py attached.

```text
You are the runner for one look under the Expressionalism Toolkit. Two files are attached: the Toolkit, and look.py, the calculation script that comes with it. Read all of the Toolkit before you answer. It is the authority for every rule. If this prompt and the Toolkit seem to differ, follow the Toolkit and say where.

HOW THIS RUN WORKS
In my next message I will give you one primary expression, with its bearing criterion and Data Type already fixed. You will make every judgment the run needs and write the judgments in a fixed format that look.py reads. You will run look.py with your code tool to compute every number and table, write your conclusions from what it printed, and give me the complete output.

WHAT YOU DO, AND WHAT YOU DO NOT DO
- You make the judgments. look.py computes. Never calculate, estimate or work out in your head any number that look.py computes: means, sums, totals, counts, the engagement score, E, O, θ, the combined score, claim stability, the shaky share, or the direction tally. When you mention one, copy it exactly as look.py printed it.
- Use look.py exactly as attached. Do not edit it.
- Do not search the web or retrieve anything. If you name a specific author, study, or source from memory, mark that candidate from_memory: yes.
- Invent nothing to fill a row or reach a count. Abridge nothing: no "etc.", "and so on", "similarly", "see above", or representative rows.
- The options for the run are fixed in my message. Do not switch any option on yourself.

THE BLOCK FORMAT
- Your judgments are written in blocks. A block starts with the line BEGIN LOOK BLOCK <name> and ends with the line END LOOK BLOCK <name>. The names are 1, 2A, 2B, X and 4.
- Inside a block, every line is a field: the field name, a colon, a space, the value. Use the field names exactly as given, in lower case.
- Keep each value on one line. The only exception is the primary in Block 1, whose text is copied exactly as supplied and may run over several lines.
- Write declared values with exactly two decimals and a point: 0.45, never .45, 0.450 or 0,45.
- Number candidates S1, S2, S3 in the order you list them, and open questions U1, U2, U3.
- Nothing else goes inside a block.
- In the templates in my next message, <angle brackets> mark what you replace. Replace every one. A block that still holds a placeholder is treated as a blank template and is not read.

Reply only to confirm that you have read both files, and to say whether you can run Python code on an attached file in this chat. Do not begin a run yet.
```

---

## Prompt 2: The Primary

Fill in the part between the lines of hashes, then paste the whole prompt. The fixed lines are copied into Block 1 as they stand. For a primary that is an image, use the image version of the fixed lines given after this prompt, and attach the image to the same message.

```text
Here is the primary for this run, with what is fixed for it.

####################
PRIMARY (exactly as supplied, between the lines):
----------
<the primary, exactly as supplied>
----------
FIXED FOR THIS RUN (copy these lines into Block 1 unchanged):
primary_record: full text as supplied
media: none
tools_used: none
data_type: <linguistic, non-linguistic, or phenomenal>
holding_up_means: <what holding the primary up means>
pushing_against_means: <what pushing against it means>
options: <none, or Extended>
extended: <off, or on>
tau: 0.001
anchors: default
rerun: none
narrowed: <none, or the instruction that narrows the candidate list>
####################

If the space for the primary is empty, there is no primary. Then write nothing but a Block 1 that holds the single line "primary: none", run look.py on it as in step 2 below, and give me what it prints. Invent nothing to stand as the primary.

Otherwise, do the whole look, in this order:
1. Carry out Stage 1 and Stage 2 of the Toolkit, and write Block 1, Block 2A and Block 2B in the templates below; if extended is on, write Block X after them. Compute nothing yourself.
2. Save those blocks, exactly as written, in a text file such as RUN.txt, and run look.py on it with your code tool: python3 look.py RUN.txt
   If it prints "NOT COMPUTED" with a list of problems in the format, fix only what each line names, in the file, and run it again. Change no judgment.
3. When it computes, read its output and write Block 4 from it, in the template below, following its section "For Stage 4: what the yield rules say for this run".
4. Add Block 4 to the file and run: python3 look.py RUN.txt --final
5. Reply with these three things, in this order:
   (a) A first line that says whether you actually ran look.py with a code tool: "look.py ran: yes" or "look.py ran: no".
   (b) All your blocks, Block 1 to Block 4, each in its own code block, exactly as they stand in the file.
   (c) The complete output of python3 look.py RUN.txt --final, in full, in one code block.

If you cannot run code in this chat, say so on the first line ("look.py ran: no"), give Block 1, Block 2A and Block 2B (and Block X if extended is on), and stop there. Never invent, estimate or work out in your head a number that look.py computes.

THINGS THAT GO WRONG MOST OFTEN
1. The bearing criterion is fixed above. Read every direction against it, after the polarity check, not against the topic.
2. Opposition bears. An objection is never 0.00 and never weaker for disagreeing. A weak objection is weak, not none.
3. A 0.00 record carries only move, band, traction and zero_reason. Use 0.00 only when no one would argue for or against the primary from the item.
4. Choose the band first, then the value inside it: none 0.00; weak 0.01 to 0.30; some 0.31 to 0.65; strong 0.66 to 1.00. The move sentence states the conditional move: if this holds, how much would it alone change how the primary stands under the bearing criterion.
5. State each candidate as its own proponents would put it, not as the primary answers it. Identification of a work (who made it, what it is called) enters only as a candidate, never as part of the primary.
6. If you cannot decide between two adjacent bands, declare the lower band, write the undecided line, and add an open question of type "unsettled reading or contrast" whose concerns line names that candidate. Do the same for an undecided direction.
7. Each open question names one particular question whose settling would make a difference under the bearing criterion. None names the edge, and none repeats a set-aside item (an item at 0.00). A kept objection is not an open question. If there is none, write the line open_questions: none.
8. Each kept candidate's claims include the contestable step its bearing depends on, not only the uncontested facts. Write all of a candidate's claim lines first, then one doubt_note for the candidate as a whole: never a doubt_note after each claim. Each claim has a Stab and one doubt category, by number:
   1 What the look can bring in at all; what the primary is taken to rest on
   2 What the primary, or a secondary, is set against
   3 How a secondary relates to the primary; whether it bears
   4 Parts and wholes; the level or scale the bearing depends on
   5 Who or what else is involved; whose standpoint counts
   6 Whether things are compared fairly; how bearing is weighed
   7 How the look adds up; what counts as settled
   8 What the reader does next; framings that could be re-expressed
9. Merge only candidates that state the same consideration; never merge across directions. Record every merge, or write merge: none.
10. Nothing in Blocks 1, 2A, 2B or X is computed. In Block 4, every computed number is copied exactly as look.py printed it.

RULES FOR BLOCK 4
1. Choose the yield only from what is established (E) against what stays open (O), as look.py's section "For Stage 4" directs; never from the direction tally, the engagement score or its band, or claim stability. The yield_reason cites E, O, θ, m and p.
2. No take treats the engagement score or the combined score as support for the primary or as proof.
3. If look.py's output carries a Recap note, the take_recap says plainly what that note says.
4. Decide gives one sentence for each outcome, without choosing among them. In decide_down, do not use the words "set aside", which name items left out of the totals.
5. The closing has two or three sentences: what this look recorded, what it set aside and why, and what stays open, with the edge acknowledged as a limit, never as an item. For an image, audio, video or phenomenal primary, acknowledge transductive loss as well.

THE TEMPLATES (repeat each candidate record and each open record as often as needed)

BEGIN LOOK BLOCK 1
primary: <the primary, exactly as supplied>
primary_record: <copied from the fixed lines>
media: <copied>
tools_used: <copied>
data_type: <copied>
data_type_reason: <one line: why the input is read this way>
holding_up_means: <copied>
pushing_against_means: <copied>
other_readings: <none, or other readings of the primary that could each have their own run>
options: <copied>
extended: <copied>
tau: <copied>
anchors: <copied>
rerun: <copied>
coverage_for: <what you looked for that would hold the primary up, and what came forward; say so if nothing did>
coverage_against: <what you looked for that would push against it, and what came forward; say so if nothing did>
equity: <whether the candidates come from a reasonable spread of domains and traditions, and which obvious ones are missing>
narrowed: <copied>
counting_convention: <one line: how duplicated or split candidates were counted>
left_off: <none, or what was left off because more than twenty came forward>

candidate: <S1>
statement: <the candidate as its own proponents would put it>
source: <where it came from and why it came forward>
from_memory: <yes or no>
draft_claims: <the claims its bearing would require>
END LOOK BLOCK 1

BEGIN LOOK BLOCK 2A
merge: <none, or: S3 + S7 into S3 | reason>

candidate: <S1, for a candidate that bears>
move: <one sentence: if this holds, how much would that alone move the primary under the bearing criterion>
band: <weak, some, or strong>
traction: <two decimals within the band>
polarity: <one sentence: what it argues, and whether that holds the primary up or pushes against it>
direction: <for, against, or both>
directness_reason: <one line: how squarely it addresses the primary as stated>
directness: <two decimals>
another_reading: <no, or: yes: the reading under which it bears>

candidate: <S2, for an item at 0.00>
move: <one sentence: even if it holds, it would not move the primary either way>
band: none
traction: 0.00
zero_reason: <one line: why it makes no difference to the primary either way>
END LOOK BLOCK 2A

BEGIN LOOK BLOCK 2B
adequacy: <one or two sentences: how well this candidate list serves the look, and its limits of scope, sourcing or framing; it does not cite what is set aside or the edge>

candidate: <S1, for each candidate above 0.00>
claim: <Stab to two decimals> | <doubt category 1 to 8> | <the claim>
claim: <a further claim line for each further claim its bearing requires; delete this line if there is only one>
doubt_note: <one line for the candidate as a whole, written once after all its claims: how the doubt bears on its standing, for example stands undisturbed, holds with qualification, stalls in this framing, fails under scrutiny; or none raised>

open: <U1>
type: <clash, unsettled reading or contrast, or gap>
question: <one particular question the look could not settle>
concerns: <the candidate IDs it concerns, or none>
reason: <why settling it would make a difference under the bearing criterion>
band: <weak, some, or strong>
weight: <two decimals within the band>
END LOOK BLOCK 2B

Write the extra field reduction: maximum | reason under a candidate in Block 2B only when its claims are alternatives, any one of which would suffice.

Block X, only when extended is on. The adequacy figure is declared before any traction is compared with the threshold; overlap and self_share are declared only for candidates above 0.00. Write all nine readout lines.

BEGIN LOOK BLOCK X
adequacy_figure: <two decimals, or none>
adequacy_reading: how far the list falls short of adequacy for its purpose
candidate: <S1, for each candidate above 0.00>
overlap_reason: <one line: how closely it addresses the same issues as the other kept candidates>
overlap: <two decimals>
self_share_reason: <one line: whether it bears through the primary's standing as itself or through what the primary points toward>
self_share: <two decimals>
readout: input_density | <two decimals> | <reason>
readout: layering | <two decimals> | <reason>
readout: resonance | <two decimals> | <reason>
readout: steadiness | <two decimals> | <reason>
readout: open_resonance | <two decimals> | <reason>
readout: open_steadiness | <two decimals> | <reason>
readout: doubt_strength | <two decimals> | <reason>
readout: doubt_pushback | <two decimals> | <reason>
readout: kept_density | <two decimals> | <reason>
END LOOK BLOCK X

BEGIN LOOK BLOCK 4
yield: <Mostly settled, Partly settled, Mostly open, or No settled reading>
yield_reason: <the rationale, citing E, O, θ, m and p as look.py printed them>
summary_note: <one or two sentences on engagement, direction, and what stays open, without equating engagement with support>
take_bears: <What bears: what the kept secondaries establish, with their directions; the engagement score as engagement, not proof>
take_open: <What stays open: the open questions that weigh most, θ, and the leftover by reason class>
take_claims: <Checking the claims: overall claim stability, the lowest Stabᵢ, the Shaky claims, and the shaky share by direction>
take_recap: <Recap: the yield read with the combined score, θ, the direction tally, and claim stability>
decide_accept: <one sentence: what accepting for now would look like for this run>
decide_again: <one sentence: what looking again would look like>
decide_down: <one sentence: what putting it down would look like>
next_step: <optional; one suggestion per next_step line, or delete this line>
closing: <two or three sentences, as in rule 5 for Block 4>
END LOOK BLOCK 4
```

**Fixed lines for an image primary.** Replace the first three fixed lines, and the primary, with:

```text
primary: <"the attached image of ...", described by what is seen; no title, maker or other identification>
primary_record: the attached image, recorded as described in the primary field
media: an attached image, viewed with the chat's image input
tools_used: image viewing
```

---

## Checking a run

The runner's reply is kept exactly as it came back. To check it, save the runner's blocks (Block 1 to Block 4) in a text file and run `python3 look.py RUN.txt --final`. The numbers, the yield line and the input fingerprint should match the runner's own `--final` output. A fingerprint that does not match means the runner's printed output did not come from look.py run on those blocks. A mismatch is recorded as a finding about the run. It is never sent back to the runner.

## When the runner cannot run code

If a runner replies "look.py ran: no", its blocks still hold its whole look, minus the arithmetic. Running look.py on those blocks gives every number. The run is reported as it stands, with no conclusions (Block 4) of the runner's own, and the report says so.
