"""Write each scheduled LinkedIn post to linkedin/posts/ as a markdown file."""
import pathlib, sys, json

OUT = pathlib.Path(sys.argv[1])
IMG = "images/2026-12-09/"

POSTS = [
 dict(date="2026-12-10", day="Thu", slug="csv-export-request", bank=29, type="Tip", persona="SaaS product teams",
  image=IMG+"productflo-linkedin-csv-export-request.png", buffer="6b1911dba4122246e0ed5ffe",
  alt="A backlog ticket reading 'Can we get a CSV export?', estimated at 2 points, with the note 'Why do they need it? nobody asked'. Three sticky notes guess the real reason: audit next month, merging it with 2 other tools, same chart in Excel every Monday. Headline: One export button. Three different problems.",
  text='''"Can we get a CSV export?"

It's the easiest ticket in the backlog. It's also one of the most misleading.

Nobody actually wants a CSV. They want what they'll do with it.

Maybe there's an audit next month.
Maybe they're stitching your data together with two other tools.
Maybe they rebuild the same chart in Excel every Monday for their boss.

Three different problems. One export button.

Before it goes into the sprint, ask:

→ What will they do with the file?
→ How do they handle that today?
→ What breaks when it goes wrong?

Sometimes the export is still the right answer. Sometimes the real fix is a report they never have to build themselves.

Either way, you'll know which data, formats and controls actually matter.

A request earns context before it earns scope.

What's the most misleading feature request your team has received? 👇

Start with the problem, not the ticket → productflo.ai

#ProductManagement #ProductDiscovery #UserResearch #CustomerFeedback'''),
 dict(date="2026-12-11", day="Fri", slug="ai-draft-review", bank=71, type="Industry take", persona="Product teams using AI",
  image=IMG+"productflo-linkedin-ai-draft-review.png", buffer="6b1911e9a4122246e0ed6506",
  alt="An 'AI draft ready in 4.2s' card for Product brief v1 next to a review checklist marked 'still in progress': right question, missing context, fits our constraints, would we act on it. A sticky note says 'we saved so much time! ... right?'. Headline: The draft got faster. The checking didn't.",
  text='''Hot take: AI didn't remove the slow part of product work. It moved it.

The first draft used to take days.
Now it takes seconds.

Checking it didn't get any faster.

A confident AI-written brief can still:
• answer the wrong question
• miss context nobody gave it
• recommend something that ignores your constraints

That's not a reason to avoid AI. It's a reason to give it a proper job.

Before you prompt, decide:
1. What should this output help us do?
2. Which inputs and constraints must it respect?
3. What will a reviewer check before anyone uses it?

If you can't answer the third one, you haven't saved time. You've moved it from writing to cleaning up.

That's why we built ProductFlo.ai to ask structured questions first and draft second, with your judgment in the loop the whole way.

How does your team decide whether an AI output is good enough to use? 👇

productflo.ai

#AIinProduct #ProductManagement #ProductStrategy #GenerativeAI'''),
 dict(date="2026-12-14", day="Mon", slug="question-not-template", bank=99, type="Promotion", persona="Startup founders, side-project builders",
  image=IMG+"productflo-linkedin-question-not-template.png", buffer="6b1911ea3ea3c8f9dc36ea9a",
  alt="A planning-docs folder of templates and an untitled document, with a sticky note asking 'why does this doc even exist?', beside ProductFlo.ai's five steps: Ideate, Brainstorm, Summarise (highlighted), Select template, Generate. Headline: Start with a question. Not a template.",
  text='''Most planning docs fail one simple test:

"Why does this document exist?"

Too often the honest answer is: it was next on the template list.

That's the gap ProductFlo.ai is built for. You don't start from a blank template. You start from a question:

1️⃣ Ideate: drop in the rough idea
2️⃣ Brainstorm: guided questions draw out the user, the problem and the assumptions
3️⃣ Summarise: review what's understood and fix what's missing
4️⃣ Select a template: PRD, persona and more, matched to the next step
5️⃣ Generate: an output that carries the thinking behind it

Step 3 matters most. It's where you correct the context before it gets baked into a document everyone treats as final.

The result isn't another file in the folder. It's a doc someone can read, question and build on.

There's a free plan, so try it on the idea that's been sitting in your notes app.

Which planning doc does your team write most and read least? 👇

→ productflo.ai

#ProductManagement #ProductPlanning #Startups #AITools'''),
 dict(date="2026-12-15", day="Tue", slug="backlog-not-strategy", buffer="6b19158b96abc2fa6e8185e0", bank=18, type="Industry take", persona="SaaS teams, enterprise PMs",
  image=IMG+"productflo-linkedin-backlog-not-strategy.png",
  alt="A backlog of 247 items where every item is marked P1, with a sticky note saying 'everything is P1', next to a Strategy.doc whose three fields are question marks: who we serve, outcome this quarter, what we won't do. Headline: A tidy backlog is not a strategy.",
  text='''Unpopular opinion: a well-groomed backlog can hide a missing strategy.

Every item has a reason to exist.
A customer asked. A bug is real. Someone senior likes the idea.

But "has a reason" isn't the same as "deserves our time now".

Without strategy, priority quietly goes to:
• the latest request
• the loudest stakeholder
• whatever is easiest to estimate

Strategy is three choices a backlog can't make for you:

1. Which customers are we choosing to serve?
2. What outcome are we chasing this quarter?
3. What are we deliberately not doing?

The third one is the one teams skip. It's also the one that lets you say no without a two-hour debate.

Keep reliability and must-do work visible too. Not everything is a bet, and that's fine. People just need to see why it's there.

A tidy queue is easier to manage. Clear choices decide what belongs in it.

What's the hardest "no" your team has had to say this year? 👇

productflo.ai

#ProductStrategy #ProductManagement #Prioritization #Roadmap'''),
 dict(date="2026-12-16", day="Wed", slug="beautiful-wrong-problem", buffer="6b19158baeb8ca34c2e5e92b", bank=56, type="Tip", persona="UX designers, design agencies",
  image=IMG+"productflo-linkedin-beautiful-wrong-problem.png",
  alt="A polished filter panel with 12 filter options, Apply and Save view buttons, next to sticky notes: the user just needs the 3 things that need action today, but the brief said filtering. Headline: Beautiful solution. Wrong problem.",
  text='''The filter panel was gorgeous.

Consistent controls. Clean layout. Smooth interactions. Twelve ways to slice the data.

The user needed to find the three items that needed action today.

Most designers have been there. The brief said "filtering", so you designed the best filtering you could.

But craft is wasted when it polishes the wrong premise.

Before the next round of refinement, go back to the task:

→ What is the user actually trying to decide?
→ What information do they need for that choice?
→ Could something simpler do the job: a saved view, a status summary, a "needs attention" list?

Sometimes the full filter system is still right. Often it's a small need wearing a very big interface.

Great design doesn't just improve the concept. It questions whether the complexity belongs there at all.

A beautiful solution to the wrong problem is still the wrong solution.

Designers: when did you last push back on the brief itself? 👇

Get the problem right first → productflo.ai

#UXDesign #ProductDesign #DesignThinking #AgencyLife'''),
 dict(date="2026-12-17", day="Thu", slug="carousel-feature-request-rewrite", buffer="6b19158c3ea3c8f9dc38bdb9", bank=43, type="Tip (carousel)", persona="PMs, designers, career pivoters",
  document=IMG+"productflo-linkedin-carousel-feature-request-rewrite.pdf", doc_title="Rewrite any feature request in 5 steps",
  text='''"We need a dashboard."

That sentence has kicked off countless projects. It has explained very few problems.

When a feature name does all the arguing, the team has picked an answer before agreeing on the question.

So here's a 5-step rewrite you can do in 10 minutes, with your team or on your own. Swipe through 👉

1. Ban the feature word
2. Name the person and the task
3. Find where today's approach falls short
4. Show the evidence
5. Only then, list possible responses

Useful if you're:
• a PM turning requests into roadmap items
• a designer who wants a real brief
• switching into product and practising problem framing

Try it on the last feature request you received.

Can you describe the need without naming the feature? 👇

Save this for your next planning session, and try the full flow at productflo.ai

#ProductManagement #ProblemFraming #ProductThinking #CareerSwitch'''),
 dict(date="2026-12-18", day="Fri", slug="priorities-towards-what", buffer="6b19158c3ea3c8f9dc38bdf8", bank=49, type="Industry take", persona="Product leaders, enterprise PMs",
  image=IMG+"productflo-linkedin-priorities-towards-what.png",
  alt="A Q1 priorities list ranked by RICE score, with sticky notes asking 'priority... towards what outcome?' and quoting 'I just feel SSO matters - VP, 4:58pm'. Headline: First? Sure. Towards what?",
  text='''Most priority lists answer "what's first?"
Very few can answer "first, towards what?"

When the outcome is vague, something else fills the gap: familiar ideas, persuasive people, last quarter's plan.

Then a scoring framework arrives. RICE, ICE, a weighted matrix.
It makes the list look rigorous. It doesn't make the purpose any clearer.

That's preference, nicely formatted.

Before you rank anything, agree on three things:

🎯 What change are we trying to create?
👤 Who should benefit from it?
🛡️ What must we protect while we pursue it?

Now score. Every option has something to be measured against, and trade-offs become visible instead of political.

Keep reliability and must-do work on the list too, with its reason written down. "Keeping the lights on" is a valid outcome. It just needs to be said out loud.

A good ranking explains why one bet beats another, not just which one won.

Which outcome gives your current priority list its logic? 👇

productflo.ai

#ProductManagement #Prioritization #ProductStrategy #ProductLeadership'''),
 dict(date="2026-12-21", day="Mon", slug="brainstorm-missing-questions", buffer="6b19158d3df816a45e4fbf85", bank=103, type="Promotion", persona="Startup founders, students, career pivoters",
  image=IMG+"productflo-linkedin-brainstorm-missing-questions.png",
  alt="A wall of colourful idea sticky notes such as AI meal planner, gamify streaks and dark mode, with three dashed question cards: who's missing from this, what if the happy path fails, what does it depend on. Headline: 37 ideas. 0 questions.",
  text='''Most brainstorms end with a wall of sticky notes.

37 ideas. Lots of energy. No idea what any of them depend on.

The most useful sticky note is often a question nobody wrote down:

• Who's missing from this picture?
• What happens when the happy path fails?
• What would have to be true for this idea to work?

That's why the Brainstorm step in ProductFlo.ai doesn't just pile on more ideas. Guided questions push on the gaps: the requirements, the assumptions and the questions you haven't asked yet.

Then the Summarise step shows what's understood and what's still open, before anything turns into a PRD.

You leave with ideas and a clear list of what they depend on. That's a much better place to start building.

Got an idea sitting in your notes app? Brainstorm it for free at productflo.ai

What question should your last brainstorm have asked? 👇

#Brainstorming #ProductManagement #Startups #ProductDiscovery'''),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for p in POSTS:
        media = (f"- Image: `{p['image']}`\n- Alt text: {p['alt']}" if "image" in p
                 else f"- Document (PDF carousel): `{p['document']}`\n- Document title: {p['doc_title']}\n- Slides: `images/2026-12-09/carousel-feature-request-rewrite/`")
        md = f"""# LinkedIn — {p['day']} {p['date']}, 9:30 AM IST

- Channel: Productflo ai company page
- Type: {p['type']}
- Persona: {p['persona']}
- Source: 135-draft bank, post #{p['bank']} (rewritten)
- Characters: {len(p['text'])}
{media}
- Buffer post ID: {p.get('buffer', '(see playbook)')}

## Post text

{p['text']}
"""
        f = OUT / f"{p['date']}-{p['slug']}.md"
        f.write_text(md)
        print(f.name, len(p["text"]))
