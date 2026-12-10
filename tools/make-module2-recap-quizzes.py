# Builds the four Module 2 recap quizzes from the 1C quiz template.
# Run: python3 evaluations/make-module2-recap-quizzes.py  (writes evaluations/2A..2D-recap-quiz.html)
import json, re, pathlib, random

HERE = pathlib.Path(__file__).parent
tpl = (HERE / "1C-recap-quiz.html").read_text()

def src(url, label):
    return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'

COURSE = "Course material, Module 2 (Budeezy is fictional)"

QUIZZES = {
 "2A": dict(
  title="Module 1 Recap", eyebrow="UX writing · ETIB, USJ · Session 2A", h1="What we learned in Module 1",
  intro="6 questions on writing, structure, accessibility and inclusive language from Module 1. Pick one answer per question: you'll see straight away if it's right, and why. It takes about 5 minutes.",
  qs=[
   dict(context="You write a Budeezy notification about a change to fees.", ask="With the inverted pyramid, what comes first?",
        options=["The background to the change", "What changes for the user, and when", "A friendly greeting", "The legal reference"], correct=1,
        why="<b>Inverted pyramid:</b> start with what matters most to the reader, then add the details. Many people read only the first lines.",
        source=src("https://www.nngroup.com/articles/inverted-pyramid/", "NN/g, Inverted Pyramid: Writing for Comprehension")),
   dict(context="Three links on a Budeezy help page all say “Read more”.", ask="Why is this a problem?",
        options=["The links are too short to tap", "Out of context, nobody can tell where each link goes", "Links should always be buttons", "“Read more” is too informal"], correct=1,
        why="<b>Link purpose:</b> screen reader users often jump from link to link. Name the destination, such as “How budgets work”.",
        source=src("https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html", "W3C, Understanding 2.4.4 Link Purpose (In Context)")),
   dict(context="On the budget screen, overspending is shown only by a red bar.", ask="What is the best fix?",
        options=["Use a darker red", "Add words, such as “€62 over budget”", "Make the bar flash", "Add a legend at the bottom of the screen"], correct=1,
        why="<b>Use of colour:</b> colour can't be the only way to show information. Words work for everyone, including people who don't see the red.",
        source=src("https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html", "W3C, Understanding 1.4.1 Use of Color")),
   dict(context="A padlock icon sits next to the heading “Your connection is secure”.", ask="What alt text should the icon have?",
        options=["alt=\"padlock\"", "alt=\"icon\"", "alt=\"\" (empty: the heading already says it)", "No alt attribute"], correct=2,
        why="<b>Decorative image:</b> when the text next to it already says the same thing, an empty alt stops screen readers repeating it.",
        source=src("https://www.w3.org/WAI/tutorials/images/decorative/", "W3C WAI, Decorative Images")),
   dict(context="Someone types €50,000 in the monthly budget field. The error says: “Value out of range.”", ask="Which rewrite is best?",
        options=["“Invalid input.”", "“Error: amount too high.”", "“Enter an amount between €1 and €10,000.”", "“Oops! That didn't work.”"], correct=2,
        why="<b>Helpful error messages:</b> say what went wrong and how to fix it, in the user's words.",
        source=src("https://www.nngroup.com/articles/error-message-guidelines/", "NN/g, Error-Message Guidelines")),
   dict(context="A Budeezy feature lets users share a budget with someone else.", ask="Which button label is inclusive?",
        options=["“Add your husband's account”", "“Add your wife's account”", "“Add a partner's account”", "“Add your spouse's account”"], correct=2,
        why="<b>Describe the task, not the person:</b> don't assume gender or marital status.",
        source=src("https://learn.microsoft.com/en-us/style-guide/bias-free-communication", "Microsoft Writing Style Guide, Bias-free communication (CC BY 4.0)")),
  ]),
 "2B": dict(
  title="Session 2A Recap", eyebrow="UX writing · ETIB, USJ · Session 2B", h1="What we learned in 2A",
  intro="6 questions on process discovery, stakeholders and requirements from Monday. Pick one answer per question: you'll see straight away if it's right, and why. It takes about 5 minutes.",
  qs=[
   dict(context="In research, users asked: “Can Budeezy move my money?” The notes went into a folder.", ask="When should this question shape the words on the Connect your bank screen?",
        options=["In Discover and Define, before the mock-up", "One week before launch, when Legal reviews", "After launch, when Support gets tickets", "Never: it's a research question, not a writing question"], correct=0,
        why="<b>Words are decided early:</b> what users worry about belongs in the brief, before anyone draws the screen.",
        source=src("https://www.designcouncil.org.uk/our-resources/the-double-diamond/", "Design Council, The Double Diamond")),
   dict(context="For the cancel flow, Legal has a lot of power over the result and a strong interest in it.", ask="How do you work with Legal?",
        options=["Keep them informed by email", "Monitor them", "Manage them closely: involve them early and often", "Keep them satisfied, but don't involve them"], correct=2,
        why="<b>Power/interest grid:</b> high power and high interest means you manage closely.",
        source=src("https://www.nngroup.com/articles/stakeholder-analysis/", "NN/g, Stakeholder Analysis for UX Projects")),
   dict(context="In an interview, the Product lead keeps saying “our churn-save flow”.", ask="What do you do?",
        options=["Use “churn-save flow” in the app", "Ask them to explain it in their own words, and note how they describe it", "Pretend you know what it means", "Correct them: users don't say that"], correct=1,
        why="<b>Learn their vocabulary first:</b> ask what it means and why it matters to them. Then write it in words users know.",
        source=src("https://www.nngroup.com/articles/stakeholder-interviews/", "NN/g, Stakeholder Interviews 101")),
   dict(context="A developer says: “The button can't be longer than 24 characters.”", ask="What kind of constraint is it?",
        options=["Business", "Legal", "Technical", "Brand"], correct=2,
        why="<b>Technical constraint:</b> it comes from how the product is built. Write it in the requirements, with who set it.",
        source=COURSE),
   dict(context="Support's top question about cancelling is: “Will I be charged again?”", ask="Where should the cancel flow answer it?",
        options=["Only in the help centre", "Before and after people confirm", "In the terms of use", "In a survey after cancelling"], correct=1,
        why="<b>Answer the question where it's asked:</b> before people confirm, so they decide calmly, and after, so they're sure.",
        source=COURSE),
   dict(context="Your content brief has six headings.", ask="Which heading says who decides, who approves and who is informed?",
        options=["Goal", "Requirements", "Owners", "How we'll know it worked"], correct=2,
        why="<b>Owners:</b> name them early, so nobody rewrites the words the week before launch.",
        source=COURSE),
  ]),
 "2C": dict(
  title="Session 2B Recap", eyebrow="UX writing · ETIB, USJ · Session 2C", h1="What we learned in 2B",
  intro="6 questions on user flows, states, voice and tone from Wednesday. Pick one answer per question: you'll see straight away if it's right, and why. It takes about 5 minutes.",
  qs=[
   dict(context="A user opens the password reset link from their email two days later. The link has expired.", ask="What does the screen need?",
        options=["The usual reset form, with no message", "A message saying the link has expired, and a button to get a new one", "“Error 410”", "A redirect to the home page"], correct=1,
        why="<b>Every state needs words:</b> say what happened and what to do next. Map states before you write.",
        source=src("https://www.nngroup.com/articles/ux-mapping-cheat-sheet/", "NN/g, UX Mapping Methods Compared")),
   dict(context="Budeezy writes a welcome message and a failed payment message.", ask="What should change between them?",
        options=["The voice", "The tone", "Both the voice and the tone", "Nothing"], correct=1,
        why="<b>Voice stays, tone adapts:</b> Budeezy always sounds like Budeezy, but it sounds calmer when something has gone wrong.",
        source=src("https://styleguide.mailchimp.com/voice-and-tone/", "Mailchimp Content Style Guide, Voice and Tone")),
   dict(context="A user is deleting their Budeezy account.", ask="Which tone fits this moment?",
        options=["Funny and enthusiastic", "Serious, respectful and matter-of-fact", "Casual and irreverent", "Formal and enthusiastic"], correct=1,
        why="<b>Tone dimensions:</b> funny/serious, formal/casual, respectful/irreverent, enthusiastic/matter-of-fact. A final action calls for serious and respectful.",
        source=src("https://www.nngroup.com/articles/tone-of-voice-dimensions/", "NN/g, The Four Dimensions of Tone of Voice")),
   dict(context="Under an offer, the link to decline says: “No thanks, I don't care about saving money.”", ask="What is this?",
        options=["A playful brand voice", "Confirmshaming: a deceptive pattern", "A legal requirement", "Good microcopy: it's honest"], correct=1,
        why="<b>Confirmshaming:</b> guilt pushes people to accept. Use a neutral “No thanks”.",
        source=src("https://www.deceptive.design/types/confirmshaming", "Deceptive Patterns, Confirmshaming")),
   dict(context="Budeezy's AI assistant answers a question about the user's spending.", ask="Which sentence should it avoid?",
        options=["“I can see your spending for the last 3 months.”", "“I'm so happy for you, I feel like we're friends!”", "“I can't move money. You can do that in Payments.”", "“Do you want me to show this by category?”"], correct=1,
        why="<b>AI should sound easy, not human:</b> no feelings, no human identity. Be honest about what it can and can't do.",
        source=src("https://www.nngroup.com/articles/anthropomorphism/", "NN/g, The 4 Degrees of Anthropomorphism of Generative AI")),
   dict(context="A voice chart row says: “We are friendly. We are not unfriendly.”", ask="What's wrong with it?",
        options=["Nothing: it's clear", "Any brand could sign it, so it doesn't guide anyone", "It should use more adjectives", "It should be written by Legal"], correct=1,
        why="<b>A voice chart must be yours:</b> if a bank, a cereal brand and a hospital could all sign it, sharpen it with examples.",
        source=COURSE),
  ]),
 "2D": dict(
  title="Session 2C Recap", eyebrow="UX writing · ETIB, USJ · Session 2D", h1="What we learned in 2C",
  intro="6 questions on copy experimentation and A/B testing from Monday. Pick one answer per question: you'll see straight away if it's right, and why. It takes about 5 minutes.",
  qs=[
   dict(context="You want to know quickly whether users understand a paragraph about fees.", ask="Which method gives you a number?",
        options=["A cloze test: users fill in missing words", "A focus group", "Counting the words", "Asking Legal"], correct=0,
        why="<b>Cloze test:</b> remove every 6th word or so. If people fill in at least 60% correctly, the text is understandable.",
        source=src("https://www.nngroup.com/articles/cloze-test-reading-comprehension/", "NN/g, Cloze Test for Reading Comprehension")),
   dict(context="Right after a test task, you ask one question on a 7-point scale.", ask="What does the SEQ measure?",
        options=["How long the task took", "How easy or difficult the task felt", "Whether users would recommend the app", "How many errors users made"], correct=1,
        why="<b>Single Ease Question:</b> “Overall, how difficult or easy was the task to complete?” One question, right after the task.",
        source=src("https://www.nngroup.com/articles/measuring-perceived-usability/", "NN/g, Measuring Perceived Usability")),
   dict(context="You want to test the heading and the button of the upgrade screen together, to see how they work in combination.", ask="Which kind of test is this, and what does it need?",
        options=["An A/B test: very little traffic", "A multivariate test: much more traffic", "A cloze test: 5 users", "A survey: no traffic"], correct=1,
        why="<b>Multivariate test:</b> it tests every combination, so each one gets fewer users. You need far more traffic than for A/B.",
        source=src("https://www.nngroup.com/articles/multivariate-testing/", "NN/g, Multivariate vs. A/B Testing")),
   dict(context="You plan an A/B test on a button.", ask="What decides how many users you need per version?",
        options=["The length of the button text", "The baseline rate and the smallest change worth finding", "The number of people in the team", "How many versions the AI suggested"], correct=1,
        why="<b>Sample size:</b> the smaller the change you want to detect, the more users you need. Use a calculator before the test.",
        source=src("https://www.evanmiller.org/ab-testing/sample-size.html", "Evan Miller, Sample Size Calculator")),
   dict(context="Your test aims to increase upgrades to Plus.", ask="Which is a good guardrail metric?",
        options=["Upgrades to Plus", "Refund requests in the first 14 days", "The number of variants tested", "Page views of the help centre"], correct=1,
        why="<b>Guardrail metric:</b> it must not get worse. More upgrades are no win if more people ask for a refund.",
        source=src("https://www.nngroup.com/articles/ab-testing/", "NN/g, A/B Testing 101")),
   dict(context="You ask an AI tool for button variants.", ask="Which prompt will give you the most useful drafts?",
        options=["“Write 5 button labels.”", "“Write 5 short button labels.”", "A prompt with the role, goal, audience, character limit, voice, examples and format", "“Write the best button label ever.”"], correct=2,
        why="<b>Prompting is writing with intent:</b> the more context you give, the less generic the drafts. You still choose and edit them.",
        source=src("https://dev.meta.ai/llama/docs/how-to-guides/prompting", "Meta, Llama prompt engineering guide")),
  ]),
}

