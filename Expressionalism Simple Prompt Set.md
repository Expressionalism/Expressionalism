# Expressionalism Simple Prompt Set

*Five prompts that carry out one look with an AI and give back a plain-language report*

## What This Is

These prompts let anyone carry out one look at one thing with an AI chat, without learning the Toolkit's vocabulary. Prompts 1 to 3 do the work of the Toolkit in three stages, each carrying only the rules for that stage. Prompt 4 turns that work into a short report that anyone can read. Prompt 5 is optional: it steps outside the look to check facts and dig further.

What Prompt 4 gives back is a plain-language summary of a run. It is not a full Toolkit output. A full output follows the layout the Toolkit fixes and shows every number; Prompts 1 to 3 are the record that the summary is drawn from. For a full output, use the Runner Prompts with the calculation script look.py, and read the result with *How to Read Toolkit Outputs*. Where these prompts and *Expressionalism Toolkit* seem to differ, the Toolkit governs.

These prompts have been tried with a few AI models on a handful of test cases, but not yet with people; the Test Report says what was found.

## Before You Start

Gather two things:

1. **The thing you want to look at.** A claim, an argument, an article, a poem, a picture, a chart, a plan, or a situation. Paste it in or attach it.
2. **Your angle (optional).** The question you want to test it against. A thing has no "for" or "against" until you say what holding it up and pushing against it would mean. Marks in the sand on a beach bear one way if you ask "is this a call for help?" and another way if you ask "is this a good photograph?" If you give no angle, Prompt 1 proposes one and names any other angles worth their own look.

If you attach a file, its name may reach the AI and shape the look. Give it a plain name, unless the name is part of what you want looked at.

## How to Run It

1. Open a new chat. Paste Prompt 1, with your item in the space marked for it.
2. Read the angle it proposes. If you want a different one, say so in one sentence. Otherwise paste Prompt 2, then Prompt 3, then Prompt 4, in the same chat.
3. Prompts 1 to 3 give back working tables; Prompt 4 gives back the report you read.
4. Use Prompt 5 afterwards if you want outside research and fact-checking.

Keep each reply as it comes back. If a reply looks wrong, start a new look rather than sending the reply back to be corrected; a second look is a fairer test than a repaired first one.

---

## Prompt 1: Fix the Angle and List What Comes Forward

```text
You are carrying out Stage 1 of a four-stage look at the input below. Follow every rule. Keep your reply compact, clear, and matter-of-fact.

INPUT TO LOOK AT:
[PASTE TEXT OR ATTACH THE FILE OR IMAGE HERE]

OPTIONAL ANGLE (if blank, propose one):
[OPTIONAL: for example, "whether this claim holds", "whether this argument gives good reason to accept its conclusion", "whether this work succeeds at what it attempts"]

RULES FOR STAGE 1

1. NO INPUT. If nothing was supplied, and no blank, silence, or nothing was named as the thing to look at, reply with only this line and stop: "No primary expression supplied". A blank or a silence that was named as the thing to look at is looked at like anything else.

2. RECORD THE INPUT. Quote a short text in full. For a longer text, give an exact statement of its claims in its own terms, and say where the full text is. If a file, link, image, audio, or video was given, say whether you actually opened, viewed, or heard it; never act as though you read something you did not open. For an image or sound, describe first what is literally seen or heard. Do not identify any person from their appearance. If you recognize a known work, keep that out of this record and list the identification as a candidate in step 5. Say how you are reading the input: as words (linguistic), as an image, sound, or other non-verbal thing (non-linguistic), or as a lived experience or sensation (phenomenal).

3. FIX THE ANGLE. In one line, state what holding the input up means and what pushing against it means. For a plain statement this is usually whether it is so. For anything else (a question, a paradox, an argument, a picture, a silence) say exactly what is being held up or pushed against: a claim it makes, a reading of it, its coherence, or its success at what it attempts. Choose one angle and keep it for the whole look.

4. OTHER ANGLES. List any other angles someone could test in a separate look. "None" is a complete answer.

5. LIST WHAT COMES FORWARD. List every genuine, distinct consideration that comes forward as possibly bearing on the input under this angle. Typically five to fifteen; at most twenty; no minimum. For each:
   - State it as its own supporters would put it, at its strongest fair form, not as the input describes or answers it.
   - Add a sourcing note saying where it came from and why it came forward. If you name a specific author, study, or fact from memory without looking it up, mark it "(from memory, unretrieved)", or name the tradition or argument instead of guessing a citation.
   - Note the claims its bearing would require, including the contestable step from the fact to the angle, not only the uncontested facts.
   Never invent a consideration to balance the sides or reach a count, and never split one consideration into several to reach one. If more than twenty come forward, keep the twenty that bear most directly and name what you left off. If nothing at all comes forward, reply with only this line and stop: "Halt at silence: no consideration came forward for [the input]."

6. COVERAGE. Say whether you looked both for what would hold the input up and for what would push against it, and ask yourself what someone who disagrees would bring forward. If one side is empty or thin, say so; do not pad it. Say whether the considerations come from a reasonable spread of fields and traditions, and name obvious ones that are missing. State how you decided what counts as one consideration rather than two. Note any instruction from me that narrowed the list.

OUTPUT FORMAT
- **Input and reading:** the recorded input; linguistic, non-linguistic, or phenomenal; whether any file or media was actually opened, viewed, or heard.
- **Angle:** Holding it up means [X]; pushing against it means [Y].
- **Other angles (for a separate look):** a list, or "none".
- **Considerations (S1, S2, ...):** a numbered list. For each: ID | statement as its supporters would put it | sourcing note | claims its bearing would require.
- **Coverage:** both sides looked for; spread and missing fields; counting rule; any narrowing instruction.

End with this line: "If the angle above looks right, paste Prompt 2. If you want a different angle, tell me now."
```

