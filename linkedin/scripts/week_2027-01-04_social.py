"""Week of 4-10 Jan 2027: X (17), Instagram (4 Reels + 1 carousel), founder LinkedIn (4 drafts).
LinkedIn company page for this week was scheduled earlier (25 Dec and 1 Jan batches).
Core ideas (shared with the company page): Mon narrow a broad idea (#102) · Tue decode a vague brief (#44)
· Wed judgment is learnable questions (#63) · Thu a roadmap should explain itself (#17) · Fri one word, three meanings (#6).
"""
UTM_X = "productflo.ai/?utm_source=x&utm_medium=social&utm_campaign=organic-2027h1"
IMG = "images/2027-01-04/"

# key, day, dueAt, slot, text, reply, image file, alt
X = [
 ("x-narrow-the-idea", "Mon 4", "2027-01-04T09:30:00+05:30", "tip",
  "\"An app for small businesses\" is a market, not a product.\n\nBefore you build, narrow it:\n→ Which business?\n→ Which recurring task?\n→ How do they handle it today?\n\nThree answers turn a big idea into one you can test.\n\n#Startups",
  f"Narrow your next idea with guided questions → {UTM_X}",
  "A sticky note reading 'an app for small businesses' with arrows to three cards: Café owner: weekly staff rota, Plumber: writing quotes, Boutique: tracking stock. Headline: Narrow it before you build. productflo.ai"),
 ("x-everyone-is-not-an-audience", "Mon 4", "2027-01-04T19:00:00+05:30", "opinion",
  "\"It's for everyone\" isn't a target audience.\n\nIt's the hard choice, postponed.\n\n#Startups",
  f"Start with one person and one task → {UTM_X}",
  "Headline: 'It's for everyone' is not an audience. Subtext: It's the hard choice, postponed. productflo.ai"),
 ("x-poll-hardest-part", "Mon 4", "2027-01-04T22:00:00+05:30", "poll",
  "New idea on the table. Which part is hardest to pin down?\n\nA) Who it's for\nB) The problem it solves\nC) What to leave out\nD) Getting the team to agree\n\nReply with a letter 👇\n\n#ProductManagement",
  f"Whichever it is, guided questions help → {UTM_X}",
  "Headline: Which part is hardest to pin down? Options: A) Who it's for, B) The problem, C) What to leave out, D) Team agreement. productflo.ai"),
 ("x-underline-vague-words", "Tue 5", "2027-01-05T09:30:00+05:30", "tip",
  "Before you design from a brief, underline the vague words.\n\n\"Make onboarding smoother.\"\n\nSmoother for whom? At which step? Compared to what?\n\nEach answer is a different project. Pick one first.\n\n#UXDesign",
  f"Turn a vague brief into clear questions → {UTM_X}",
  "A brief card reading 'Make onboarding smoother' with the word smoother underlined, and three sticky notes: fewer steps for admins, a clearer first task for new users, faster team invites. Headline: Underline the vague words. productflo.ai"),
 ("x-quick-win", "Tue 5", "2027-01-05T19:00:00+05:30", "opinion",
  "\"Quick win\" might be the most expensive phrase in a brief.\n\nQuick for whom? Winning what?\n\n#ProductDesign",
  f"Brief the task before the screen → {UTM_X}",
  "Headline: 'Quick win'. Quick for whom? Subtext: Winning what, exactly? Ask before you sketch. productflo.ai"),
 ("x-demo-draft-can-help", "Tue 5", "2027-01-05T22:00:00+05:30", "demo",
  "A draft can help. A review makes it useful.\n\nIn ProductFlo.ai the Strategic Summary is a checkpoint: check the evidence, assumptions and constraints before a draft shapes product direction.\n\nAI supports. Your team decides.\n\n#AI",
  f"Try the review loop free → {UTM_X}",
  None),  # video: videos/landscape/l05-a-draft-can-help.mp4
 ("x-steal-the-questions", "Wed 6", "2027-01-06T09:30:00+05:30", "tip",
  "The senior PM everyone relies on isn't magic.\n\nThey ask better questions, earlier.\n\nIn your next meeting, write down:\n→ which questions they ask\n→ when they ask them\n→ what makes them say \"this one's different\"\n\nThen try them on your own work.\n\n#ProductManagement",
  f"Questions like these are built into ProductFlo.ai → {UTM_X}",
  "A notebook card titled 'Questions they ask' listing: Who is this actually for? What would make us stop? What happens when it fails? Is this one different? A sticky note says 'copy the questions, not the title'. Headline: Steal the questions. productflo.ai"),
 ("x-judgment-written-down", "Wed 6", "2027-01-06T19:00:00+05:30", "opinion",
  "Good judgment scales when it's written down.\n\nUntil then, it lives in one person's calendar.\n\n#ProductManagers",
  f"Make your team's thinking easier to share → {UTM_X}",
  "Headline: Judgment scales when it's written down. Subtext: Until then, it lives in one person's calendar. productflo.ai"),
 ("x-thread-vague-brief", "Wed 6", "2027-01-06T22:00:00+05:30", "thread",
  ["\"Make reporting easier.\"\n\nFive words. Three stakeholders. Three different projects.\n\nHow to decode a vague brief in 5 steps, before anyone opens a design file 🧵\n\n#UXDesign",
   "1. Underline the vague words.\n\n\"Easier\" and \"reporting\" both hide choices. Easier how? Which report? Circle every word two people could read differently.",
   "2. Ask who does the task, and why.\n\nWho builds the report? Who reads it? What do they do with it next? The person and the reason shape everything after.",
   "3. Find where it actually gets hard.\n\nCollecting the data? Checking it? Explaining it to a manager? The hard moment is where the project lives.",
   "4. Write each interpretation as its own problem.\n\nFaster exports. Clearer summaries. Fewer manual steps before the monthly review.\n\nThree sentences. Three different projects.",
   "5. Get one picked before the first sketch.\n\nThen the review judges the design against a choice, not against everyone's private version of the brief.\n\nBookmark this for your next kickoff."],
  f"Structure your next brief with guided questions → {UTM_X}",
  "Headline: Decode a vague brief in 5 steps. Subtext: 'Make reporting easier' is three projects, not one. productflo.ai"),
 ("x-roadmap-three-answers", "Thu 7", "2027-01-07T09:30:00+05:30", "tip",
  "Before the roadmap goes to leadership, give every line three answers:\n\n→ Which user problem?\n→ How does it fit where the product is heading?\n→ Why now, not next quarter?\n\nNo answers yet? Park the line until it has them.\n\n#ProductStrategy",
  f"Give every roadmap line a reason → {UTM_X}",
  "A roadmap card with three rows, Mobile app, Integrations hub, Usage-based pricing, and three columns, Problem, Direction, Why now, mostly filled with question marks. A sticky note says 'no answers? park it'. Headline: Three answers per line. productflo.ai"),
 ("x-roadmap-todo-list", "Thu 7", "2027-01-07T19:00:00+05:30", "opinion",
  "A roadmap without reasons is a to-do list with dates.\n\n#Roadmap",
  f"Put the why next to every line → {UTM_X}",
  "Headline: A roadmap without reasons is a to-do list with dates. Subtext: Put the why next to every line. productflo.ai"),
 ("x-take-ai-specs", "Thu 7", "2027-01-07T22:00:00+05:30", "take",
  "Our take: AI didn't make product specs worse.\n\nIt made weak thinking faster to publish.\n\nThe fix isn't banning the tool. It's reviewing the reasoning before the formatting.\n\n#AI",
  f"Thinking first, document second → {UTM_X}",
  "Headline: AI didn't break specs. It sped up weak ones. Subtext: Review the reasoning before the formatting. productflo.ai"),
 ("x-define-the-word", "Fri 8", "2027-01-08T09:30:00+05:30", "tip",
  "Try this before planning:\n\nAsk three teammates to define \"engagement\" in one sentence. Separately.\n\nCompare the answers out loud.\n\nThree definitions? You just found your first planning topic.\n\n#ProductManagement",
  f"Get your team to one definition → {UTM_X}",
  "Three cards defining 'engagement' differently: Product: opens the app weekly, Marketing: clicks the newsletter, Customer success: joins the onboarding call. A sticky note: 'which one are we measuring?'. Headline: Define the word first. productflo.ai"),
 ("x-same-word", "Fri 8", "2027-01-08T19:00:00+05:30", "opinion",
  "Half of what gets called \"misalignment\" is two people using the same word for different things.\n\n#ProductOps",
  f"Start with a shared definition → {UTM_X}",
  "Headline: Same word. Different meanings. Subtext: Half of 'misalignment' starts here. productflo.ai"),
 ("x-free-plan-idea-to-doc", "Fri 8", "2027-01-08T22:00:00+05:30", "promo",
  "Rough idea for 2027?\n\nProductFlo.ai takes it from there:\n1. Describe the idea\n2. Answer guided questions\n3. Review what's clear (and what isn't)\n4. Pick a template\n5. Generate the doc\n\nFree plan. Link in the reply 👇\n\n#Startups #ProductManagement",
  f"Start free → {UTM_X}",
  "Five stage cards in a column: 1 Ideation, 2 Brainstorming, 3 Insights, 4 Templates, 5 Reports, beside a note card reading 'rough idea for 2027'. Headline: From rough idea to first doc. Free plan. productflo.ai"),
 ("x-write-down-the-why", "Sat 9", "2027-01-09T20:30:00+05:30", "best-of",
  "Decisions age badly when nobody wrote down why.\n\nOne line each:\n→ what we knew\n→ what we chose\n→ what would change our mind\n\nFuture you will thank present you.\n\n#ProductManagement",
  f"Keep the reasoning with the work → {UTM_X}",
  "Headline: Write down the why while you still remember it. Subtext: What we knew. What we chose. What would change our mind. productflo.ai"),
 ("x-sunday-question", "Sun 10", "2027-01-10T20:30:00+05:30", "question",
  "What's one question you wish someone had asked before your last project started? 👇\n\n#ProductManagement",
  f"Ask it earlier next time → {UTM_X}",
  "Headline: One question you wish someone had asked. Subtext: Before your last project started. Tell us below. productflo.ai"),
]

