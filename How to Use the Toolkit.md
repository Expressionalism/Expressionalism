# How to Use the Toolkit

*Look closely at anything, with an AI or with a pen*

You don't need special software. Pick something you want to look at closely: a claim, an argument, a news story, a poem, a photo, a song, a chart, a decision. The Toolkit walks an AI through one careful look at it, and you get back a map of where it stands.

## What you'll find out

- **What holds it up and what pushes against it.** Each point is put fairly, the way its own supporters would put it.
- **Where the ground is shaky.** Often a fact is solid but the leap from that fact to the conclusion is not. The look shows you exactly where.
- **What stays open.** These are the questions the look couldn't settle, and sometimes there's one question that everything else hangs on.
- **How settled it came out.** The answer is mostly settled, partly settled, or mostly open.

It's not a verdict. A strong objection counts as strong engagement, not agreement, and "mostly settled" means little was left open, not that the thing is true. What you do next is up to you.

## Before you start: what are you asking?

A thing on its own has no "for" or "against" until you say what you're testing it against. "There is a cup on the table" is one look. "There is a cup on the table because we scored" is a different look. Same cup, different line at the top.

So it helps to add one line saying what you're asking:

- For a claim: *Is it true?*
- For an argument: *Does it give good reason to accept its conclusion?*
- For a poem, a song or a picture: *Does it succeed at what it's trying to do?*
- For a decision: *Is this the right move for me now?*

This line is optional. If you leave it out, the AI picks a question, tells you which one, and names others worth their own look.

## Two ways to run it

You can use the Toolkit any way you like. These two ways are simply what has worked best so far, and they do the same thing.

### Start here: the five prompts

The [Simple Prompt Set](Expressionalism%20Simple%20Prompt%20Set.md) is the best place to start, with any AI. It breaks the look into steps, gives the AI one job at a time so nothing gets skipped, and ends with a plain-language report you can read in a few minutes.

1. Open a new chat. Paste **Prompt 1**, with your item and your question in the spaces marked for them.
2. Check the question it says it will test. If you want a different one, say so in one sentence.
3. Paste **Prompt 2**, **Prompt 3** and **Prompt 4** in the same chat. Prompt 4 gives you the report.
4. If you like, paste **Prompt 5** to fact-check what the AI recalled from memory and dig into the biggest open question.

Each prompt in the [Simple Prompt Set](Expressionalism%20Simple%20Prompt%20Set.md) sits in its own box with a copy button.

### The full Toolkit, all at once

If you want the complete report, with every point and every number, give a strong AI the whole Toolkit. This works best with models that think before they answer; smaller and free models can lose track partway through a 14,000-word document.

**Message 1.** Open a new chat. Paste the whole Toolkit (open [the Toolkit file](Expressionalism%20Toolkit.md) and use GitHub's **Copy raw file** button), then add:

```text
Treat this document as the rules for this chat. Reply only "Ready."
```

**Message 2.** Give it your item and your question:

```text
Run one look with the Toolkit on the expression below.
Test it against this question: [your question, or leave this line out]
If you can run code, use it for the arithmetic.

[paste your item here, or attach it]
```

Start reading with **The Four Takes** near the end, then the one-line result at the top of the Summary. [How to Read Toolkit Outputs](How%20to%20Read%20Toolkit%20Outputs.md) explains the rest. If the report is too long, ask for **Light Output**, the Toolkit's own short form in plain paragraphs.

An AI doesn't keep the Toolkit between chats. A new chat needs it pasted again.

### Or with a pen

You don't need an AI at all. [Volume One](Expressionalism%20Volume%20One.md) shows how to write one look out on a single page, with a [blank page to copy](Expressionalism%20Volume%20One.md#try-this-yourself).

## Tips

- **Give it the real thing.** Attach the photo, file or recording instead of describing it, and check that the AI says it actually opened it.
- **Mind the file name.** The name of an attached file may reach the AI and shape the look. Give it a plain name unless the name is part of what you're asking about.
- **Check what the AI actually got.** Some apps pass the file name and some don't, and some shrink a picture before the AI sees it. If something like that matters to your question, ask the AI what it received.
- **Concrete is clearer.** Vague inputs are allowed; they just tend to leave more open.
- **Keep the answer as it comes back.** If something looks off, start a new look instead of arguing with this one. A second look is a fairer test than a patched first one.
- **Look three times.** The Toolkit recommends three or more looks at the same thing. Some numbers will shift. What held, what didn't, and what stays open tend to stay recognizable, and that's the useful part.
- **Two honest looks can disagree.** That tells you something too. The report is not a judge.
- **Watch for "from memory, unretrieved."** It marks a fact or source the AI named without looking it up.

The report is a reading of one look. It isn't a verdict on the cup, the claim, or you. The ordinary thing continues.

*For people who want to check the arithmetic outside the AI: the calculation script, [look.py](scripts/look.py), and the staged [Runner Prompts](Expressionalism%20Runner%20Prompts.md) that use it are in this repository.*
