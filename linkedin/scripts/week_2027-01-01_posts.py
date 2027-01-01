"""LinkedIn company-page posts for 7-13 Jan 2027, and writer for linkedin/posts/*.md.
Usage: python week_2027-01-01_posts.py <repo_root> [buffer_ids.json]
"""
import json, pathlib, sys

IMG = "images/2027-01-01/"
UTM = "https://productflo.ai/?utm_source=linkedin&utm_medium=social&utm_campaign=organic-2027h1"
FIRST_COMMENT = f"Try ProductFlo.ai free → {UTM}"

POSTS = [
 dict(date="2027-01-07", day="Thu", time="9:30 AM IST", due="2027-01-07T09:30:00+05:30", slug="roadmap-needs-reasons",
  bank=17, type="Industry take", persona="Enterprise PMs and product leads",
  media=IMG+"productflo-linkedin-roadmap-needs-reasons.png",
  alt="A 2027 roadmap card with three rows: Q1 Search improvements, Q2 New dashboard, Q3 AI assistant. A 'Why?' column beside them is empty except for question marks. Sticky notes: 'why these three, in this order?', 'evidence: ???' and a checklist 'per line: user problem, direction, why now'. Headline: Project names aren't reasons.",
  text='''January roadmap review. Slide 4.

Q1: Search improvements.
Q2: New dashboard.
Q3: AI assistant.

Clean. Sequenced. Colour-coded.

Then someone asks, "Why these three, in this order?" and the answer lives in four people's heads and a Slack thread from October.

A roadmap can show the sequence of work perfectly while hiding the reason for the investment.

"New dashboard" doesn't tell anyone which user is stuck, what they're stuck on, or why it matters this quarter instead of next.

Before the roadmap goes to leadership, give every line three answers:

→ Which user problem does this address?
→ How does it support where the product is heading?
→ What evidence says it deserves attention now?

If a line can't answer them, it isn't wrong. It just isn't ready yet.

A ROADMAP SHOULD EXPLAIN ITSELF.

That's the thinking we help teams structure at productflo.ai (link in the comments).

Which item on your roadmap would struggle to explain why it's there? 👇

#ProductManagement #ProductStrategy #Roadmap #ProductLeadership'''),

 dict(date="2027-01-08", day="Fri", time="6:30 PM IST", due="2027-01-08T18:30:00+05:30", slug="one-word-three-meanings",
  bank=6, type="Tip", persona="SaaS product teams",
  media=IMG+"productflo-linkedin-one-word-three-meanings.png",
  alt="A yellow sticky note reading 'ACTIVATION' with arrows to three cards: Product 'finished signup', Design 'reached first value', Sales 'converted to paid'. Below, a definition card with blanks: 'Activation = [which user] does [which action] by [which moment]'. A sticky note says 'same word, three roadmaps'. Headline: One word. Three meanings.",
  text='''Everyone in the meeting agreed: activation needs to improve.

Nobody noticed they meant three different things.

Product meant finishing signup.
Design meant reaching the first moment of value.
Sales meant converting to paid.

Same word. Three goals. Three very different roadmaps.

A small fix before your next planning session:

1. List the words your team uses most: activation, engagement, onboarding, retention.
2. Ask each person to define one in a single sentence, separately.
3. Compare the answers out loud.
4. Agree one definition: which user, which action, by which moment.
5. Write it at the top of the brief.

It feels pedantic. It's cheaper than discovering the gap in sprint review.

Shared language is part of shared product thinking. Getting a team to one definition is what productflo.ai is built to help with (link in the comments).

Which word means something different to each team in your company? 👇

#SaaS #ProductManagement #ProductOps #Alignment'''),

 dict(date="2027-01-11", day="Mon", time="6:30 PM IST", due="2027-01-11T18:30:00+05:30", slug="prd-comes-last",
  bank=88, type="Promotion", persona="Startup founders",
  media=IMG+"productflo-linkedin-prd-comes-last.png",
  alt="On the left, a document titled 'PRD v1' covered with sticky notes asking 'who is this for?', 'what's hard today?' and 'which assumption?'. On the right, the ProductFlo.ai flow: 1 Ideate, 2 Brainstorm, 3 Summarise marked 'thinking', then 4 Select Template, 5 Generate marked 'output', with a 'free plan' sticky. Headline: The PRD comes last.",
  text='''"Generate a PRD for this."

Easy enough. Plenty of tools can produce eight pages that look like a PRD in seconds.

The hard part is what those pages should say.
Who is this for?
What's difficult for them today?
Which assumption are we betting on?

Skip those, and you get a confident document about a product nobody has thought through yet.

That's why ProductFlo.ai puts the thinking first:

1. Ideate: describe the idea in plain words.
2. Brainstorm: guided questions surface what's still missing.
3. Summarise: pull together what you've worked out.
4. Select Template: pick the output your next step actually needs. Maybe a PRD. Maybe something smaller.
5. Generate: the document, built on that thinking.

The document comes last. On purpose.

Founders: the free plan is enough to run one real idea through it at productflo.ai

What do you wish you'd clarified before writing your last spec? 👇

#Startups #Founders #ProductManagement #PRD'''),

 dict(date="2027-01-12", day="Tue", time="9:30 AM IST", due="2027-01-12T09:30:00+05:30", slug="carousel-saw-vs-think",
  bank=22, type="Tip (carousel)", persona="Students and career pivoters",
  media=IMG+"productflo-linkedin-carousel-saw-vs-think.pdf",
  doc_title="Observation or interpretation? 5 steps",
  slides=IMG+"carousel-saw-vs-think/",
  alt="9-slide carousel. Hook: they opened a spreadsheet; is that a finding? The trap: 'users need to compare options' glues what we saw to what we think. Steps: write what you saw; write what you think it means, separately; list other explanations; ask what would tell them apart; decide only what the evidence supports. A two-column SAW / THINK recap and a CTA for productflo.ai.",
  text='''In a research session, a participant stops, opens a spreadsheet and starts copying numbers across.

Someone writes in the notes: "Users need to compare options side by side."

That sentence feels like a finding. It's two things glued together.

What we saw: they switched to a spreadsheet.
What we think it means: they need to compare options.

Maybe. Or they didn't trust the numbers on screen. Or their manager wants everything in a spreadsheet anyway.

If you're learning product or UX research, this is one of the most useful habits to build: keep observations and interpretations in separate columns.

Swipe for the 5-step version 👉

It's the kind of structured thinking we're building productflo.ai around (link in the comments).

Save it for your next round of interview notes.

What's an observation you once mistook for a finding? 👇

#UXResearch #ProductDiscovery #CareerSwitch #ProductManagement'''),

 dict(date="2027-01-13", day="Wed", time="6:30 PM IST", due="2027-01-13T18:30:00+05:30", slug="too-busy-isnt-a-brief",
  bank=54, type="Industry take", persona="UX/design agencies",
  media=IMG+"productflo-linkedin-too-busy-isnt-a-brief.png",
  alt="A dashboard mock-up crowded with tiles, with a client comment bubble: 'feels too busy'. Beside it, a card titled 'Agree before the review': 1. What is the user trying to do here? 2. What should they notice first? 3. What evidence shapes the hierarchy? Sticky notes: 'busy for whom?' and 'round 3: now it feels empty'. Headline: Too busy isn't a brief.",
  text='''Design review, round two.

The client looks at the dashboard mock and says, "It feels too busy."

The team nods. Someone removes two cards.

Round three: "Now it feels a bit empty."

"Too busy" isn't wrong. It's feedback without a job to measure it against.

A screen can be dense and work well, if the person needs to compare a lot at once. It can be sparse and fail, if the one number they came for is missing.

So before the next review, agree the basis for feedback:

→ What is the user trying to do on this screen?
→ What do they need to notice first, second, third?
→ What evidence shapes the current hierarchy?

Then "too busy" becomes "overdue invoices should come before the monthly totals." That's feedback a designer can act on, and a scope conversation an agency can have.

Specific feedback needs a specific purpose. Writing that purpose down is what productflo.ai helps teams do (link in the comments).

What would make your next design review less about taste? 👇

#UXDesign #DesignAgency #DesignCritique #ProductDesign'''),
]

