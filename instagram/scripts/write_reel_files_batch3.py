"""Batch 3 Instagram Reels: captions and file mapping. Writes instagram/posts/*.md and a review sheet."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])

# (id, output slug, theme, audio, caption)
REELS = [
 ("c06", "ai-output-needs-your-judgement", "AI walkthrough", True,
  """AI output needs your judgment. 🧠

The review step is where your thinking comes back in:

1️⃣ Read the summary. What is actually supported by your inputs?
2️⃣ Question the assumptions. Go back to the problem and the audience.
3️⃣ Choose what to investigate next, like a user persona or a current-state journey map.

Review before you act.

💾 Save this check.
🔗 Link in bio → productflo.ai

#aitools #productmanagement #ai #productthinking #productflo"""),
 ("c07", "which-template-do-you-need", "Education walkthrough", True,
  """Which template do you need? 📂

Before you pick one, answer a few questions:

→ Who is it for? What is the problem?
→ What do we know? What is assumed?
→ What is the next decision?

Then choose the output that helps answer it. Defining the problem? A Problem Statement Sheet or a Jobs To Be Done canvas.

Choose with a purpose.

🔗 Link in bio → productflo.ai

#productmanagement #jobstobedone #templates #startups #productflo"""),
 ("c08", "make-decision-explainable", "Strategic POV walkthrough", True,
  """Make decisions explainable. 🧭

"Why did we decide this?" shouldn't need a two-hour meeting to answer.

1️⃣ Keep the starting idea visible. Know which problem you began with.
2️⃣ Revisit the questions behind it: audience and assumptions.
3️⃣ Choose a useful planning output, like a Business Requirement Doc or a Success Measurement Plan.

Make the reasoning easier to discuss.

🔗 Link in bio → productflo.ai

#productmanagement #leadership #decisionmaking #productstrategy #productflo"""),
 ("p02", "five-stage-one-conversation", "Promo", True,
  """What are you working on? 👀

Type it in. "A marketplace for idle lab equipment" works.

Five stages. One conversation:
Ideation → Brainstorming → Insights → Templates → Reports

Out come execution-ready docs: discovery brief, user persona, competitor analysis, go-to-market brief. Not a blank page.

Briefs that ship. 🚢

Start free at productflo.ai (link in bio 🔗)

#startups #aitools #productmanagement #founders #productflo"""),
 ("p03", "discover-define-design-execute", "Promo", True,
  """Discover. Define. Design. Execute. With AI. ⚡

01 Discover: start with what you're working on.
02 Define: refine it into a clear direction.
03 Design: choose your deliverables, from user personas to research summaries.
04 Execute: generate the reports and carry the idea, insight and decisions into execution.

One flow from rough idea to ready-to-use product artifacts.

Try it free 👉 productflo.ai (link in bio)

#productmanagement #productdesign #aitools #startups #productflo"""),
 ("p04", "ideas-are-everywhere", "Promo", True,
  """Ideas are everywhere. 💭

Interview notes. Support tickets. "Onboarding is confusing." A competitor's launch. Feature requests.

ProductFlo.ai helps you turn the scattered pieces into something you can build:

Refine → Brainstorm → Plan → Generate

Guided questions, a strategic summary and real planning docs, including user personas built from your inputs.

From insight to interface.

🔗 Link in bio → productflo.ai

#productmanagement #productdiscovery #uxresearch #startups #productflo"""),
 ("p05", "idea-to-execution-glass-reel", "Promo", True,
  """AI-guided product discovery, from idea to execution. 🚀

"Build a meal-kit app for students."

→ Guided questions: who feels this problem most, and how often?
→ A sharper problem statement: students on tight budgets skip cooking because it takes time they don't have.
→ Pick your deliverables: user persona, user journey map, wireframe brief.
→ Generate the reports.

Your idea, structured, in one flow.

Get started free 👉 productflo.ai (link in bio)

#startups #aitools #productmanagement #founders #productflo"""),
 ("p06", "turn-scattered-ideas-into-plans", "Promo", True,
  """Turn scattered ideas into structured product plans. 🧩

Sticky notes everywhere? Start with one line:
"Build a meal-kit app for students on tight budgets."

ProductFlo.ai guides you through the questions, helps you choose your deliverables and generates the reports.

Scattered → structured → ready to build.

Try it free 👉 productflo.ai (link in bio)

#startups #productmanagement #aitools #sideproject #productflo"""),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    sheet = ["# Instagram Reels — batch 3 (8 ready)", "",
             "c06–c08 = app walkthroughs with audio. p02 is replaced by the full-quality version with audio. p03–p06 = promo videos with audio.", ""]
    for rid, slug, theme, audio, cap in REELS:
        md = f"""# Instagram Reel {rid} — {theme}

- Video: `videos/reels/{rid}-{slug}.mp4`
- Audio: {'yes' if audio else 'none (silent)'}
- Caption characters: {len(cap)}
- Scheduled: (not yet)
- Buffer post ID: (not yet)

## Caption

{cap}
"""
        (OUT / f"reel-{rid}-{slug}.md").write_text(md)
        sheet += [f"## {rid} · {theme} · {'audio' if audio else 'silent'}", "", cap, "", "---", ""]
    pathlib.Path(sys.argv[2]).write_text("\n".join(sheet))
    print(len(REELS), "reels written")
