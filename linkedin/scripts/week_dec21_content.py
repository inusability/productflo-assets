"""Content for the holiday fortnight 21 Dec 2026 - 1 Jan 2027 (playbook Section 14, theme "plan 2027 with clarity").

Core ideas approved by Abhijeet on 21 Dec 2026:
 1. Bank #14  shipped is not the same as helped (year-end)
 2. Bank #16  a blocked ticket can be waiting for a product decision (project managers)
 3. Bank #17  every roadmap item should explain why it belongs (2027 planning)
 4. Topical   "5 product lessons from 2026" (built only from ideas we posted in December)
 5. Founder   23 Dec opinion + 30 Dec reflection (drafts for his approval)
"""
UTM_X = "productflo.ai/?utm_source=x&utm_medium=social&utm_campaign=organic-2027h1"
UTM_LI = "https://productflo.ai/?utm_source=linkedin&utm_medium=social&utm_campaign=organic-2027h1"
UTM_IG = "https://productflo.ai/?utm_source=instagram&utm_medium=social&utm_campaign=organic-2027h1"
IMG = "images/2026-12-21/"

# ---------------- LinkedIn company page ----------------
# (slug, date, time, bank, type, text, first_comment, asset, alt)
LI_PAGE = [
 ("li-shipped-vs-helped", "2026-12-22", "09:30", "#14", "Text + image",
  """The release went out on time. The milestone is green.

Nobody can say yet whether it helped.

That's the quiet gap in a lot of year-end reviews. We count what shipped. We rarely check what changed for the people using it.

Before you close the year, run three questions against your biggest release of 2026:

→ What should have improved for the user?
→ What evidence would show that it did?
→ What would have told us we'd taken a wrong turn?

If the third one has no answer, fix that before Q1 planning starts. Speed is useful. Speed with no way to check direction just gets you to the wrong place sooner.

Shipped and helped are different columns. Keep both.

Link in the comments.

Which release from your 2026 would you most like to check again?

#ProductManagement #ProductStrategy #ProductLeadership #Roadmap""",
  "Plan your next release around the outcome, not only the date. ProductFlo.ai is free to start → " + UTM_LI,
  IMG + "productflo-linkedin-shipped-vs-helped.png",
  "A release tracker with every milestone marked green and shipped, next to an empty column titled Helped? with question marks. Headline: Shipped. But did it help?"),
 ("li-blocked-ticket-decision", "2026-12-23", "18:30", "#16", "Text + image (delivery)",
  """The ticket is blocked. The estimate moved again. Someone asks engineering what they need to go faster.

Often the honest answer is: a decision.

A lot of delivery bottlenecks are product questions in disguise. Who approves the exception? What happens when the normal path fails? Which customer does this change serve first?

Nobody owns the answer, so the work waits, and the delay gets logged as an engineering problem.

Next time a ticket stalls, try this before another standup:

1. Write down the question that's actually unresolved.
2. Name who owns the answer.
3. List what they need to decide, and by when.

You'll often find the blocker sits upstream of the board.

Link in the comments.

Which blocked ticket on your board is really waiting for a product answer?

#ProjectManagement #ProductManagement #Agile #SoftwareDelivery""",
  "Work through the open product questions before the sprint starts. ProductFlo.ai is free to start → " + UTM_LI,
  IMG + "productflo-linkedin-blocked-ticket-decision.png",
  "A delivery board with a ticket stuck in the Blocked column for 9 days and a sticky note: waiting on a decision nobody owns. Headline: Not blocked by engineering. Blocked by a decision."),
 ("li-roadmap-why-video", "2026-12-24", "09:30", "#17", "Native video (c08)",
  """A roadmap can show a perfect sequence and still not explain a single investment.

"Search improvements." "New dashboard." "AI assistant."

Project names travel well in slides. The reasons behind them often don't.

As 2027 planning starts, give every roadmap item one sentence that answers three things:

→ Which user problem does this address?
→ How does it support where the product is going?
→ What evidence says it deserves attention now?

If an item can't fill that sentence, it isn't ready for the roadmap yet. It's a candidate.

The short video shows how ProductFlo.ai keeps that reasoning attached: the starting idea stays visible, the questions behind it stay reviewable, and the planning output (a Business Requirement Doc, say, or a Success Measurement Plan) carries the "why" with it.

Link in the comments.

Could your top roadmap item for 2027 explain why it belongs there?

#ProductManagement #Roadmap #ProductStrategy #Planning""",
  "Keep the reasoning attached to your roadmap. Try ProductFlo.ai free → " + UTM_LI,
  "videos/reels/c08-make-decision-explainable.mp4", None),
 ("li-carousel-2026-lessons", "2026-12-29", "09:30", "Topical", "PDF carousel (7 slides)",
  """5 product lessons we kept coming back to this year.

None of them is new. All of them are easy to forget in the middle of a sprint.

1. A tidy backlog is not a strategy.
2. "We need a dashboard" is a solution, not a problem.
3. Polish is not proof.
4. AI made the first draft cheap. It didn't make the thinking cheap.
5. Ask about the last time it happened, not "would you use this?"

The carousel turns each lesson into one question to take into January planning.

Save it for your first planning session of 2027.

Link in the comments.

Which lesson would you add from your own year?

#ProductManagement #ProductThinking #ProductDiscovery #Planning #AI""",
  "Take these questions into 2027 with guided planning in ProductFlo.ai, free to start → " + UTM_LI,
  IMG + "productflo-linkedin-carousel-2026-lessons.pdf", "5 product lessons from 2026"),
 ("li-plan-2027-one-problem", "2026-12-31", "09:30", "Topical", "Promo, text + image",
  """Most 2027 plans start with a feature list.

The good ones start with one sentence.

Before the roadmap, before the OKRs, before the first ticket of January, try writing your product's most important problem for next year in one line:

[Who] struggles to [do what] because [why], and we'll know it's better when [signal].

It sounds simple. It usually isn't. The first draft tends to hide a solution ("they need an app"), skip the evidence, or squeeze three problems into one.

That's the point. The sentence exposes the thinking you still need to do while it's still cheap to change.

If you'd like help working through it, ProductFlo.ai starts from a rough idea and takes you through guided questions to a clear summary. Free to start at productflo.ai (link in the comments too).

Wishing you a clear 2027.

What's the one problem your team should solve next year?

#ProductManagement #Planning #ProductStrategy #Startups""",
  "Start your 2027 plan from one clear problem → " + UTM_LI,
  IMG + "productflo-linkedin-plan-2027-one-problem.png",
  "A fill-in-the-blanks sentence on a card: [Who] struggles to [do what] because [why]. We'll know it's better when [signal]. A crossed-out feature list sits behind it. Headline: Plan 2027 with one clear problem."),
]

