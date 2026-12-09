"""Batch 2 Instagram Reels: captions and file mapping. Writes instagram/posts/*.md and a review sheet."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])

# (id, source file stem, theme, audio, caption)
REELS = [
 ("03", "a_place_to_develop_your_product_idea", "What is ProductFlo? (series A)", False,
  """A place to develop your product idea. 🚀

That's what ProductFlo.ai is for: the thinking that shapes the next step.

01 Ideation: start with your rough idea and add context.
02 Brainstorming: work through guided questions that develop the details.
03 Review & select: check the summary, then choose a template for the next decision.

Give your idea a useful next step.

🔗 Link in bio → productflo.ai

#productmanagement #startups #productthinking #founders #productflo"""),
 ("07", "a_rough_idea_is_enough_to_start", "Product / Ideation (series A)", False,
  """"An app for student meals." 🍜

A rough idea is enough to start. The next step is to add useful context:

→ Audience: students on campus
→ Problem: planning everyday meals
→ Constraint: a limited weekly budget

Put the starting idea into words, review what the app gives back, keep the useful detail, and correct anything you didn't mean.

Bring the idea you already have.

🔗 Link in bio → productflo.ai

#startupideas #productmanagement #founders #sideproject #productflo"""),
 ("c01", "have_a_product_idea", "Ideation walkthrough", True,
  """Have a product idea? Here's where to start. 💡

1️⃣ Describe it in a sentence.
2️⃣ Add who it's for and the problem it solves.
3️⃣ Review the refined idea. Does it still reflect what you meant?
4️⃣ Go deeper with guided questions to fill in what's missing.

No blank page. No 20-page template. Just your idea, getting clearer.

Start your next idea at productflo.ai (link in bio 🔗)

#productmanagement #startupideas #founders #buildinpublic #productflo"""),
 ("c02", "your_idea_needs_a_next_step", "Product Thinking walkthrough", True,
  """Your idea needs a next step. 👣

An idea is a starting point. Here's how ProductFlo.ai helps you take the next one:

→ Who is it for? Guided questions help you name the people and the task.
→ What needs to change? Make the problem specific.
→ Bring the thinking together in a Strategic Summary, including what you still need to learn.

Bring one idea. Start there.

🔗 Link in bio → productflo.ai

#productthinking #productmanagement #startups #founders #productflo"""),
 ("c03", "can_we_add_a_dashboard", "Discover walkthrough", True,
  """"Can we add a dashboard?" 📊

A feature request starts a conversation, not a build.

In ProductFlo.ai:
1️⃣ Ask who needs it, with the target audience prompts.
2️⃣ Ask what's hard to do today, with the problem definition prompts.
3️⃣ Plan what to investigate: a user persona or a current-state journey map.

Explore the need behind the request.

💾 Save this for the next "quick feature" request.
🔗 Link in bio → productflo.ai

#productmanagement #productdiscovery #uxresearch #saas #productflo"""),
 ("c04", "make_the_problem_specific", "Define walkthrough", True,
  """Before choosing a feature, make the problem specific. 🎯

1️⃣ Name the user. Who experiences the problem?
2️⃣ Describe what breaks. Include the situation and the consequence.
3️⃣ Choose a problem statement. ProductFlo.ai's Define library has a Problem Statement Sheet and a Jobs To Be Done canvas.

Start with a real situation and turn it into a useful starting point.

🔗 Link in bio → productflo.ai

#productmanagement #jobstobedone #problemsolving #uxdesign #productflo"""),
 ("c05", "before_screen_set_the_context", "Design walkthrough", True,
  """Before screens, set the context. 🖼️

Designers: the brief is half the design.

1️⃣ Who is the experience for? Use the audience prompts.
2️⃣ Which problem must it address? Use the problem-definition prompts.
3️⃣ Bring it into a design brief, from ProductFlo.ai's template library.

Give design a useful starting point, not "make it pop".

🔗 Link in bio → productflo.ai

#uxdesign #productdesign #uidesign #designbrief #productflo"""),
 ("p01", "product_discovery_reel", "Promo", False,
  """Structured. AI-guided. Product discovery, end to end. ✨

From a rough idea like "I want to build a meal-kit app for students" to execution-ready docs:

Ideation → Brainstorming → Insights → Templates → Reports

Competitor analysis, user persona, user journey map, go-to-market brief: built on the thinking, not a blank page.

Try it free 👉 productflo.ai (link in bio)

#productmanagement #aitools #startups #productdiscovery #productflo"""),
 ("p02", "what_are_you_working_on", "Promo", False,
  """What are you working on? 👀

Type it in. "A marketplace for idle lab equipment" works.

Five stages. One conversation:
Ideation → Brainstorming → Insights → Templates → Reports

Out come execution-ready docs: discovery brief, user persona, competitor analysis, go-to-market brief. Not a blank page.

Briefs that ship. 🚢

Start free at productflo.ai (link in bio 🔗)

#startups #aitools #productmanagement #founders #productflo"""),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    sheet = ["# Instagram Reels — batch 2 (9 videos)", "",
             "03 and 07 complete series A. c01–c05 = app walkthroughs with audio (series C). p01–p02 = promo videos (no audio track).",
             "Left out: an_idea_is_a_starting_point.mp4 — duplicate of c02 whose subtitles misspell the brand as 'Product Flow'.", ""]
    for rid, src, theme, audio, cap in REELS:
        slug = src.replace('_', '-')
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
