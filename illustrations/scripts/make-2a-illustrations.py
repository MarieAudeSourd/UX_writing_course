#!/usr/bin/env python3
"""2A illustrations, house style: 1200x600 SVG, cream, violet/magenta. Rendered at 2x to 2400x1200 PNG."""
import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "module-2")
V, C, M, MU, LN, W, BG = "#6700bf", "#9227ee", "#e3036f", "#6b5c78", "#eadff2", "#ffffff", "#fffcf8"
PALE = "#f4ecfb"

def esc(s): return html.escape(s, quote=False)
def T(x, y, s, size=22, w=400, fill=V, anchor="start", italic=False):
    st = ' font-style="italic"' if italic else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{st}>{esc(s)}</text>'
def TL(x, y, lines, size=20, w=400, fill=V, anchor="start", lh=1.3):
    return "".join(T(x, y + i * size * lh, l, size, w, fill, anchor) for i, l in enumerate(lines))
def R(x, y, w, h, fill=W, stroke=V, sw=2, rx=14, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def L(x1, y1, x2, y2, c=V, sw=3, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="{sw}" fill="none"{d}/>'
def arrow(x1, y, x2, c=V):
    return L(x1, y, x2 - 14, y, c, 4) + f'<path d="M{x2} {y} l-18 -10 v20 z" fill="{c}"/>'
def dot(x, y, r=18, fill=M, label="", lc=W, size=18):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'
    if label: s += T(x, y + size * 0.36, label, size, 800, lc, "middle")
    return s
def svg(name, body):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="600" viewBox="0 0 1200 600" '
         f'font-family="Helvetica Neue, Helvetica, Arial, sans-serif"><rect width="1200" height="600" fill="{BG}"/>{body}</svg>')
    open(os.path.join(OUT, name + ".svg"), "w").write(s)

# 1 Module path
b = ""
steps = [("2A", "Mon 1 Feb", ["Stakeholder discovery,", "requirements,", "alignment"]),
         ("2B", "Wed 3 Feb", ["User flows,", "interaction logic,", "voice and tone"]),
         ("2C", "Mon 8 Feb", ["Copy experiments,", "A/B testing", "principles"]),
         ("2D", "Wed 10 Feb", ["Measuring", "content ROI,", "then Evaluation 2"])]
for i, (k, d, lines) in enumerate(steps):
    x = 60 + i * 285
    b += R(x, 150, 245, 300, W, V if i < 3 else M, 3)
    b += dot(x + 122, 150, 40, V if i < 3 else M, k, W, 26)
    b += T(x + 122, 225, d, 20, 800, C, "middle")
    b += TL(x + 122, 285, lines, 22, 400, V, "middle")
    if i < 3: b += arrow(x + 250, 300, x + 282)
b += T(600, 80, "Content strategy, process discovery and quantitative testing", 28, 800, V, "middle")
b += T(600, 520, "One thread: Budeezy users can cancel Plus inside the app", 22, 400, M, "middle")
svg("2a-module-path", b)

# 2 Process: discovery vs delivery, where content adds value
b = T(300, 70, "Discovery", 30, 800, V, "middle") + T(300, 100, "Design Thinking: before development", 18, 400, MU, "middle")
b += T(900, 70, "Delivery", 30, 800, M, "middle") + T(900, 100, "Agile: from development", 18, 400, MU, "middle")
b += L(600, 50, 600, 560, LN, 3)
for i, s in enumerate(["Research", "Ideation", "Prototyping", "Test"]):
    x = 40 + i * 132
    b += R(x, 140, 122, 60, PALE, V, 2, 30) + T(x + 61, 176, s, 15, 800, V, "middle")
for i, s in enumerate(["Development", "QA", "Launch", "Monitoring"]):
    x = 640 + i * 132
    b += R(x, 140, 122, 60, "#fde8ef", M, 2, 30) + T(x + 61, 176, s, 15, 800, M, "middle")
adds = [("Research", ["Note the words", "users use"]), ("Scoping", ["Size the", "content work"]),
        ("Journey and IA", ["Map content", "moments"]), ("Prototype", ["Real words,", "no lorem ipsum"])]
for i, (h, ls) in enumerate(adds):
    x = 41 + i * 132
    b += L(x + 60, 200, x + 60, 250, C, 2, "6 6") + dot(x + 60, 262, 12, C)
    b += T(x + 60, 310, h, 17, 800, C, "middle") + TL(x + 60, 338, ls, 16, 400, MU, "middle")
adds2 = [("Build review", ["Typos, validation", "messages"]), ("Test", ["Test with the", "final copy"]),
         ("Launch", ["Errors and", "states written"]), ("Optimise", ["A/B test", "the words"])]
for i, (h, ls) in enumerate(adds2):
    x = 641 + i * 132
    b += L(x + 60, 200, x + 60, 250, C, 2, "6 6") + dot(x + 60, 262, 12, C)
    b += T(x + 60, 310, h, 17, 800, C, "middle") + TL(x + 60, 338, ls, 16, 400, MU, "middle")
b += R(150, 430, 900, 90, W, C, 2) + T(600, 470, "Content designers add value at every stage,", 22, 800, V, "middle")
b += T(600, 500, "not only when the screens need filling in", 22, 400, M, "middle")
svg("2a-process", b)

# 3 Double Diamond
def diamond(cx, cy, w, h, fill, stroke):
    return f'<path d="M{cx-w/2} {cy} L{cx} {cy-h/2} L{cx+w/2} {cy} L{cx} {cy+h/2} Z" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
b = diamond(330, 290, 480, 360, PALE, V) + diamond(870, 290, 480, 360, "#fde8ef", M)
b += L(330, 110, 330, 470, V, 2, "6 6") + L(870, 110, 870, 470, M, 2, "6 6")
b += T(210, 298, "Discover", 26, 800, V, "middle") + T(450, 298, "Define", 26, 800, V, "middle")
b += T(750, 298, "Develop", 26, 800, M, "middle") + T(990, 298, "Deliver", 26, 800, M, "middle")
b += T(330, 75, "Design the right thing", 24, 800, V, "middle") + T(870, 75, "Design the thing right", 24, 800, M, "middle")
b += T(330, 520, "Problem", 20, 400, MU, "middle") + T(870, 520, "Solution", 20, 400, MU, "middle")
for (x, lab) in [(210, "users' words"), (450, "content brief"), (750, "real copy"), (990, "every state")]:
    b += f'<path d="M{x-62} 336 c-9 -14 -9 -26 0 -26 c9 0 9 12 0 26 z" fill="{C}"/>' + T(x + 8, 332, lab, 17, 800, C, "middle")
b += T(600, 575, "Where words are decided: in both diamonds", 20, 400, M, "middle")
svg("2a-double-diamond", b)

# 4 Content strategy quad (Brain Traffic 2018 labels, own drawing)
b = T(600, 50, "Content design", 24, 800, C, "middle") + T(600, 575, "Systems design", 24, 800, M, "middle")
cells = [(330, 80, "Editorial", ["What we say: topics,", "messages, voice"], V, PALE),
         (610, 80, "Experience", ["How users meet it:", "journeys, screens, states"], V, PALE),
         (330, 320, "Structure", ["How it is organised:", "components, strings, IDs"], M, "#fde8ef"),
         (610, 320, "Process", ["Who writes, reviews,", "approves and updates it"], M, "#fde8ef")]
for (x, y, h, ls, c, f) in cells:
    b += R(x, y, 260, 200, f, c, 3, 16) + T(x + 130, y + 60 if y < 300 else y + 120, h, 26, 800, c, "middle")
    b += TL(x + 130, (y + 95) if y < 300 else (y + 155), ls, 17, 400, MU, "middle")
b += R(510, 240, 180, 120, V, V, 0, 12) + TL(600, 292, ["Content", "strategy"], 24, 800, W, "middle")
b += TL(1060, 200, ["Budeezy:", "cancel flow"], 20, 800, C, "middle")
b += TL(140, 200, ["Plan it before", "you write it"], 20, 800, C, "middle")
svg("2a-quad", b)

# 5 Case exercise: blank diamond + 8 event cards, not placed
b = diamond(300, 200, 440, 260, PALE, V) + diamond(800, 200, 440, 260, "#fde8ef", M)
for (x, s) in [(190, "Discover"), (410, "Define"), (690, "Develop"), (910, "Deliver")]:
    b += T(x, 208, s, 20, 800, MU, "middle")
b += T(1100, 208, "After", 20, 800, MU, "middle") + L(1040, 200, 1060, 200, MU, 2)
evs = ["Feature brief", "User interviews", "Problem defined", "Lorem ipsum mock-up",
       "\"Error 403\"", "Consent text added", "Launch", "300 tickets"]
for i, e in enumerate(evs):
    x = 60 + (i % 4) * 275; y = 370 + (i // 4) * 105
    b += R(x, y, 250, 80, W, C, 2, 12, "8 6") + dot(x + 30, y + 40, 16, C, str(i + 1), W, 16)
    b += T(x + 56, y + 46, e, 16, 800, V)
b += T(600, 590, "Where were the words decided? Where should they have been?", 18, 400, M, "middle")
svg("2a-case-exercise", b)

# 6 Power / interest grid
b = L(200, 520, 1050, 520, V, 3) + L(200, 520, 200, 60, V, 3)
b += T(625, 565, "Interest in the cancel flow", 20, 800, V, "middle")
b += f'<text x="140" y="290" font-size="20" font-weight="800" fill="{V}" text-anchor="middle" transform="rotate(-90 140 290)">Power over the decision</text>'
quads = [(210, 70, "Keep satisfied"), (630, 70, "Manage closely"), (210, 300, "Monitor"), (630, 300, "Keep informed")]
for (x, y, s) in quads:
    b += R(x, y, 410, 210, PALE if "Manage" in s else W, C, 2, 12) + T(x + 20, y + 38, s, 22, 800, C)
for (x, y, s, c) in [(300, 160, "Engineering", M), (760, 140, "Legal", M), (900, 210, "Product", M),
                     (760, 400, "Support", V), (930, 450, "Brand", V), (330, 420, "Finance", V)]:
    b += R(x - 70, y - 26, 150, 44, W, c, 2, 22) + T(x + 5, y + 4, s, 18, 800, c, "middle")
svg("2a-power-interest", b)

# 7 Discovery questions: weak vs better
b = T(330, 60, "✗ Weak question", 24, 800, M, "middle") + T(870, 60, "✓ Better question", 24, 800, V, "middle")
pairs = [("Leading", "Users hate long cancel flows, right?", "What happens today when someone wants to cancel?"),
         ("Closed", "Is the retention offer required?", "What would make the offer a success for you?"),
         ("Vague", "Any constraints?", "Which texts are binding, and which can we simplify?"),
         ("Jargon", "Is churn mitigation in scope?", "What do you call this, and what do users call it?")]
for i, (k, a, g) in enumerate(pairs):
    y = 95 + i * 120
    b += T(60, y + 52, k, 20, 800, C)
    b += R(170, y, 400, 90, W, M, 2) + TL(190, y + 38, wrap(a, 34) if False else [a], 17, 400, MU)
    b += arrow(580, y + 45, 640)
    b += R(650, y, 500, 90, W, V, 3) + T(670, y + 52, g, 17, 800, V)
svg("2a-questions", b)

# 8 Experts as teachers
b = R(80, 120, 380, 330, PALE, V, 3, 20) + T(270, 170, "The writer", 26, 800, V, "middle")
b += TL(270, 225, ["Learns the experts'", "vocabulary and logic", "first: you can't simplify", "what you don't understand"], 20, 400, MU, "middle")
b += R(740, 120, 380, 330, "#fde8ef", M, 3, 20) + T(930, 170, "The expert", 26, 800, M, "middle")
b += TL(930, 225, ["Checks that the", "plain version is", "still accurate"], 20, 400, MU, "middle")
b += arrow(470, 230, 730, C) + f'<g transform="rotate(180 600 330)">{arrow(470, 330, 730, C)}</g>'
b += T(600, 215, "\"Interest\"", 20, 800, C, "middle") + T(600, 365, "\"what the bank pays you\"", 18, 800, C, "middle")
b += T(600, 530, "Budeezy: interest (what the bank pays you)", 22, 400, M, "middle")
svg("2a-experts", b)

# 9 Three kinds of constraint on one button
b = R(420, 250, 360, 90, V, V, 0, 45) + T(600, 305, "Cancel subscription", 28, 800, W, "middle")
cons = [(60, 70, "Business", ["Product: show one", "retention offer first"], C),
        (840, 70, "Legal", ["Germany: the button says", "clearly that it cancels"], M),
        (450, 420, "Technical", ["Max. 24 characters;", "translated into FR, DE, AR"], V)]
for (x, y, h, ls, c) in cons:
    b += R(x, y, 300, 130, W, c, 3, 14) + T(x + 20, y + 40, h, 24, 800, c) + TL(x + 20, y + 76, ls, 18, 400, MU)
b += L(360, 135, 450, 255, C, 2, "6 6") + L(840, 135, 750, 255, M, 2, "6 6") + L(600, 345, 600, 420, V, 2, "6 6")
b += T(790, 302, "19 / 24", 20, 800, C)
svg("2a-constraints", b)

# 10 Content brief (template, also used for the exercise)
b = R(300, 30, 600, 540, W, V, 3, 18) + T(330, 80, "Content brief", 28, 800, V)
b += T(870, 80, "Budeezy · cancel Plus", 16, 400, MU, "end")
rows = ["Goal", "Audience and situation", "Questions users have", "Requirements (business, legal, technical)",
        "Owners: decide, approve, consult", "How we'll know it worked"]
for i, r in enumerate(rows):
    y = 115 + i * 74
    b += T(330, y + 22, f"{i+1}. {r}", 19, 800, C) + R(330, y + 34, 540, 28, PALE, LN, 1, 6)
svg("2a-brief", b)

# 11 Persona cards face down
b = ""
for i, (r, c) in enumerate([("Legal", M), ("Product", V), ("Brand", C), ("Support", M)]):
    x = 90 + i * 265
    b += f'<g transform="rotate({(-4, 3, -2, 4)[i]} {x+115} 300)">' + R(x, 140, 230, 320, c, c, 0, 18)
    b += R(x + 15, 155, 200, 290, "none", W, 2, 12) + T(x + 115, 290, r, 28, 800, W, "middle")
    b += T(x + 115, 330, "What I need", 17, 400, W, "middle") + T(x + 115, 355, "is on the back", 17, 400, W, "middle") + "</g>"
b += T(600, 80, "4 stakeholders, 4 goals that pull in different directions", 24, 800, V, "middle")
b += T(600, 540, "Read your card. Prepare 5 open questions for the others.", 20, 400, M, "middle")
svg("2a-personas", b)

# 12 Ground rules (from the cognitive walkthrough deck)
rules = [("No solutions yet", "Understand first, write later"),
         ("Not Engineers vs Design", "Everyone owns the user's success"),
         ("Same task for everyone", "Cancel Plus in the app"),
         ("Name the conflict", "Then find who decides")]
b = ""
for i, (h, s) in enumerate(rules):
    x = 70 + (i % 2) * 540; y = 90 + (i // 2) * 220
    b += R(x, y, 500, 180, W, V if i % 3 == 0 else M, 3, 16) + dot(x + 50, y + 60, 26, C, str(i + 1), W, 22)
    b += T(x + 95, y + 70, h, 26, 800, V) + T(x + 95, y + 115, s, 20, 400, MU)
svg("2a-ground-rules", b)

# 13 Role-play: three seats rotating
b = ""
seats = [(600, 150, "Writer", ["Asks, listens,", "notes the words"], V), (330, 420, "Stakeholder", ["Plays the card,", "defends the goal"], M),
         (870, 420, "Observer", ["Fills in the", "observer sheet"], C)]
for (x, y, h, ls, c) in seats:
    b += f'<circle cx="{x}" cy="{y}" r="95" fill="{W}" stroke="{c}" stroke-width="4"/>' + T(x, y - 12, h, 24, 800, c, "middle")
    b += TL(x, y + 20, ls, 16, 400, MU, "middle")
b += '<path d="M700 190 C 820 230 860 280 870 320" stroke="#9227ee" stroke-width="3" fill="none"/><path d="M870 322 l-12 -18 l18 0 z" fill="#9227ee"/>'
b += '<path d="M770 440 C 660 480 540 480 430 440" stroke="#9227ee" stroke-width="3" fill="none"/><path d="M428 439 l20 -6 l-6 18 z" fill="#9227ee"/>'
b += '<path d="M330 320 C 340 270 400 220 500 190" stroke="#9227ee" stroke-width="3" fill="none"/><path d="M502 189 l-18 -8 l4 18 z" fill="#9227ee"/>'
b += T(600, 330, "2 rounds", 26, 800, M, "middle") + T(600, 360, "x 15 min", 22, 400, M, "middle")
svg("2a-roleplay", b)

# 14 Who decides (cancel flow)
cols = ["Decide", "Approve", "Consult", "Inform"]
rows = [("Final button wording", ["Writer", "Legal", "Product, Brand", "Support"]),
        ("Retention offer", ["Product", "Legal", "Writer, Brand", "Support"]),
        ("Character limits", ["Engineering", "Product", "Writer", "Translators"]),
        ("Help article on cancelling", ["Support", "Legal", "Writer", "Product"])]
b = ""
for j, c in enumerate(cols):
    b += T(470 + j * 180, 90, c, 22, 800, (V, M, C, MU)[j], "middle")
for i, (r, vals) in enumerate(rows):
    y = 120 + i * 105
    b += R(40, y, 1120, 85, W if i % 2 else PALE, LN, 1, 10) + T(60, y + 50, r, 20, 800, V)
    for j, v in enumerate(vals):
        b += T(470 + j * 180, y + 50, v, 18, 800 if j == 0 else 400, (V, M, C, MU)[j], "middle")
b += T(600, 575, "One owner per decision. Everyone knows who it is.", 20, 400, M, "middle")
svg("2a-who-decides", b)
print("ok")

# 15 From constraint to requirement (slide before "Three Kinds of Constraint")
b = ""
cols = [(40, "What a stakeholder says", V), (430, "The constraint", C), (820, "The requirement in the brief", M)]
for (x, h, c) in cols:
    b += T(x + 170, 90, h, 22, 800, c, "middle")
b += R(40, 130, 340, 190, W, V, 3, 18) + T(60, 170, "Legal", 20, 800, V)
b += TL(60, 215, ["“Users must be able to", "leave as easily as", "they joined.”"], 20, 400, MU)
b += arrow(385, 225, 425, C)
b += R(430, 130, 340, 190, PALE, C, 3, 18) + T(450, 170, "Limit on the words", 20, 800, C)
b += TL(450, 215, ["The final button says", "clearly that it cancels."], 20, 400, V)
b += arrow(775, 225, 815, M)
b += R(820, 130, 340, 190, W, M, 3, 18)
b += TL(840, 170, ["Requirement 4.2", "Button names the action:", "“Cancel subscription”"], 18, 800, M, lh=1.35)
b += TL(840, 260, ["Set by: Legal", "Binding: yes (BGB § 312k)"], 16, 400, MU)
b += R(40, 380, 1120, 150, W, LN, 2, 18)
b += T(70, 425, "Ask for every constraint:", 22, 800, V)
for i, s in enumerate(["Who set it?", "Where is it written?", "Can it change?"]):
    b += dot(100 + i * 360, 480, 18, C, str(i + 1), W, 16) + T(130 + i * 360, 487, s, 22, 400, M)
svg("2a-constraint-to-requirement", b)
print("ok2")