# ---------------- Founder drafts (Abhijeet approves in Buffer) ----------------
FOUNDER = [
 ("founder-shipping-fast", "2026-12-23", "20:30", "Contrarian (core idea #14)",
  """Unpopular opinion: shipping fast is not a strategy.

Speed matters. But a fast team with no way to check its direction just reaches the wrong place sooner.

After 19 years in product design and strategy, I believe the most useful question at the end of a release isn't "did we hit the date?"

It's:
→ What should be different for the user now?
→ How will we know?
→ What would tell us we got it wrong?

Most teams can answer the first one from the release plan. Far fewer can answer the last.

That last question is what stops a team from spending another quarter polishing the wrong thing. It's also the hardest one to write down before launch, because it means admitting in advance that you might be wrong.

As the year closes, it's worth asking it about your biggest launch of 2026.

Do you track whether a release helped, or only whether it shipped?

#ProductManagement #ProductStrategy #Leadership""",
  None, "Shipping fast", "is not a strategy."),
 ("founder-year-reflection", "2026-12-30", "20:30", "Build in public (year reflection)",
  """One short reflection as 2026 comes to a close.

I built ProductFlo.ai because I kept running into the same gap: the distance between a promising idea and a plan a team can actually act on.

This month I started writing about that gap here: backlogs that hide a missing strategy, feature requests that skip the problem, AI drafts nobody questions.

The hard part of product work, I believe, is rarely the document. It's the thinking before it: who it's for, what's actually wrong, what we know, and what we're still guessing.

A template can give a team a shape. It can't tell them whether they're solving the right problem. That part deserves better tools, and better habits.

That's what I want ProductFlo to make easier in 2027.

Thank you to everyone who read, commented or pushed back this month.

What's one thing you want to get clearer on in 2027?

#BuildInPublic #ProductManagement #Startups""",
  "If you'd like to try it, ProductFlo.ai is free to start: " + UTM_LI, "The hard part is rarely the doc.", "It's the thinking before it."),
]

