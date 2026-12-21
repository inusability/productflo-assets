"""LinkedIn company-page posts for 22-29 Dec 2026, and writer for linkedin/posts/*.md.
Usage: python week_2026-12-21_posts.py <repo_root> [buffer_ids.json]
"""
import json, pathlib, sys

IMG = "images/2026-12-21/"
UTM = "https://productflo.ai/?utm_source=linkedin&utm_medium=social&utm_campaign=organic-2027h1"
FIRST_COMMENT = f"Try ProductFlo.ai free → {UTM}"

POSTS = [
 dict(date="2026-12-22", day="Tue", time="9:30 AM IST", due="2026-12-22T09:30:00+05:30", slug="blocked-ticket-unmade-decision",
  bank=16, type="Industry take", persona="Enterprise PMs and project/delivery managers",
  media=IMG+"productflo-linkedin-blocked-ticket-unmade-decision.png",
  alt="A ticket card APPR-214 'Approval flow: reject & resubmit' marked BLOCKED for 9 days, with its estimate and due date crossed out twice. Comments: Dev: still waiting on a decision on rejections. PM: can we add another dev to speed it up? Dev: it's not a capacity thing. Sticky notes ask: who can approve this? Can it be undone? What if it's rejected halfway? Headline: Not a slow team. An unmade decision.",
  text='''The ticket has said "Blocked" since last Tuesday.

At standup someone asks, "Any blockers?"
Engineering says, "Still waiting on a decision."
Someone suggests adding another developer.

Here's the uncomfortable bit: a lot of delivery problems aren't delivery problems.

They're product questions nobody has answered yet.

Who is allowed to approve this?
What happens if a request is rejected halfway through?
Can the action be undone?

No amount of velocity fixes an unmade decision. The estimate keeps moving because the scope keeps moving, because the question is still open.

Before you ask the team to go faster, ask three things:

→ What question is actually unresolved?
→ Who owns the answer?
→ What do they need to decide this week?

Sometimes the fastest way to unblock engineering is a short meeting with the one person who can decide.

AN UNMADE DECISION LOOKS A LOT LIKE A SLOW TEAM.

We write about structured product thinking at productflo.ai (link in the comments).

Which ticket on your board is really waiting for a product answer? 👇

#ProductManagement #ProjectManagement #Agile #Leadership'''),

 dict(date="2026-12-23", day="Wed", time="6:30 PM IST", due="2026-12-23T18:30:00+05:30", slug="make-it-intuitive",
  bank=53, type="Tip", persona="UX/design agencies",
  media=IMG+"productflo-linkedin-make-it-intuitive.png",
  alt="A design file named Approvals_v6_FINAL_final.fig next to a client message sent Friday 5:47 PM: 'Love the direction! Can we just make it more intuitive?' Sticky notes reply: intuitive... for doing what? And what if they get it wrong? Headline: Make it intuitive. For which task?",
  text='''The feedback arrived at 5:47 PM on a Friday:

"Love the direction! Can we just make it more intuitive?"

Every designer has received some version of this.

The trouble is that "intuitive" isn't a property of a screen. It's a match between a screen and a task. And nobody has described the task yet.

Before the next round of pixels, get answers to three questions:

1. What should someone be able to do confidently here?
2. What do they need to know at that exact moment?
3. What happens when they get it wrong, and can they recover?

An approval screen where a mistake costs money needs different design from a settings toggle nobody will ever regret.

Once those answers exist, "intuitive" stops being a vibe and becomes something you can review against.

For agencies, it also gives client feedback something firmer than taste to push on. Agree on the task first, then debate the layout.

This kind of framing is what productflo.ai is built around (link in the comments).

What's the vaguest design feedback you've ever been handed? 👇

#UXDesign #ProductDesign #DesignAgency #UXStrategy'''),

 dict(date="2026-12-24", day="Thu", time="9:30 AM IST", due="2026-12-24T09:30:00+05:30", slug="notes-app-to-plan",
  bank=101, type="Promotion", persona="SaaS product teams",
  media=IMG+"productflo-linkedin-notes-app-to-plan.png",
  alt="A phone notes list with half-written entries: 'app idea??', 'onboarding thing (fix??)', 'B2B version of this', 'pricing?? figure out', 'rename app (again)'. An arrow points to the ProductFlo.ai flow: 1 Ideate, 2 Brainstorm, 3 Summarise, 4 Select Template, 5 Generate, with a 'free plan' sticky note. Headline: From notes app to a real plan.",
  text='''There's a note on your phone titled "app idea??"

It's from March. It has no additional text.

A lot of good ideas stall right there. Not because they're bad, but because "I'll write it up properly later" never quite arrives.

You don't need a finished spec to start. You need three sentences:
• Who is the person?
• What are they trying to get done?
• What's hard about it today?

In ProductFlo.ai, that's the Ideate step. Describe the idea in plain words, then:

→ Brainstorm: guided questions surface what you haven't explained yet
→ Summarise: see what's clear and what's still an assumption
→ Select Template: pick the output your next step actually needs
→ Generate: get the document, built on the thinking you just did

Rough idea in. Structured plan out.

The free plan is enough to try it on something real. Quiet week before the new year? Good time to dust one off at productflo.ai

What's the oldest idea sitting in your notes app? 👇

#ProductManagement #SaaS #ProductStrategy #Startups'''),

 dict(date="2026-12-28", day="Mon", time="6:30 PM IST", due="2026-12-28T18:30:00+05:30", slug="assumption-cost-grows",
  bank=32, type="Industry take", persona="Startup founders",
  media=IMG+"productflo-linkedin-assumption-cost-grows.png",
  alt="A whiteboard from week 1 with one yellow sticky note, 'customers pay per seat', and a handwritten note 'peel off anytime'. Next to it, labelled '6 months later', four locked cards: billing logic, permissions model, pricing page, 3 customer contracts. Headline: Cheap on a sticky. Costly in production.",
  text='''On the whiteboard, "customers pay per seat" is one sticky note.

You can peel it off in a second.

Six months later, that same assumption lives in your billing logic, your permissions model, your pricing page and a handful of customer contracts.

Same idea. Very different cost to change your mind.

Founders are right to love speed. But the cheapest time to be wrong is before anything is built.

So before the build starts, pressure-test the assumptions that get pricier with every sprint:

→ What must be true for this to create value?
→ Which constraint could make the approach impractical?
→ What becomes hard to undo once customers depend on it?

You won't remove every risk. You don't need to. You just need to know which ones you're carrying on purpose.

Moving fast is great. Moving fast on an assumption nobody checked just sends the bill to later.

We help teams do this thinking before the build at productflo.ai (link in the comments).

Which assumption in your product turned out hardest to change? 👇

#Startups #Founders #ProductStrategy #MVP'''),

 dict(date="2026-12-29", day="Tue", time="9:30 AM IST", due="2026-12-29T09:30:00+05:30", slug="carousel-assumption-to-question",
  bank=35, type="Tip (carousel)", persona="Students & career pivoters",
  media=IMG+"productflo-linkedin-carousel-assumption-to-question.pdf",
  slides=IMG+"carousel-assumption-to-question/",
  doc_title="Turn an assumption into a question in 5 steps",
  alt="9-slide carousel. Hook: 'People leave because setup takes too long' is a guess, not a finding. Steps: write it down word for word; find the moment people stop; ask what they're trying to do there; find another explanation; decide what evidence would tell them apart. Before/after example and a CTA for productflo.ai.",
  text='''"People leave because setup takes too long."

Every product team has a sentence like this. It sounds like a finding. It's actually a guess.

Turning a guess into something you can investigate is one of the most useful skills in product work. It's also one of the easiest to practise if you're moving into product.

Swipe through the 5 steps 👉

1. Write the belief down, word for word
2. Find the moment it describes
3. Ask what the person is trying to do there
4. Come up with another explanation that fits
5. Decide what evidence would tell the two apart

No research budget needed. Just better questions.

Practising problem framing? productflo.ai is built to make this kind of structured thinking easier to start (link in the comments).

Save this for your next planning session.

What's one assumption your team treats as a fact? 👇

#ProductManagement #CareerSwitch #ProductDiscovery #UXResearch'''),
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