def shuffle(qs, seed):
    rng = random.Random(seed)
    out = []
    for i, d in enumerate(qs):
        opts = list(enumerate(d["options"]))
        while True:
            rng.shuffle(opts)
            pos = [j for j, (o, _) in enumerate(opts) if o == d["correct"]][0]
            if i == 0 or pos != out[-1]["correct"]:
                break
        out.append({**d, "options": [t for _, t in opts], "correct": pos})
    return out

for key, q in QUIZZES.items():
    q["qs"] = shuffle(q["qs"], "budeezy-" + key)
    n = len(q["qs"])
    html = tpl
    html = html.replace("<title>Session 1B Recap</title>", f"<title>{q['title']}</title>")
    html = html.replace('<p class="eyebrow">UX writing · ETIB, USJ · Session 1C</p>', f'<p class="eyebrow">{q["eyebrow"]}</p>')
    html = html.replace("<h1>What we learned in 1B</h1>", f"<h1>{q['h1']}</h1>")
    html = re.sub(r'<p class="intro">.*?</p>', f'<p class="intro">{q["intro"]}</p>', html, count=1)
    html = html.replace('<strong id="score">0 / 8</strong>', f'<strong id="score">0 / {n}</strong>')
    html = html.replace('<span id="left">8 questions left</span>', f'<span id="left">{n} questions left</span>')
    html = html.replace("All interface strings come from Budeezy, a fictional budgeting app created for this course.",
                        "All examples use Budeezy, a fictional budgeting app created for this course.")
    data = json.dumps([{k: v for k, v in d.items()} for d in q["qs"]], ensure_ascii=False, indent=1)
    html = re.sub(r"const QUESTIONS = \[.*?\n\];", lambda m: "const QUESTIONS = " + data + ";", html, count=1, flags=re.S)
    assert "1B" not in html and "1C" not in html, key
    (HERE / f"{key}-recap-quiz.html").write_text(html)
    print(key, n, "questions, right answers at", [d["correct"] for d in q["qs"]])