FOUNDER = [
 ("founder-constraints-are-the-brief", "Tue 5", "2027-01-05T20:30:00+05:30", 57,
  "Constraints aren't the limit.", "They're the brief.",
  """Constraints are the most useful part of a design brief. Most briefs leave them out.

"Design a mobile approval flow" sounds clear. Then you learn the approver is on a small screen, on a patchy connection, with limited permissions and ten minutes before a meeting.

That isn't a limitation on the design. That is the design problem.

When constraints are missing, designers fill the gap with assumptions. A fast connection. A big screen. A user with time to think. The result looks great in review and struggles in real use.

Before the next brief goes out, I'd ask three questions:

1. What conditions does this experience have to survive?
2. Which requirements are genuine obligations, and which are habits?
3. Which limits have we simply assumed without checking?

The second question matters as much as the first. Some "constraints" are just the way a team has always worked. Those deserve a challenge, not a workaround.

Good constraints don't shrink the solution space. They point it somewhere useful.

Which constraint in your current brief deserves to be questioned?

#ProductDesign #UXDesign #ProductManagement"""),
 ("founder-same-questions-different-depth", "Wed 6", "2027-01-06T20:30:00+05:30", 66,
  "Same questions.", "Different depth.",
  """Not every decision deserves the same process.

A copy change, a new market bet and a permissions redesign carry very different risks. Yet many teams run all three through the same template, the same review and the same number of meetings.

The result is predictable. Small changes feel slow. Big bets feel under-examined, because the process was tuned for the average case.

Systematic doesn't have to mean identical. The habits can stay the same while the depth changes:

→ What do we actually understand about this situation?
→ Which options and consequences deserve a closer look?
→ What would make the next step responsible, not just finished?

For the copy change, those questions take five minutes. For the market bet, they might take weeks. Same questions, different depth.

What I'd keep consistent is the thinking, not the paperwork. Repeat the habits, adapt the activities, and a team can move fast where it's safe and slow down where it matters.

Which part of your process should change with the size of the decision?

#ProductManagement #ProductStrategy #Leadership"""),
 ("founder-rice-cant-fix-vague", "Thu 7", "2027-01-07T20:30:00+05:30", 38,
  "A RICE score can't fix", "a vague problem.",
  """A RICE score can't fix a vague problem.

The spreadsheet is complete. Impact: high. Confidence: medium. Effort: low. Everything has a number, so the ranking feels objective.

But look at what's being scored. "Improve onboarding." "Better search." "AI assistant." These are project names, not problems. Two people can score the same line while picturing completely different work.

Prioritisation models are useful. They make comparison explicit. What they can't do is supply the clarity the inputs were missing. A precise number attached to a fuzzy idea is still a fuzzy idea, just harder to argue with.

Before the next scoring session, I'd check three things:

1. Which user problem is each line actually about?
2. What supports our expectation of impact?
3. Where is our confidence honestly limited?

If a line can't answer the first question, it isn't ready to be scored.

Are you ranking shared problems, or different interpretations of the same project names?

#ProductManagement #Prioritization #ProductStrategy"""),
 ("founder-every-document-needs-a-job", "Fri 8", "2027-01-08T20:30:00+05:30", 131,
  "Every document", "needs a job.",
  """Before creating another product document, name the job it has to do.

Most teams don't have a documentation problem. They have an unused-documentation problem. Briefs nobody reopens. Research decks that never reach the decision they were meant for. A persona that describes someone the roadmap ignores.

Each artifact took real effort. Each one also asks for attention from the people expected to read it.

The fix isn't fewer documents for the sake of it. It's giving each one a clear job:

→ Who will use this?
→ What should it help them understand or decide?
→ Could an existing document do the job with an update?

A brief can focus a discussion. A prototype can test an interaction. A decision record can preserve why a choice was made. Each of those earns its place. A document created only because the template says so usually doesn't.

I'd rather see three artifacts a team actually uses than twelve that prove a process was followed.

Which document in your team actually gets used to make a decision?

#ProductManagement #ProductOps #Documentation"""),
]