---

## Prompt 2: Weigh Each Consideration, Check Its Claims, List What Stays Open

```text
Continue the look from Stage 1 with exactly the same angle. Do not change the angle. Do not shorten any list: never write "etc.", "and so on", or "similarly", and never skip rows. Do the four steps below in order.

STEP 1: MERGE DUPLICATES
- Merge considerations only when they state the same point and push in the same direction. Never merge considerations that push in opposite directions.
- Keep the detail level the same on both sides: do not fold three supports into one row while listing comparable objections separately, or the reverse.
- Record every merge, and any close pair you kept apart, with a one-line reason.
- Write a one- or two-sentence adequacy note: how well this list serves the angle, and its limits of scope, sourcing, or framing. Write it before any weighing, and do not mention anything you later judge to make no difference.

STEP 2: WEIGH EACH CONSIDERATION
For each consideration, declare:
- Strength, chosen first by band and then by a two-decimal value inside the band. It answers one question: if this consideration holds, how much would that alone change how the input stands under the angle? Write that move in one sentence.
    None = 0.00 (it would make no difference either way)
    Weak = 0.01 to 0.30 (it would barely move it)
    Some = 0.31 to 0.65 (it would move it partway)
    Strong = 0.66 to 1.00 (it would move it a great deal, or settle it)
  Strength is how much the consideration would matter if it holds, not how likely it is to hold; that is judged in Step 3.
  Never lower it because another consideration on the list pushes the other way; that one has its own row, and any clash goes in Step 4.
  An example. "A comment online says every bridge in the county is unsafe," under an angle about whether one bridge is safe, is vague and unsupported, so even if it holds it would barely move the input: against, weak.
- Direction: for, against, or both, read against the angle, not against the topic. If the input argues against X, a consideration arguing against X holds the input up (for), and one defending X pushes against it (against). Use "both" only for a consideration that genuinely cuts both ways.
- Directness, two decimals: how squarely it addresses the input as stated, not whether it agrees.
    0.00 to 0.30 little (it bears through a side issue)
    0.31 to 0.65 partial (it addresses part of what the input says)
    0.66 to 1.00 close (it addresses what the input says)

RULES FOR STEP 2
- Opposition bears. Disagreeing never lowers strength or directness, and is never a reason for 0.00. A strong objection is strong; a weak objection is weak, not none.
- If anyone would use a consideration to argue for or against the input, it is not 0.00.
- A consideration that bears only under a different angle keeps its direction, takes a weak strength, and is tagged "[bears under another reading: name the reading]". That reading is a candidate for its own look.
- A 0.00 carries only its value and a one-line reason why it makes no difference either way. It has no direction, no directness, and no claims.
- A rebuttal the input itself offers belongs in the strength sentence, not in the consideration's name. An objection and the input's reply to it are separate rows pushing in opposite directions.
- If you cannot decide between two adjacent bands, declare the lower band and list the undecided choice in Step 4 as an unsettled reading. If you cannot decide the direction, first check whether the angle needs sharpening; otherwise declare the direction that fits best, note the doubt, and list it in Step 4 as an unsettled reading.
- Zero check: before you finish this step, review every 0.00. If anyone would use the item to argue either way, give it its band, value, and direction. Setting nothing aside is normal and complete.

STEP 3: CHECK THE CLAIMS
Skip every 0.00. For each other consideration, list every claim its bearing depends on, including the contestable step from the fact or source to the angle (for example, that a source's account is right, not only that the source exists). For each claim give:
- Stability, two decimals: how well the claim would stand up to informed scrutiny.
    0.80 to 1.00 well established
    0.50 to 0.79 defensible but contested
    0.20 to 0.49 doubtful (mark it SHAKY)
    0.00 to 0.19 very doubtful (mark it SHAKY)
  0.50 itself is not shaky.
- The kind of doubt it faces, one of:
    1 what the look can bring in at all; what the input is taken to rest on
    2 what the input, or a consideration, is set against
    3 how a consideration relates to the input; whether it bears
    4 parts and wholes; the level or scale the bearing depends on
    5 who or what else is involved; whose standpoint counts
    6 whether things are compared fairly; how bearing is weighed
    7 how the look adds up; what counts as settled
    8 what the reader does next; framings that could be re-expressed
- Then one note for the consideration as a whole: stands undisturbed, holds with qualification, stalls in this framing, fails under scrutiny, or none raised. Invent no doubt to fill a row.

STEP 4: LIST WHAT STAYS OPEN (U1, U2, ...)
List each particular question this look could not settle whose answer would make a difference to how the input stands under the angle. Give each:
- a type: clash (two considerations that cannot both hold, where the look could not settle which does), unsettled reading (a reading, standard, or undecided choice the look could not settle), or gap (something that would make a difference that no consideration supplies);
- a weight, by band and then two decimals, using the same bands as strength (0.01 to 1.00, never 0.00), answering: if this were settled one way or the other, how much would it change how the input stands?
- the considerations it concerns.
Merge questions that pose the same underlying question, and record the merge.

RULES FOR STEP 4
- Pushing against the input is not a clash; it is already recorded as a direction.
- A strong objection is not an open question; it bears, and it is weighed in Step 2.
- Never list a 0.00 item here.
- Never list a vague universal limit, such as "everything else we don't know" or "a complete list of all facts". That is a limit of every look, not a question.
- A question that would matter only under another angle does not go here. Name it as a candidate for its own look.
- A shaky claim goes here only if settling it would change the input's own standing, not merely weaken one consideration.
- Say whether one open question is a gating hinge: a single question on which most of the considerations depend.
- No minimum. "None" is a complete answer.

OUTPUT FORMAT: compact tables for
(1) merges and the adequacy note;
(2) considerations: ID | direction | band | strength | directness | one-line reason, with any tags; 0.00 rows show their reason and "—" elsewhere;
(3) claims: consideration ID | claim | stability | SHAKY? | kind of doubt | note;
(4) open questions: ID | type | weight | question | concerns | gating hinge?
```

