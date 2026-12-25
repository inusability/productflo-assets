"""LinkedIn company-page posts for 30 Dec 2026 - 6 Jan 2027, and writer for linkedin/posts/*.md.
Usage: python week_2026-12-25_posts.py <repo_root> [buffer_ids.json]
"""
import json, pathlib, sys

IMG = "images/2026-12-25/"
UTM = "https://productflo.ai/?utm_source=linkedin&utm_medium=social&utm_campaign=organic-2027h1"
FIRST_COMMENT = f"Try ProductFlo.ai free → {UTM}"

POSTS = [
 dict(date="2026-12-30", day="Wed", time="6:30 PM IST", due="2026-12-30T18:30:00+05:30", slug="ai-fast-to-generate",
  bank=79, type="Industry take", persona="SaaS product teams",
  media=IMG+"productflo-linkedin-ai-fast-to-generate.png",
  alt="A demo card for 'write a product brief' with a badge 'Generated in 0:11'. Below it, a timeline of the whole path to a usable answer: Gather inputs, a tiny Gen segment, Review, and Fix the wrong section, captioned 'that user need is made up'. Sticky notes: 'the demo only timed this bit' and 'fast to generate is not fast to use'. Headline: Fast to generate. Slow to use.",
  text='''The demo clocked it at 11 seconds.

Prompt in, product brief out. Everyone in the room nodded.

Nobody timed the rest:
the hour someone spent pulling together the right inputs,
the review that caught a user need nobody had evidence for,
the rewrite of the section that answered the wrong question.

That's the part of AI productivity that rarely makes the slide.

Generation time is the easiest number to measure. On its own, it's also the least useful.

If you want to know whether AI is saving your team time, measure the whole path to a usable answer:

→ How much preparation did the task need?
→ How much review and correction did the output need?
→ Did the result help someone take the next step?

A draft in 11 seconds that needs an afternoon of fixing isn't fast. It's just early.

FAST TO GENERATE ISN'T THE SAME AS FAST TO USE.

That's why we put the thinking before the output at productflo.ai (link in the comments).

What does your team count when it measures AI productivity? 👇

#AI #ProductManagement #SaaS #ProductOps'''),

 dict(date="2026-12-31", day="Thu", time="9:30 AM IST", due="2026-12-31T09:30:00+05:30", slug="find-the-disagreement",
  bank=10, type="Tip", persona="Enterprise PMs and product leads",
  media=IMG+"productflo-linkedin-find-the-disagreement.png",
  alt="A calendar for the next two weeks with four recurring meetings: Alignment: Project Atlas, Atlas alignment (cont.), Atlas sync re-align, Atlas alignment v4. Beside it, a card titled 'Answer separately, in writing': 1. What problem, for whom? 2. What evidence? 3. Which trade-off won't you make? Sticky notes: 'oh. Different problems.', 'Sales: deals', 'Support: tickets'. Headline: Skip meeting #5. Find the disagreement.",
  text='''It's the fourth alignment meeting about the same initiative.

Same slides. Same people. Same debate. Same "let's take this offline."

When a topic keeps coming back, more discussion usually isn't the fix. Finding the actual disagreement is.

Before you book the next one, try this. Ask each stakeholder to answer three questions in writing, separately:

1. What problem are we solving, and for whom?
2. What evidence are you relying on?
3. Which trade-off are you not willing to make?

Then put the answers side by side.

Often people agree on the goal but are looking at different evidence. Or they're describing two different problems with the same name. Or there's one trade-off nobody has been asked to decide.

Now the next meeting has a job: settle that one thing.

Not a bad resolution for 2027: fewer alignment meetings, sharper ones.

More on structured product thinking at productflo.ai (link in the comments).

What is your team actually trying to align on right now? 👇

#ProductManagement #Leadership #Stakeholders #ProjectManagement'''),

 dict(date="2027-01-04", day="Mon", time="6:30 PM IST", due="2027-01-04T18:30:00+05:30", slug="one-idea-three-products",
  bank=102, type="Promotion", persona="Startup founders",
  media=IMG+"productflo-linkedin-one-idea-three-products.png",
  alt="A yellow sticky note reading 'a tool for freelancers' with an arrow to three cards: Designer chasing estimate approvals, Consultant tracking client sign-offs, Writer following up unpaid invoices. A handwritten note asks 'which freelancer? which task?'. On the right, the ProductFlo.ai flow: 1 Ideate, 2 Brainstorm (highlighted), 3 Summarise, 4 Select Template, 5 Generate, with a 'free plan' sticky. Headline: One idea. Three products.",
  text='''"A tool for freelancers."

It's a great first line. It's a terrible spec.

A designer chasing estimate approvals, a consultant tracking client sign-offs and a writer following up on unpaid invoices are all freelancers. They need three different products.

Most early ideas start this broad. That's fine. The trouble starts when you build before you narrow.

That's the job of the first two steps in ProductFlo.ai:

→ Ideate: describe the idea in plain words. The person, the task, what's hard today.
→ Brainstorm: guided questions push on the parts that are still vague. Which freelancer? Which recurring task? How do they handle it now?

Then Summarise what's clear, Select the Template your next step needs, and Generate the document on top of that thinking.

New year, new idea? Narrow it before you build it. The free plan is enough to try it on something real at productflo.ai

Which part of your current idea is still too broad? 👇

#Startups #Founders #ProductStrategy #Entrepreneurship'''),

 dict(date="2027-01-05", day="Tue", time="9:30 AM IST", due="2027-01-05T09:30:00+05:30", slug="carousel-decode-vague-brief",
  bank=44, type="Tip (carousel)", persona="UX/design agencies",
  media=IMG+"productflo-linkedin-carousel-decode-vague-brief.pdf",
  slides=IMG+"carousel-decode-vague-brief/",
  doc_title="Decode a vague brief in 5 steps",
  alt="9-slide carousel. Hook: 'Make reporting easier' is 5 words and 3 different projects. The trap: ops lead, finance and accounts each mean something different. Steps: underline the vague words; ask who does the task and why; find where it gets hard; split it into separate problems; get one picked before you sketch. Before/after example and a CTA for productflo.ai.",
  text='''"Make reporting easier."

Five words in a client brief. Three stakeholders. Three different projects.

One wants faster exports. One wants clearer summaries. One wants fewer manual steps before the monthly review.

Design before decoding that phrase, and the first review becomes the place where everyone finds out they meant different things.

Swipe for a 5-step way to decode a vague brief 👉

1. Underline the vague words
2. Ask who does the task, and why
3. Find where it actually gets hard
4. Write each interpretation as its own problem
5. Get one picked before the first sketch

For agencies, this also turns scope conversations from taste into choices.

Structured briefs like this are what productflo.ai is built to help with (link in the comments).

Save it for your next kickoff.

Which phrase in a brief has caused you the most rework? 👇

#UXDesign #DesignAgency #ProductDesign #ClientManagement'''),

 dict(date="2027-01-06", day="Wed", time="6:30 PM IST", due="2027-01-06T18:30:00+05:30", slug="learnable-questions",
  bank=63, type="Industry take", persona="Students & career pivoters",
  media=IMG+"productflo-linkedin-learnable-questions.png",
  alt="A notes app page titled 'Questions the senior PM asks' with a checklist: Who is this actually for? What if the approver is on leave? What would make us stop? What happens when it fails? Is this one different? Why? Sticky notes: 'not talent. a habit.', 'try them on my own work', 'steal these'. Headline: Their secret? Learnable questions.",
  text='''Every team has that one person.

In planning, they ask the question nobody else thought of. "Who is this actually for?" "What if the approver is on leave?" "What would make us stop?"

Then they're away for two weeks, and familiar work suddenly feels harder.

If you're moving into product, here's the encouraging part: that person's edge usually isn't talent. It's a set of questions they've learned to ask.

And questions can be learned.

Next time you're in the room with someone like that, notice:

→ Which questions do they ask, and when?
→ What examples do they reach for?
→ When do they say "this one's different"?

Write them down. Try them on your own work. That's how judgment starts to transfer.

For teams, the lesson runs the other way: if your best thinking lives in one person's head, put it somewhere others can find it.

We're building productflo.ai to make structured thinking easier to pick up (link in the comments).

What's the best question a senior colleague taught you? 👇

#CareerSwitch #ProductManagement #CareerGrowth #LearningAndDevelopment'''),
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