# ---------------- X @ProductFloAI ----------------
# (slug, date, time IST, type, text, reply_or_thread, image_slug, alt, video)
X = [
 ("x-shipped-helped", "2026-12-21", "19:00", "Opinion",
  "Shipped is not the same as helped.\n\nMost year-end reviews only have the first column.", None, None, None, None),
 ("x-roadmap-poll", "2026-12-21", "22:00", "Poll (reply)",
  "Be honest. What decides most of your 2027 roadmap?\n\nA) Customer evidence\nB) The loudest stakeholder\nC) Last year's leftovers\nD) What a competitor shipped\n\nReply with a letter 👇", None, None, None, None),
 ("x-close-2026-questions", "2026-12-22", "09:30", "Tip + image",
  "Before you close 2026, ask 3 questions about your biggest release:\n\n1. What should have improved for the user?\n2. What evidence shows it did?\n3. What would have told you it was a wrong turn?\n\nNo answer to #3? Fix that before Q1.\n\n#ProductManagement",
  ["Plan around outcomes, not only dates → " + UTM_X], "x-shipped-vs-helped",
  "A release tracker with every milestone green and shipped, next to an empty Helped? column. Headline: Shipped. But did it help?", None),
 ("x-backlog-asks", "2026-12-22", "19:00", "Opinion (backlog ladder, angle 1)",
  "A backlog tells you what people asked for.\n\nA strategy tells you which asks to ignore.", None, None, None, None),
 ("x-template-demo", "2026-12-22", "22:00", "Demo clip (c07)",
  "\"Which template do I need?\"\n\nAnswer a few questions first: who it's for, what's assumed, what the next decision is.\n\nThen the right template picks itself 👇",
  ["Try it free → " + UTM_X], None, None, "videos/reels/c07-which-template-do-you-need.mp4"),
 ("x-blocked-ticket", "2026-12-23", "09:30", "Tip + image",
  "Ticket blocked again?\n\nBefore asking engineering to go faster, ask:\n\n1. What question is actually unresolved?\n2. Who owns the answer?\n3. What do they need to decide?\n\nMany blockers sit upstream of the board.\n\n#ProjectManagement",
  ["Sort the product questions before the sprint → " + UTM_X], "x-blocked-ticket",
  "A delivery board with one ticket stuck in Blocked for 9 days and a sticky note: waiting on a decision nobody owns. Headline: Blocked by a decision.", None),
 ("x-engineering-delays", "2026-12-23", "19:00", "Opinion",
  "A lot of \"engineering delays\" are product decisions nobody made.", None, None, None, None),
 ("x-thread-delivery-questions", "2026-12-23", "22:00", "Thread (6)",
  "Your sprint isn't slow. Your decisions are.\n\n5 product questions that quietly block delivery 🧵",
  ["1. Who can approve the exception?\n\nIf nobody knows, the ticket waits.",
   "2. What happens when the normal path fails?\n\nEdge cases found in development become rework.",
   "3. Which customer is this change for first?\n\nTwo stakeholders, two answers, one stalled pull request.",
   "4. Can this decision be undone?\n\nReversible choices can move fast. Irreversible ones deserve the meeting.",
   "5. What does \"done\" mean for the user?\n\nNot merged. Better.\n\nAnswer these before the sprint, not during it. Work through them with guided questions → " + UTM_X],
  None, None, None),
 ("x-roadmap-sentence", "2026-12-24", "09:30", "Tip + image",
  "The one-sentence roadmap test:\n\nFor every 2027 item, write:\n\"This helps [who] with [problem], now, because [evidence].\"\n\nCan't fill it in? It's a candidate, not a commitment.\n\n#ProductStrategy",
  ["Keep the why attached to the roadmap → " + UTM_X], "x-roadmap-sentence",
  "A 2027 roadmap of project names, one of them with a fill-in sentence: this helps who with what problem, now, because of what evidence. Headline: The one-sentence roadmap test.", None),
 ("x-wont-do-line", "2026-12-24", "19:00", "Opinion (backlog ladder, angle 2)",
  "The hardest line on any roadmap is the one that says what you won't do.\n\nIt's also the one that saves the most meetings.", None, None, None, None),
 ("x-reading-question", "2026-12-24", "22:00", "Question (in place of quote post)",
  "Holiday reading question for product people:\n\nWhat's the one book or essay that changed how you think about product?\n\nDrop it below 📚", None, None, None, None),
 ("x-christmas", "2026-12-25", "19:00", "Light",
  "Merry Christmas to everyone who shipped something this year 🎄\n\nThe backlog will still be there on Monday. Close the laptop.", None, None, None, None),
 ("x-lesson-1", "2026-12-28", "13:00", "2026 lesson",
  "Product lesson from 2026, #1:\n\nA tidy backlog is not a strategy.\n\nIt can hold everything. It can't choose.", None, None, None, None),
 ("x-best-decision", "2026-12-28", "17:00", "Question",
  "What's the best product decision your team made in 2026?\n\nOne line. Bragging encouraged 👇", None, None, None, None),
 ("x-lesson-2", "2026-12-29", "13:00", "2026 lesson",
  "Product lesson from 2026, #2:\n\n\"We need a dashboard\" is a solution looking for a problem.\n\nAsk who is trying to do what, and where it breaks.", None, None, None, None),
 ("x-lesson-3", "2026-12-29", "17:00", "2026 lesson",
  "Product lesson from 2026, #3:\n\nA design review that never asks what the user is deciding is just a style review.", None, None, None, None),
 ("x-lesson-4", "2026-12-30", "13:00", "2026 lesson",
  "Product lesson from 2026, #4:\n\nAI made the first draft cheap.\n\nSo the value moved to the review.", None, None, None, None),
 ("x-lesson-5", "2026-12-30", "17:00", "2026 lesson",
  "Product lesson from 2026, #5:\n\n\"Would you use this?\" gets you a polite yes.\n\n\"When did this last happen?\" gets you the truth.", None, None, None, None),
 ("x-plan-2027-sentence", "2026-12-31", "13:00", "Tip",
  "Plan 2027 with one sentence:\n\n[Who] struggles to [do what] because [why].\nWe'll know it's better when [signal].\n\nCan't write it yet? That's your first task of January.\n\n#ProductManagement",
  ["Work it out with guided questions → " + UTM_X], None, None, None),
 ("x-last-question-2026", "2026-12-31", "17:00", "Question",
  "Last question of 2026:\n\nWhat's the one problem your product should solve in 2027?\n\nGo 👇", None, None, None, None),
 ("x-new-year", "2027-01-01", "13:00", "Light",
  "Happy New Year 🎉\n\nMay all your 2027 problems be well-defined.", None, None, None, None),
]

