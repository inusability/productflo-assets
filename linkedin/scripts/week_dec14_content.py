"""Content for the week of 14-20 Dec 2026: X posts, Instagram schedule + carousel, founder LinkedIn drafts."""
UTM_X = "productflo.ai/?utm_source=x&utm_medium=social&utm_campaign=organic-2027h1"
UTM_LI = "https://productflo.ai/?utm_source=linkedin&utm_medium=social&utm_campaign=organic-2027h1"
IMG = "images/2026-12-09/"

# X posts: (slug, date, time, type, text, reply_or_thread, image_slug or None, alt, video)
X = [
 ("x-why-doc-exists", "2026-12-14", "13:00", "Tip + image",
  "Before you open a template, run the 10-second test:\n\nWhy does this document exist?\n\nIf the answer is \"it was next on the list\", close it.\nIf it's \"it helps someone decide something\", write that at the top. Then start.\n\n#ProductManagement",
  ["Start from a question, not a template → " + UTM_X], "x-why-doc-exists",
  "A folder of template documents with a sticky note asking 'why does this doc exist?'. Headline: The 10-second test before any template.", None),
 ("x-templates-dont-think", "2026-12-14", "15:00", "Opinion",
  "Templates don't think for you.\n\nA fully filled-in PRD can still be empty.", None, None, None, None),
 ("x-what-slows-team", "2026-12-14", "17:00", "Question",
  "What slows your product team down most?\n\nA) An unclear problem\nB) Scope creep\nC) Stakeholder ping-pong\nD) Tooling\n\nReply with a letter 👇", None, None, None, None),
 ("x-three-backlog-choices", "2026-12-15", "13:00", "Tip + image",
  "3 choices a backlog can't make for you:\n\n1. Which customers you serve\n2. Which outcome you chase this quarter\n3. What you're deliberately NOT doing\n\nNumber 3 is the one that lets you say no.\n\n#ProductStrategy",
  ["Turn a messy backlog into a clear direction → " + UTM_X], "x-three-backlog-choices",
  "A backlog where every item is P1 next to three choices: who we serve, the outcome this quarter, what we won't do. Headline: 3 choices a backlog can't make.", None),
 ("x-everything-p1", "2026-12-15", "15:00", "Opinion",
  "If everything is P1, nothing is.\n\nThat's not a prioritisation problem. It's a strategy problem.", None, None, None, None),
 ("x-dashboard-demo", "2026-12-15", "17:00", "Demo clip",
  "\"Can we add a dashboard?\"\n\nHere's how ProductFlo turns that request into the right questions before anyone opens a design tool 👇",
  ["Try it free → " + UTM_X], None, None, "videos/reels/c03-can-we-add-a-dashboard.mp4"),
 ("x-what-user-decides", "2026-12-16", "13:00", "Tip + image",
  "Before your next design review, ask one question:\n\nWhat is the user actually trying to decide?\n\nIf nobody can answer it, more polish won't help.\n\n#UXDesign",
  ["Get the problem right first → " + UTM_X], "x-what-user-decides",
  "A polished filter panel with twelve options next to a sticky note: the user only needs the 3 items that need action today. Headline: What is the user trying to decide?", None),
 ("x-polish-not-proof", "2026-12-16", "15:00", "Opinion",
  "Polish is not proof.\n\nA beautiful flow for the wrong problem still ships the wrong product.", None, None, None, None),
 ("x-thread-feature-rewrite", "2026-12-16", "17:00", "Thread (7)",
  "\"We need a dashboard.\"\n\nThat sentence has started countless projects and explained very few problems.\n\nHere's a 5-step rewrite for any feature request 🧵",
  ["1. Ban the feature word.\n\nDescribe the need without saying dashboard, AI, app or portal.",
   "2. Name the person and the task.\n\nWho is trying to get what done?",
   "3. Find where today's approach falls short.\n\nWhat's hard, slow or risky about how they do it now?",
   "4. Show the evidence.\n\nSupport tickets, interview notes, missed deadlines. Write down what you know and what you're guessing.",
   "5. Only then, list possible responses.\n\nCome up with three. The original feature is just one of them.",
   "Example:\n\nBefore: \"We need a dashboard.\"\nAfter: \"Ops leads scan a 200-row sheet every morning and still miss urgent orders.\"\n\nNow compare a dashboard, a morning digest and an in-list flag.\n\nTry the full flow → " + UTM_X],
  None, None, None),
 ("x-ban-feature-word", "2026-12-17", "13:00", "Tip + image",
  "Ban the feature word.\n\nTry describing your next request without saying \"dashboard\", \"AI\" or \"app\".\n\nIf you can't, you haven't found the problem yet.\n\n#ProductManagement",
  ["Rewrite requests into real problems → " + UTM_X], "x-ban-feature-word",
  "The words dashboard, AI and app crossed out, replaced by a sticky note: who is trying to do what, and where does it break? Headline: Ban the feature word.", None),
 ("x-ai-draft-free", "2026-12-17", "15:00", "Opinion",
  "AI made the first draft free.\n\nIt didn't make the thinking free.\n\nThe edge now belongs to teams that question their drafts hardest.", None, None, None, None),
 ("x-ai-prd-take", "2026-12-17", "17:00", "Opinion",
  "Hot take: an AI-written PRD nobody questioned is worse than no PRD.\n\nIt looks finished, so nobody asks the hard questions.", None, None, None, None),
 ("x-before-rice", "2026-12-18", "13:00", "Tip + image",
  "3 questions before you run RICE:\n\n🎯 What change are we trying to create?\n👤 Who should benefit from it?\n🛡️ What must we protect along the way?\n\nScore after. Not before.\n\n#Prioritization",
  ["Get to the outcome first → " + UTM_X], "x-before-rice",
  "A RICE-scored priority list next to three questions: what change, who benefits, what must we protect. Headline: 3 questions before you run RICE.", None),
 ("x-preference-math", "2026-12-18", "15:00", "Opinion",
  "A scoring framework doesn't make a priority list rigorous.\n\nIt can make preference look like maths.", None, None, None, None),
 ("x-free-plan-promo", "2026-12-18", "17:00", "Promo + image",
  "Got an idea sitting in your notes app?\n\nProductFlo turns it into a plan:\nIdea → guided questions → summary → PRD, persona, brief\n\nFree to start. Link below 👇\n\n#BuildInPublic",
  ["Start free → " + UTM_X], "x-free-plan-promo",
  "A notes app full of half-formed ideas flowing into ProductFlo's steps: idea, guided questions, summary, PRD. Headline: From notes app to a real plan.", None),
 ("x-csv-best-of", "2026-12-19", "11:00", "Best of the week",
  "Nobody actually wants a CSV export.\n\nThey want what they'll do with it.\n\nAsk that first. The right feature usually changes.", None, None, None, None),
 ("x-what-building", "2026-12-20", "11:00", "Question",
  "What are you building this week?\n\nOne line. Drop it below 👇", None, None, None, None),
]

