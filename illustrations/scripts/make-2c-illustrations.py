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

PINK = "#fde8ef"; INK = "#2a1f33"

# methods: inspection / inquiry / testing (trainer's Measuring Usability deck)
cols = [("Inspection", "Experts review", ["No users", "Fast, early, cheap", "No real user input"], V),
        ("Inquiry", "Users tell you", ["Surveys, SEQ, SUS", "Comparable numbers", "Self-reported"], C),
        ("Testing", "Users show you", ["Tasks, A/B tests", "Real behaviour", "Takes time, traffic"], M)]
b = T(600, 55, "Which method, when?", 26, 800, V, "middle")
for i, (h, s, ls, c) in enumerate(cols):
    x = 60 + i * 370
    b += R(x, 95, 340, 380, PALE if i == 1 else W, c, 3, 18) + T(x + 170, 150, h, 28, 800, c, "middle") + T(x + 170, 185, s, 19, 400, MU, "middle")
    for j, l in enumerate(ls):
        b += dot(x + 40, 252 + j * 70, 9, c) + T(x + 62, 259 + j * 70, l, 19, 800 if j < 2 else 400, INK if j < 2 else MU)
b += T(600, 540, "Winning combo: inspect first, then test with users, then ask", 20, 800, M, "middle")
svg("2c-methods", b)

# hypothesis sentence
b = T(600, 60, "A testable copy hypothesis", 26, 800, V, "middle")
parts = [("If we change", "the button from “Confirm”", "to “Cancel subscription”", V), ("then", "fewer users will contact", "Support after cancelling", C), ("because", "the label says exactly", "what will happen", M)]
for i, (k, a, b2, c) in enumerate(parts):
    y = 110 + i * 140
    b += R(60, y, 200, 110, c, c, 0, 16) + T(160, y + 65, k, 24, 800, W, "middle")
    b += R(280, y, 860, 110, W, c, 3, 16) + T(310, y + 48, a, 24, 800, INK) + T(310, y + 85, b2, 24, 400, INK)
b += T(600, 560, "X = the change · Y = what you measure · Z = why you believe it", 19, 400, MU, "middle")
svg("2c-hypothesis", b)

# quick copy tests
tests = [("Cloze", ["Every 6th word blanked;", "60% right = understood"]), ("Highlighter", ["Green = more confident,", "red = less confident"]),
         ("First click", ["Where do people click", "first for a task?"]), ("5-second", ["What do people remember", "after 5 seconds?"])]