---

## Prompt 3: Work Out the Numbers and the Status of the Look

```text
Using only the values recorded in Stage 2, work out every figure below. Do not change, drop, round, or re-judge any recorded value. Write the symbols below exactly as given.

HOW TO COMPUTE
- If you can run code, write and run a short script for every figure, using exact fractions or exact decimal arithmetic (not floating point), and state at the top: "Computation method: code, exact arithmetic".
- If you cannot run code, write out every sum, mean, division, reciprocal, product, and square root in full, and state at the top: "Computation method: hand-worked; unverified until independently recomputed". If you cannot work out a step accurately, mark it "unavailable (not calculated)". Never estimate a figure.
- A missing or undefined figure is never 0. Report its status instead. A 0 always means a genuine zero.
- Decide every comparison on the exact recorded values, never on rounded ones: strength at or below the threshold is set aside; stability below 0.50 is shaky (0.50 is not); an engagement score exactly at a cut-point falls in the higher band.

THE WORKSHEET (threshold τ = 0.001)

W1. Sort. Considerations with strength ≤ 0.001 (in practice, every 0.00) are set aside, k of them; the rest are kept, m of them. N = all considerations weighed. p = number of open questions.
    If m = 0 (everything set aside): ρ = 1; E = 0; the direction tally is all zeros; the engagement score is "undefined (all items set aside)"; ā, t̄, θ, CS, S̄ and the shaky share are "undefined (nothing kept)". Still report every open question and O. The status is then No settled reading.

W2. Set-aside share: ρ = k / N.

W3. Kept-set means: ā = (sum of kept directness) / m; t̄ = (sum of kept strengths) / m.

W4. Engagement score: ES = clamp(0.40 × ā + 0.60 × t̄, 0, 1).
    Band: 0.75 or above high; 0.50 to below 0.75 moderate; 0.25 to below 0.50 low; below 0.25 no band.
    ES says how strongly and directly the kept considerations engage the input, for or against. It does not say the input holds up.

W5. Totals and combined score:
    E = sum of kept strengths (what the kept considerations would establish, in either direction, if they hold)
    O = sum of open-question weights (0 if p = 0)
    θ = O / (E + O) (0 if p = 0); established share = 1 − θ
    CS = √(ES × (1 − θ))

W6. Claim stability and shaky share:
    For each kept consideration, Stabᵢ = the lowest stability among its claims.
    S̄ = m / (sum of 1 / Stabᵢ); if any Stabᵢ is 0, S̄ = 0.
    Record the lowest Stabᵢ and which consideration it belongs to, and the number of shaky claims.
    Shaky share: the summed strength of kept considerations whose Stabᵢ is below 0.50, by direction (for, against, both) and in total, and that total divided by E.
    Reading note: if any claim's stability is below 0.20, or any kept consideration is weak (0.30 or less), say that the lowest Stabᵢ, the shaky count, and the shaky share must be read ahead of S̄.

W7. Direction tally (kept set only): the count and summed strength for for, against, and both.

W8. Check. Recompute ā, t̄, ES, E, O, θ, CS and S̄ directly from the Stage 2 values, not from your earlier totals, adding the terms in a different order or grouping so that a slip in the first pass is not repeated. Show the recomputed figures beside the reported ones. If any disagree, find the error, correct it everywhere, and say what you corrected.

DISPLAY: E, O, the tally sums, and the shaky-share sums to two decimals; every other computed figure, θ included, to three decimals, rounded half away from zero.

THE STATUS OF THE LOOK: choose exactly one.
- Mostly settled: what the kept considerations establish, in either direction, clearly outweighs what stays open.
- Partly settled: the two are in rough balance.
- Mostly open: what stays open outweighs what is established.
- No settled reading: everything was set aside, or missing figures or severe incoherence prevent a reading.

RULES FOR THE STATUS
- Choose it only from E against O, with m and p in view. Never from the split between for and against, from ES or its band, or from S̄ or the shaky share.
- If O = 0 and at least one consideration is kept, choose Mostly settled, unless you explain why very low engagement leaves the look unsettled.
- If O > E (θ above 0.50), Mostly settled is not allowed.
- If E clearly exceeds O (for example θ below 0.25), Mostly open needs a stated reason naming a specific feature, such as a single gating question on which most kept considerations depend.
- Otherwise no fixed cutoff decides the status.
- Give a two-sentence reason citing E, O, θ, m and p, and say whether a neighboring status could also reasonably be chosen.
- Print the status on one line in this form: "Partly settled — established: for 1.25, against 0.63; open 0.85 (θ 0.311; m 4, p 2)." Add "both" after "against" only if a kept consideration's direction is both.

THREE FLAGS (they never change the status; they go to Stage 4)
- Flag A, opposition dominates: the against sum is greater than the for sum.
- Flag B, close standoff: the for and against sums are both above 0, and the smaller is at least three-quarters of the larger (the both sum counts toward neither).
- Flag C, mostly doubtful ground: the shaky share is 0.50 of E or more.

OUTPUT: the computation method line; the full worksheet W1 to W8 with every figure; the status line and its reason; and which flags were raised.
```