def write(root, ids):
    out = pathlib.Path(root) / "linkedin/posts"
    for p in POSTS:
        lines = [f"# LinkedIn — {p['day']} {p['date']}, {p['time']}", "",
                 "- Channel: Productflo ai company page",
                 f"- Type: {p['type']}", f"- Persona: {p['persona']}",
                 f"- Source: 135-draft bank, post #{p['bank']} (rewritten)",
                 f"- Characters: {len(p['text'])}"]
        if p["media"].endswith(".pdf"):
            lines += [f"- Document (PDF carousel): `{p['media']}`", f"- Document title: {p['doc_title']}",
                      f"- Slides: `{p['slides']}`", f"- Document description: {p['alt']}"]
        else:
            lines += [f"- Image: `{p['media']}`", f"- Alt text: {p['alt']}"]
        lines += [f"- First comment: {FIRST_COMMENT}",
                  f"- Buffer post ID: {ids.get(p['slug'], 'TBD')}", "", "## Post text", "", p["text"], ""]
        (out / f"{p['date']}-{p['slug']}.md").write_text("\n".join(lines))

if __name__ == "__main__":
    for p in POSTS:
        n = len(p["text"]); caps = [l for l in p["text"].splitlines() if l.isupper() and len(l) > 10]
        tags = [w for w in p["text"].split() if w.startswith("#")]
        print(p["date"], p["slug"], n, "caps:", len(caps), "tags:", len(tags), "OK" if 600 <= n <= 1300 else "LENGTH!")
    ids = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
    write(sys.argv[1], ids)