b = T(600, 55, "Quick ways to test words", 26, 800, V, "middle")
for i, (h, ls) in enumerate(tests):
    x = 60 + (i % 2) * 550; y = 90 + (i // 2) * 200
    b += R(x, y, 520, 170, W, (V, C, M, V)[i], 3, 16) + T(x + 30, y + 55, h, 26, 800, (V, C, M, V)[i]) + TL(x + 30, y + 100, ls, 20, 400, INK)
b += R(160, 500, 880, 70, PINK, M, 2, 14) + T(600, 543, "“Which do you prefer?” tells you taste, not behaviour", 20, 800, M, "middle")
svg("2c-quick-tests", b)

# SEQ scale
b = T(600, 70, "“Overall, how difficult or easy was this task?”", 24, 800, V, "middle")
for i in range(7):
    x = 150 + i * 150
    b += f'<circle cx="{x}" cy="230" r="44" fill="{W}" stroke="{C}" stroke-width="3"/>' + T(x, 241, str(i + 1), 28, 800, C, "middle")
b += T(150, 310, "Very difficult", 18, 800, M, "middle") + T(1050, 310, "Very easy", 18, 800, V, "middle")
b += R(150, 370, 900, 150, PALE, C, 2, 16)
b += TL(600, 415, ["Asked right after each task, e.g. “Cancel your Plus subscription”", "Compare copy A and copy B on the same task"], 20, 400, INK, "middle")
b += T(600, 485, "Single Ease Question (SEQ): 7 points", 20, 800, V, "middle")
svg("2c-seq", b)

# AI good at / weak at
good = ["First drafts, many variants", "Rewrite to a reading level", "Spot jargon", "Check against a glossary"]
weak = ["Knowing your users", "Voice and tone decisions", "Legal and cultural accuracy", "Facts (it can invent them)"]
b = T(300, 60, "Good at", 28, 800, V, "middle") + T(900, 60, "Weak at", 28, 800, M, "middle") + L(600, 40, 600, 500, LN, 3)
for i, (g, w) in enumerate(zip(good, weak)):
    y = 100 + i * 95
    b += R(60, y, 480, 72, PALE, V, 2, 14) + T(300, y + 45, g, 20, 800, V, "middle")
    b += R(660, y, 480, 72, PINK, M, 2, 14) + T(900, y + 45, w, 20, 800, M, "middle")
b += T(600, 560, "AI drafts, humans decide", 24, 800, C, "middle")
svg("2c-ai-scale", b)

# prompt card
parts = [("Act as", "a UX writer for Budeezy, a budgeting app"), ("Write", "5 labels for the final cancel button"), ("Goal", "users know they are cancelling Plus"),
         ("Limits", "max. 24 characters · will be translated"), ("Voice", "straight about money, not preachy"), ("Examples", "good: “Keep Plus” · bad: “Confirm”"), ("Format", "a numbered list, one reason each")]
b = R(80, 40, 1040, 520, W, V, 3, 20) + T(110, 85, "A prompt is writing with intent", 24, 800, V)
for i, (k, v) in enumerate(parts):
    y = 115 + i * 60
    b += R(110, y, 170, 44, C if i < 4 else M, C if i < 4 else M, 0, 10) + T(195, y + 30, k, 18, 800, W, "middle") + T(300, y + 30, v, 19, 400, INK)
b += T(600, 590, "Never paste confidential product or customer data into a tool your company hasn't approved", 15, 400, MU, "middle")
svg("2c-prompt-card", b)

# prompt exercise (empty)
b = T(300, 55, "Prompt 1: one line", 24, 800, M, "middle") + T(900, 55, "Prompt 2: full prompt", 24, 800, V, "middle")
b += R(60, 80, 480, 80, W, M, 2, 12) + T(80, 128, "“Write 5 cancel button labels.”", 19, 400, INK)
b += R(660, 80, 480, 80, W, V, 2, 12, "8 6") + T(680, 128, "Act as … Write … Goal … Limits …", 19, 400, MU)
for i in range(5):
    y = 185 + i * 62
    b += R(60, y, 480, 48, W, M, 1, 8, "6 5") + T(80, y + 31, f"{i+1}.", 18, 800, M)
    b += R(660, y, 480, 48, W, V, 1, 8, "6 5") + T(680, y + 31, f"{i+1}.", 18, 800, V)
b += T(600, 520, "Which fit the voice? Which are generic? Which are wrong?", 20, 800, C, "middle")
b += T(600, 560, "Pick one variant to test, and say why", 19, 400, MU, "middle")
svg("2c-prompt-exercise", b)

# A/B vs multivariate
b = T(300, 55, "A/B test", 26, 800, V, "middle") + T(900, 55, "Multivariate test", 26, 800, M, "middle") + L(600, 40, 600, 560, LN, 3)
for i, (lab, btn) in enumerate([("A", "Confirm"), ("B", "Cancel subscription")]):
    x = 80 + i * 240
    b += R(x, 110, 200, 300, W, V, 3, 18) + dot(x + 100, 110, 22, V, lab, W, 18) + R(x + 20, 330, 160, 44, V, V, 0, 22) + T(x + 100, 358, btn, 14 if len(btn) > 10 else 16, 800, W, "middle")
b += T(300, 470, "One change, 50% of users each", 19, 400, INK, "middle")
for r in range(2):
    for c2 in range(2):
        x = 660 + c2 * 245; y = 100 + r * 170
        b += R(x, y, 225, 150, W, M, 2, 14) + T(x + 112, y + 45, ("Heading 1", "Heading 2")[r], 16, 800, M, "middle") + R(x + 30, y + 90, 165, 36, M, M, 0, 18) + T(x + 112, y + 114, ("Button A", "Button B")[c2], 14, 800, W, "middle")
b += T(900, 470, "2 headings × 2 buttons = 4 versions", 19, 400, INK, "middle")
b += T(900, 510, "needs much more traffic", 19, 800, M, "middle")
svg("2c-ab-vs-mvt", b)

# sample size: small vs large jar
def jar(x, n, label, sub):
    s = f'<path d="M{x} 120 h220 v300 a20 20 0 0 1 -20 20 h-180 a20 20 0 0 1 -20 -20 z" fill="{W}" stroke="{C}" stroke-width="3"/>'
    import random
    random.seed(n)
    for k in range(n):
        px = x + 18 + random.random() * 184; py = 420 - random.random() * (40 + n * 1.3)
        s += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="8" fill="{M if random.random() < 0.3 else V}"/>'
    return s + T(x + 110, 485, label, 22, 800, V, "middle") + T(x + 110, 515, sub, 17, 400, MU, "middle")
b = T(600, 60, "Is B really better, or just lucky?", 26, 800, V, "middle")
b += jar(170, 12, "20 users", "2 more clicks = noise") + jar(810, 180, "2,500 users per version", "a real difference shows")
b += T(600, 290, "→", 70, 800, C, "middle") + T(600, 570, "Decide the sample size before you start", 20, 800, M, "middle")
svg("2c-sample-size", b)

# peeking chart
b = T(600, 50, "Don't stop when it first looks good", 26, 800, V, "middle")
b += L(120, 470, 1100, 470, MU, 2) + L(120, 470, 120, 90, MU, 2) + T(610, 510, "days of the test", 17, 400, MU, "middle")
b += L(120, 250, 1100, 250, M, 2, "10 8") + T(1100, 238, "“significant”", 17, 800, M, "end")
b += '<path d="M120 380 C 200 300, 240 200, 300 230 S 420 360, 520 330 S 700 300, 820 340 S 1000 345, 1100 350" stroke="#6700bf" stroke-width="5" fill="none"/>'
b += dot(285, 228, 14, M) + TL(285, 150, ["Day 3: “B wins!”", "Stop here = false win"], 17, 800, M, "middle")
b += f'<path d="M1060 330 v-55 h-8 l14 -20 l14 20 h-8 v55 z" fill="{C}"/>' + TL(1000, 420, ["Planned end:", "no real difference"], 17, 800, V, "middle")
b += T(610, 575, "Checking again and again makes chance look like a result", 18, 400, INK, "middle")
svg("2c-peeking", b)

# guardrails
b = T(600, 55, "Watch what else moves", 26, 800, V, "middle")
cards = [("Main metric", "Clicks on “Stay for €2.49”", "↑ +18%", V, PALE), ("Guardrail", "Support tickets: “I was still charged”", "↑ +40%", M, PINK), ("Novelty effect", "New wording gets attention, then fades", "week 1 ↑ · week 4 →", C, W)]
for i, (h, s, n, c, f) in enumerate(cards):
    y = 95 + i * 140
    b += R(80, y, 1040, 115, f, c, 3, 16) + T(110, y + 45, h, 24, 800, c) + T(110, y + 85, s, 20, 400, INK) + T(1090, y + 70, n, 26, 800, c, "end")
b += T(600, 545, "A win on one metric can be a loss for users", 20, 800, M, "middle")
svg("2c-guardrails", b)

# test plan (empty)
rows = ["Hypothesis: if we change … then … because …", "Control (A) and variant (B)", "Main metric", "Guardrail metric", "Sample size per version", "Duration", "Decision rule: we ship B if …"]
b = R(150, 30, 900, 545, W, V, 3, 18) + T(180, 75, "Test plan", 26, 800, V) + T(1020, 75, "Budeezy · cancel flow", 16, 400, MU, "end")
for i, r in enumerate(rows):
    y = 100 + i * 66
    b += T(180, y + 22, r, 18, 800, C) + R(180, y + 32, 840, 24, PALE, LN, 1, 6)
svg("2c-test-plan", b)
print("ok")