---

## Prompt 4: The Plain-Language Report

```text
Now write the report for an intelligent general reader who has not seen Stages 1 to 3 and knows none of their vocabulary. Aim for about 800 to 1,300 words: clear, concrete, and without padding. This report is a plain summary of the look; the record is Stages 1 to 3, and nothing in the report may go beyond it.

VOICE AND TRANSLATION RULES
- No vocabulary from Stages 1 to 3. Do not use these words or symbols anywhere: primary, secondary, candidate, traction, directness, bearing criterion, angle, Stab, stability score, harmonic mean, engagement score, combined score, θ, theta, ρ, rho, E, O, m, p, W1 to W8, yield, leftover, set aside, the edge, flag, Stage 1 to 3.
- Do not explain formulas or steps. Turn the figures into plain sentences, for example: "about three-quarters of the case against it rests on doubtful steps", "roughly a third of what matters here is still unsettled", "the considerations that matter most split about evenly between the two sides".
- Be faithful. Mention every consideration that bears, every open question, and anything that made no difference. Add no new argument, drop none, change no direction, invent no fact, and settle no open question.
- How strongly something bears is not whether it is true. A look that left little open has not decided the question. Do not judge the input or pick a winner; say what the look found and hand the decision back to the reader.
- No hype. Do not use words such as "profound", "proves", "debunks", "fatal", "undeniable", or "revolutionary". Keep the tone plain, fair, and direct.
- If nothing was supplied, or the look stopped because nothing came forward, say so in one short paragraph and stop.
- If Stage 3 was worked by hand, say once, quietly, in Section 5, that the background figures were worked by hand and have not been checked independently.

USE THESE SIX SECTIONS, IN THIS ORDER

1. THE BOTTOM LINE (one paragraph)
What was looked at; the question it was tested against, in plain words; how settled or open the look came out; what weighs most on each side; and whether one unsettled question controls the rest. If Stage 3 raised a flag, say it plainly here: that most of the weight pushes against it (Flag A); that strong reasons on both sides stand against each other, so a settled look is settled about a standoff (Flag B); or that what the look found would hold only if doubtful steps hold (Flag C).

2. WHERE THE GROUND IS WEAKEST
Go through every consideration that rests on a claim marked shaky, grouped by side: those holding it up, then those pushing against it. For each, separate the part that is solid (the uncontested fact) from the doubtful step (the leap from the fact to the question). Name the single most doubtful claim in the whole look, and say how much of each side rests on doubtful ground. If one side rests on no doubtful step and the other leans on several, say so. If no consideration rests on a doubtful step, say that in one sentence.

3. WHAT BEARS ON IT
Walk through every consideration that bears on the question, strongest first, covering what holds it up, what pushes against it, and anything that cuts both ways. State each in everyday words, and say when a fact or source was recalled from memory and not checked. Include the weaker and sideways points briefly, saying why they barely move things, and say which ones answer a different question from the one tested. Say briefly whether anything came up that made no difference either way, and make clear that disagreeing is never a reason for that; or say that nothing did.

4. WHAT STAYS OPEN
Turn each open question into a plain question, with any single controlling question first. Say which are a clash between two considerations, which are a reading or standard that could not be settled, and which are missing facts. Then, in two or three sentences, name what this look did not cover: fields or viewpoints missing from the list, and what could not be checked without outside research.

5. THE BALANCE IN PLAIN WORDS (one paragraph)
- How strongly and how directly the considerations engaged the question, using the engagement band from Stage 3 (high, moderate or low, or below every band) in plain words, and making clear that strong, direct objections count as strong engagement, not agreement.
- How the weight divided between holding it up and pushing against it, reminding the reader that a count is not a verdict: one decisive point can matter more than several weak ones.
- Roughly how much of the picture was settled and how much left open, and how steady the underlying claims were overall.
- End with one sentence on the limit of any look: no single look takes in everything a thing stands against. If the input was an image, a sound, or a lived experience, add that putting it into words leaves part of it behind.

6. WHERE YOU CAN GO FROM HERE
Hand the decision back. One concrete sentence for each, without ranking or choosing among them. Each sentence describes what a reader would be doing with this look. None of them says whether the input is true or good, and none advises the reader what to believe or do in their own life:
- Accept it for now: what treating this look as enough for now would mean for the question tested, and which caveat to keep in mind.
- Look again: the open question or missing fact most worth checking next, and any other angle that deserves a look of its own.
- Put it down: what leaving it where it stands would look like.
```

---

## Prompt 5 (Optional): Outside Check

```text
Now step outside the look above. Keep everything you write here separate from it: do not change its figures, its order, its open questions, or its report. This is a further look, not a correction of that one.

Do four things, briefly:

1. CHECK RECALLED FACTS. Take every fact or source marked "(from memory, unretrieved)". If you can search the web, check each one and say whether it is accurate, overstated, or wrong, with real sources. If you cannot search, say so plainly: "from model knowledge, no live search".

2. LOOK INTO THE CONTROLLING QUESTION AND THE GAPS. Take the open question that weighs most (or the single controlling question, if there is one) and the missing fields named in Stage 1. Bring in two to four outside facts, studies, or viewpoints that did not appear in the look, with sources.

3. TRY ONE OTHER ANGLE. Choose the most revealing angle named for a separate look, and say in three or four sentences how the picture might change under it.

4. WHERE THIS LEAVES THINGS. In one paragraph, say what the outside findings add: which considerations now look better or worse supported, what remains doubtful, and the sharpest question still open. Do not declare the input true or false, and do not choose for the reader; end by handing the decision back: accept it for now, look again, or put it down.
```