# Instagram: (slug, date, time, reel id or 'carousel', caption source)
IG = [
 ("reel-11", "2026-12-14", "19:30", "videos/reels/11-more-task-not-more-direction.mp4", "instagram/posts/reel-11-more-task-not-more-direction.md", 12000),
 ("carousel-backlog", "2026-12-15", "13:00", "carousel", None, None),
 ("reel-c02", "2026-12-16", "19:30", "videos/reels/c02-your-idea-needs-a-next-step.mp4", "instagram/posts/reel-c02-your-idea-needs-a-next-step.md", 2000),
 ("reel-15", "2026-12-18", "19:30", "videos/reels/15-two-option-one-outcome.mp4", "instagram/posts/reel-15-two-option-one-outcome.md", 1500),
 ("reel-p02", "2026-12-19", "11:00", "videos/reels/p02-five-stage-one-conversation.mp4", "instagram/posts/reel-p02-five-stage-one-conversation.md", 15000),
]

IG_CAROUSEL_CAPTION = """Your backlog can't make these 3 choices for you. 📋

A tidy backlog is easy to manage. It still won't tell you what matters.

Swipe for the 3 choices only a strategy can make 👉

1️⃣ Which customers are we choosing to serve?
2️⃣ What outcome are we chasing this quarter?
3️⃣ What are we deliberately NOT doing?

Number 3 is the one that lets you say no without a two-hour debate.

💾 Save this for your next planning session.
🔗 Link in bio → productflo.ai

#productmanagement #productstrategy #startups #prioritization #productflo"""