IG_CAROUSEL_CAPTION = """"People leave because setup takes too long." 🤔

Plausible. Not proven. Here's how to turn a guess into a question you can investigate:

1️⃣ Write the belief down, word for word
2️⃣ Find the exact moment people stop
3️⃣ Ask what they're trying to do there
4️⃣ List another explanation that fits the same facts
5️⃣ Decide what evidence would tell them apart

A good question beats a confident guess.

🔗 Link in bio → productflo.ai
💾 Save this for your next discovery session.

#productdiscovery #productmanagement #userresearch #uxresearch #productflo"""

IG_SLIDES = [  # (l1, l2, sub, alt)
 ("“Setup takes", "too long.”", "A guess, not a finding. Turn it into a question in 5 steps →",
  "Slide 1: 'Setup takes too long.' A guess, not a finding. Turn it into a question in 5 steps."),
 ("1. Write it", "down.", "Word for word. A vague belief can't be tested. A sentence can.",
  "Slide 2: Step 1, write it down, word for word."),
 ("2. Find the", "moment.", "Where exactly do people stop?",
  "Slide 3: Step 2, find the moment. Where exactly do people stop?"),
 ("3. Ask what", "they're doing.", "What decision is the person making right there?",
  "Slide 4: Step 3, ask what they're doing at that moment."),
 ("4. Find another", "story.", "What else fits the same facts? Maybe it's trust, not time.",
  "Slide 5: Step 4, find another explanation that fits the same facts."),
 ("5. Tell them", "apart.", "What would you watch for to know which story is true?",
  "Slide 6: Step 5, decide what evidence would tell the explanations apart."),
 ("A good question", "beats a confident guess.", "Pick one belief your team treats as fact. Run it through the 5 steps.",
  "Slide 7: A good question beats a confident guess."),
 ("Save this", "for your next discovery.", "Follow @productfloai for more product thinking.",
  "Slide 8: Save this for your next discovery. Follow @productfloai."),
]

REELS = [  # day, dueAt, reel id, file, caption file, thumbnail offset ms
 ("Mon 4", "2027-01-04T19:30:00+05:30", "12", "12-dont-skip-the-explaination.mp4", "reel-12-dont-skip-the-explaination.md"),
 ("Wed 6", "2027-01-06T19:30:00+05:30", "c05", "c05-before-screen-set-the-context.mp4", "reel-c05-before-screen-set-the-context.md"),
 ("Fri 8", "2027-01-08T19:30:00+05:30", "14", "14-polished-work-unchecked-claim.mp4", "reel-14-polished-work-unchecked-claim.md"),
 ("Sat 9", "2027-01-09T20:30:00+05:30", "p04", "p04-ideas-are-everywhere.mp4", "reel-p04-ideas-are-everywhere.md"),
]