# ---------------- Instagram ----------------
REEL_SEND_LINE = "📤 Send this to the PM on your team."
IG_REELS = [
 ("reel-12", "2026-12-21", "19:30", "videos/reels/12-dont-skip-the-explaination.mp4", "instagram/posts/reel-12-dont-skip-the-explaination.md", 1500, False),
 ("reel-c05", "2026-12-23", "19:30", "videos/reels/c05-before-screen-set-the-context.mp4", "instagram/posts/reel-c05-before-screen-set-the-context.md", 1500, False),
 ("reel-13", "2026-12-29", "19:30", "videos/reels/13-same-idea-same-meaning.mp4", "instagram/posts/reel-13-same-idea-same-meaning.md", 1500, True),
 ("reel-p03", "2026-12-31", "19:30", "videos/reels/p03-discover-define-design-execute.mp4", "instagram/posts/reel-p03-discover-define-design-execute.md", 1500, False),
]
IG_STORIES = [
 ("story-backlog-lesson", "2026-12-28", "19:30", IMG + "productflo-story-backlog-lesson.png",
  "Story card: 2026 lesson. A tidy backlog is not a strategy. Three choices it can't make: who you serve, the outcome, what you won't do."),
 ("story-plan-2027", "2026-12-30", "19:30", IMG + "productflo-story-plan-2027.png",
  "Story card: Plan 2027 in one sentence. [Who] struggles to [do what] because [why]. We'll know it's better when [signal]."),
]

CAROUSEL = [
 ("cover", "5 product lessons", "from 2026.", "One question for each, to take into January planning. Swipe →"),
 ("l1", "A tidy backlog", "is not a strategy.", "Ask in January: which customers do we serve, which outcome are we chasing, and what are we NOT doing?"),
 ("l2", "\"We need a dashboard\"", "is not a problem.", "Ask in January: who is trying to do what, and where does it break today?"),
 ("l3", "Polish", "is not proof.", "Ask in January: what is the user actually trying to decide on this screen?"),
 ("l4", "AI made drafts cheap.", "Not the thinking.", "Ask in January: which claims in this draft have a source, and which are the model filling gaps?"),
 ("l5", "Ask about the past.", "Not the future.", "Ask in January: when did this last happen, and what did you do next? Skip \"would you use this?\""),
 ("cta", "Save this", "for planning.", "Follow ProductFlo.ai for clearer product thinking in 2027. Free to start at productflo.ai"),
]