IG_SLIDES = [
 ("hook", "Your backlog can't make", "these 3 choices.", "Swipe →"),
 ("trap", "247 items.", "All P1.", "A tidy backlog is easy to manage. It still won't tell you what matters."),
 ("c1", "Choice 1", "Who we serve.", "Which customers are we choosing to serve, and which are we not?"),
 ("c2", "Choice 2", "The outcome.", "What should change this quarter, for whom, and how will we know?"),
 ("c3", "Choice 3", "What we won't do.", "The choice teams skip. It's the one that lets you say no."),
 ("must", "Keep must-do work visible.", "Not everything is a bet.", "Reliability and obligations stay on the list, with their reason written down."),
 ("cta", "Save this.", "Follow @productfloai", "for clearer product thinking. Link in bio → productflo.ai"),
]

# Founder LinkedIn drafts: (slug, date, time, bank #, text, first_comment, card_line1, card_line2)
FOUNDER = [
 ("founder-four-versions", "2026-12-15", "20:30", 20,
  """Ask four people on a product team to finish this sentence:

"The customer is struggling because…"

You may well get four different answers.

Product names a missing capability.
Design names a confusing task.
Engineering names a technical limit.
Sales names a competitor's feature.

None of them is wrong. But the team is now quietly building four different products.

After 19 years in product design and strategy, I believe alignment doesn't start with a roadmap. It starts by putting those versions of the problem side by side:

→ Which explanation has evidence behind it?
→ Are we even describing the same user and situation?
→ What have we assumed without saying it out loud?

How many versions of the problem exist in your team right now?

#ProductManagement #ProductStrategy #Leadership""", None, "Four people.", "Four versions of the problem."),
 ("founder-cost-unclear", "2026-12-16", "20:30", 12,
  """Unclear thinking never shows up as a line in the budget.

It shows up as:
→ another clarification message
→ another interpretation of the brief
→ another design review that reopens a decision already made

The cost is real. It just lands in someone else's week.

Before your next kickoff, I'd ask three questions:

1. Which conversation have we already had twice?
2. Which requirement means different things to different people?
3. What context exists, but was never written down?

Fixing those is cheaper than any tool.

Where does missing context create extra work on your team?

#ProductManagement #Productivity #Leadership""", None, "Unclear thinking", "never shows up in the budget."),
 ("founder-ask-the-past", "2026-12-17", "20:30", 28,
  """"Would you use this feature?"

It's the most comfortable question in a customer interview, and one of the least useful.

The answer is a prediction about future behaviour, and people are generous with predictions.

Ask about the past instead:

→ When did this last happen?
→ What were you trying to do at the time?
→ Where did it get difficult?
→ What did you do next?

Real stories beat polite forecasts. The workaround someone already uses tells you more than any "yes, I'd use that".

Which question in your interview guide might be leading the answer?

#ProductDiscovery #UserResearch #ProductManagement""", None, "Ask about the past.", "Not the future."),
 ("founder-why-productflo", "2026-12-18", "20:30", 92,
  """I built ProductFlo.ai because I kept running into the same gap.

Not a lack of talent. Not a lack of tools.

A gap between a promising idea and a plan a team can actually act on.

Good product thinking shouldn't need a framework expert in every meeting. A team should be able to start with a clear question, add the context it already has, and see plainly what's still uncertain.

That's what we're building: structured product thinking that any team can pick up and use.

If you've felt that gap, I'd love to hear where it shows up for you. 👇

#ProductManagement #Startups #BuildInPublic""",
  "If you'd like to try it, it's free to start: " + UTM_LI, "Clarity shouldn't need", "a framework expert in the room."),
]
