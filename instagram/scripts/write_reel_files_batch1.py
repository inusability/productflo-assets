"""Batch 1 Instagram Reels: order, captions and file paths. Writes instagram/posts/*.md and a review sheet."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])
TAGS_A = "#productmanagement #productthinking #startups #productdesign #productflo"

REELS = [
 ("01", "and_idea_needs_a_next_step", "Product Thinking", False,
  """An idea isn't a plan. It needs a next step. 💡

Before you build anything, ask three things:
→ Who is it for?
→ What matters to them?
→ What's still missing?

Then turn the biggest unknown into one clear question, like "Where do people lose progress?" instead of "We need a better experience."

Got an idea sitting in your notes app? Start there.

🔗 Link in bio → productflo.ai
💾 Save this for your next idea.

#productmanagement #productthinking #startups #ideas #productflo"""),
 ("02", "a_feature_request_is_the_starting_point", "Discover", False,
  """"Can you add a dashboard?" 📊

That's not the requirement. It's the starting point.

Ask what they're actually trying to do:
→ compare progress?
→ spot a delay?
→ choose an action?

Then find where the task breaks down today. The answer might be a dashboard, or something much simpler.

Investigate the need behind the request.

🔗 Link in bio → productflo.ai
💾 Save this for your next feature request.

#productmanagement #productdiscovery #uxdesign #startups #productflo"""),
 ("04", "ai_can_offer_more_possibilities", "AI + Product Thinking", False,
  """AI can give you 10 options in 10 seconds. 🤖

A useful option still needs a reason to pursue it.

Before you pick one, sort what you have:
✅ Observed
🤔 Assumed
❓ Still unknown

Then ask: what evidence would make this option credible?

Use the summary as a review point. Read it, challenge it, refine it. Choose with evidence in view.

🔗 Link in bio → productflo.ai

#aitools #productmanagement #productthinking #ai #productflo"""),
 ("05", "make_the_problem_specific_enough_to_use", "Define", False,
  """"Improve onboarding." 🤷

Too vague to act on. Make it specific:

1️⃣ Who is getting stuck? First-time users, after account setup.
2️⃣ What happens? They can't tell what to do next.
3️⃣ What's the consequence? Write it down, so the team knows why it matters.

Now the team has a shared starting point, not five different versions of "onboarding".

ProductFlo's template library has a problem statement template for exactly this.

🔗 Link in bio → productflo.ai

#productmanagement #problemsolving #uxdesign #startups #productflo"""),
 ("06", "before_choosing_the_template", "Education", False,
  """Before choosing a template, know what the output needs to help you do. 📄

Three quick checks:
01 Purpose: what is it for?
02 Audience: who will use it?
03 Decision: what will it help them decide?

Separate what's known from what's assumed. Then choose the smallest useful output: one good brief beats a folder full of documents.

Choose the output with a purpose.

🔗 Link in bio → productflo.ai
💾 Save this before your next planning doc.

#productmanagement #productthinking #documentation #startups #productflo"""),
 ("08", "design_starts_before_first_screen", "Design", False,
  """Design starts before the first screen. 🎨

Set the conditions first:
01 Task: what does the person need to do?
02 Context: small screen? limited attention?
03 Constraints: what must the flow respect?

A constraint should change a decision. "Limited attention" → one clear next action.

Bring that context into a design brief before you open Figma.

🔗 Link in bio → productflo.ai
💾 Save this pre-design check.

#uxdesign #productdesign #uidesign #designthinking #productflo"""),
 ("09", "review_the_thinking_before_the_output", "ProductFlo / Insights", False,
  """Review the thinking before the output. 🧠

Use the summary as a checkpoint:
01 Evidence: what is supported?
02 Assumptions: what still needs checking?
03 Questions: what is still missing?

Then match the template to the next decision. Need to understand the audience? Start with a persona draft.

Choose what helps the team move forward, not just what fills the folder.

🔗 Link in bio → productflo.ai

#productmanagement #productthinking #aitools #startups #productflo"""),
 ("10", "a_decision_should_carry_its_reasoning", "Strategic POV", False,
  """A decision should carry its reasoning. 🧭

Help the next person understand how the team got there:
→ the evidence
→ the trade-offs
→ the open questions

Record what you chose, why, and what would make you revisit it.

ProductFlo's template library includes a Decision Log for exactly this.

Leave reasoning the team can revisit.

🔗 Link in bio → productflo.ai
💾 Save this decision-record check.

#productmanagement #leadership #decisionmaking #startups #productflo"""),
 ("11", "more_task_not_more_direction", "Product Thinking", True,
  """More tasks. Not more direction. 📋

A longer backlog doesn't tell you what matters.

Before ranking features, name the outcome:
→ Who needs to make progress?
→ What should change?
→ Which request actually supports it?

Example: help a new teammate complete their first task, instead of adding another dashboard.

Clarify before ranking. Audience first. Problem next.

🔗 Link in bio → productflo.ai

#productmanagement #prioritization #productthinking #startups #productflo"""),
 ("12", "dont_skip_the_explaination", "Discovery", True,
  """Don't skip the explanation. 🔍

Same update, copied into three different tools. That's an observation, not an answer.

There could be three reasons:
→ missing context
→ different audiences
→ a broken handoff

Investigate before deciding. Go back to real people.

Observe. Explain. Check.

🔗 Link in bio → productflo.ai
💾 Save this discovery habit.

#productdiscovery #userresearch #productmanagement #uxresearch #productflo"""),
 ("13", "same_idea_same_meaning", "ProductFlo", True,
  """Same idea. Same meaning? 🔁

Ideas drift as they move through a team. By the final summary, the problem may have quietly changed.

A simple continuity check:
→ Same audience?
→ Same problem?
→ Has an assumption become a requirement?

If the meaning has drifted, clarify before choosing what to build.

Keep the problem in view.

🔗 Link in bio → productflo.ai

#productmanagement #productthinking #teamwork #startups #productflo"""),
 ("14", "polished_work_unchecked_claim", "AI", True,
  """Polished words. Unchecked claims. ✨

A polished AI draft can still hide a weak claim.

Quick review check:
1️⃣ Find the most important claim
2️⃣ Trace it to a source
3️⃣ Label what's uncertain

Watch for words like "always", "proven" and "guaranteed". A possibility is not a fact.

Review before you act. Keep the claim honest.

🔗 Link in bio → productflo.ai
💾 Save this for your next AI draft.

#aitools #productmanagement #ai #criticalthinking #productflo"""),
 ("15", "two_option_one_outcome", "Define", True,
  """Two options. One outcome. ⚖️

Two good ideas can compete for the same goal. Make the comparison fair.

Goal: help teammates finish setup.
Option A: a setup checklist.
Option B: another dashboard.

Ask of each:
→ Does it address the obstacle?
→ Is it supported by evidence?
→ Is it worth the effort to test?

Return to the problem, then choose the next test.

🔗 Link in bio → productflo.ai

#productmanagement #decisionmaking #productthinking #startups #productflo"""),
 ("16", "not_every_note_is_evidence", "Education", True,
  """Not every note is evidence. 📝

Before your next product discussion, sort your notes:

✅ Evidence: what you actually observed. "Stopped at the setup screen."
🤔 Assumption: an explanation to check. "The instructions confused them."
❓ Open question: what you still need to ask. "What stopped you here?"

Keep the labels visible while you review.

🔗 Link in bio → productflo.ai
💾 Save this note-sorting habit.

#productdiscovery #userresearch #uxresearch #productmanagement #productflo"""),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    sheet = ["# Instagram Reels — batch 1 (14 videos)", "",
             "Series A = numbered 01–10 / 10 (silent; 03 and 07 not yet received). Series B = numbered 11–16 (with audio).", ""]
    for num, slug, theme, audio, cap in REELS:
        path = f"videos/reels/{num}-{slug.replace('_', '-')}.mp4"
        md = f"""# Instagram Reel {num} — {theme}

- Video: `{path}`
- Series number in video: {num}
- Audio: {'yes' if audio else 'none (silent)'}
- Caption characters: {len(cap)}
- Scheduled: (not yet)
- Buffer post ID: (not yet)

## Caption

{cap}
"""
        (OUT / f"reel-{num}-{slug.replace('_', '-')}.md").write_text(md)
        sheet += [f"## {num} · {theme} · {'audio' if audio else 'silent'}", "", cap, "", "---", ""]
    pathlib.Path(sys.argv[2]).write_text("\n".join(sheet))
    print(len(REELS), "reels written")
