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

# cost of bad words: usability attributes (trainer's Cost of bad UX deck)
attrs = [("Effectiveness", "Does it do the right thing?"), ("Efficiency", "How much effort?"), ("Learnability", "Easy to learn?"),
         ("Memorability", "Easy to come back to?"), ("Errors", "How many, how easy to recover?"), ("Satisfaction", "Do people feel good using it?")]
b = T(600, 50, "Bad words cost on every attribute", 26, 800, V, "middle")
for i, (h, s) in enumerate(attrs):
    x = 60 + (i % 3) * 365; y = 90 + (i // 3) * 175
    b += R(x, y, 340, 150, PALE if i % 2 == 0 else W, C, 2, 16) + T(x + 25, y + 55, h, 24, 800, V) + T(x + 25, y + 100, s, 18, 400, INK)
b += R(160, 460, 880, 100, PINK, M, 2, 16)
b += T(600, 503, "Budeezy: “Confirm” instead of “Cancel subscription”", 20, 800, M, "middle")
b += T(600, 538, "= errors, Support tickets, and users who don't trust the app", 19, 400, INK, "middle")
svg("2d-cost", b)

# metrics for words
mets = [("Task success", "% who cancel without help", V), ("Conversion", "% who choose an option", C), ("Error rate", "% who hit an error", M), ("Support contacts", "tickets per 1,000 users", V)]
b = T(600, 55, "Four numbers that words move", 26, 800, V, "middle")
for i, (h, s, c) in enumerate(mets):
    x = 80 + i * 270
    b += f'<path d="M{x} 300 a110 110 0 0 1 220 0" fill="none" stroke="{LN}" stroke-width="22"/>'
    b += f'<path d="M{x} 300 a110 110 0 0 1 {110 + 110*0.5} {-110*0.866}" fill="none" stroke="{c}" stroke-width="22"/>'
    b += T(x + 110, 360, h, 21, 800, c, "middle") + TL(x + 110, 395, [s], 16, 400, INK, "middle")
b += T(600, 520, "Choose the number that matches your hypothesis", 20, 800, M, "middle")
svg("2d-metrics", b)

# HEART
heart = [("H", "Happiness", "SEQ after cancelling"), ("E", "Engagement", "budgets checked per week"), ("A", "Adoption", "new users who connect a bank"),
         ("R", "Retention", "users still active after 3 months"), ("T", "Task success", "cancellations without Support")]
b = T(600, 50, "HEART: goals → signals → metrics", 26, 800, V, "middle")
for i, (l, h, s) in enumerate(heart):
    y = 85 + i * 95
    b += dot(110, y + 37, 32, (V, C, M, V, M)[i], l, W, 28) + T(165, y + 47, h, 24, 800, V)
    b += R(420, y + 5, 700, 64, PALE if i == 4 else W, LN if i != 4 else M, 2, 12) + T(445, y + 46, "Budeezy: " + s, 19, 800 if i == 4 else 400, INK)
b += T(600, 580, "Pick the 1 or 2 categories your change can move", 18, 400, MU, "middle")
svg("2d-heart", b)

# ROI formula
b = T(600, 60, "A simple, honest ROI estimate", 26, 800, V, "middle")
b += R(60, 110, 1080, 120, PALE, V, 2, 16)
b += T(600, 160, "Savings = tickets avoided × cost per ticket", 26, 800, V, "middle")
b += T(600, 205, "ROI = (savings − cost of the change) ÷ cost of the change", 22, 400, INK, "middle")
b += f'<path d="M600 290 v190" stroke="{MU}" stroke-width="4"/><path d="M560 480 h80" stroke="{MU}" stroke-width="6"/>'
b += f'<path d="M300 290 L900 330" stroke="{V}" stroke-width="5"/>'
b += R(180, 290, 240, 110, W, M, 3, 14) + TL(300, 335, ["Cost of the change", "writing, dev, translation"], 18, 800, M, "middle")
b += R(780, 330, 240, 110, W, V, 3, 14) + TL(900, 375, ["Savings", "fewer tickets, fewer errors"], 18, 800, V, "middle")
b += T(600, 560, "Use your own numbers. Distrust “every $1 in UX returns $100”.", 19, 800, M, "middle")
svg("2d-roi", b)

# dataset table (practice; figures invented, no answers)
b = T(600, 45, "Budeezy cancel flow · A/B test results (invented data)", 22, 800, V, "middle")
cols = [("", 60, 330), ("A: “Confirm”", 400, 340), ("B: “Cancel subscription”", 750, 390)]
rows = [("Users in the test", "4,000", "4,000"), ("Contacted Support within 30 days", "320 (8.0%)", "220 (5.5%)"),
        ("Accepted the retention offer", "400 (10.0%)", "380 (9.5%)"), ("Completed cancellation", "3,280 (82.0%)", "3,400 (85.0%)")]
for (h, x, w) in cols:
    if h: b += R(x, 70, w, 56, V, V, 0, 10) + T(x + w / 2, 106, h, 18, 800, W, "middle")
for i, (r, a, bb) in enumerate(rows):
    y = 135 + i * 62
    b += R(60, y, 1080, 54, PALE if i % 2 == 0 else W, LN, 1, 8) + T(80, y + 35, r, 17, 800, V) + T(570, y + 35, a, 18, 400, INK, "middle") + T(945, y + 35, bb, 18, 400, INK, "middle")
b += T(80, 420, "Significance (p-values):", 17, 800, C) + T(320, 420, "Support contacts p < 0.001 · offer p = 0.45 · completed p < 0.001", 17, 400, INK)
b += R(60, 445, 1080, 130, W, M, 2, 12, "8 6")
b += TL(85, 480, ["Cost per Support ticket: €6 · cancellations per month: 4,000 · cost of the change: €2,400",
                  "1. Which results can you trust?   2. Ship B?   3. Tickets avoided per year and ROI: ____"], 17, 400, INK, lh=1.6)
svg("2d-dataset", b)

# E2 timeline
b = T(600, 50, "Evaluation 2: 50 minutes, on your own, in one Tally form", 24, 800, V, "middle")
parts = [("A", "8 min", "Quiz", 8, V), ("B", "25 min", "Content spec", 25, C), ("C", "12 min", "Test it", 12, M), ("", "5 min", "Submit", 5, LN)]
x = 60; tot = 50; W_ = 1080
for (k, t, h, m, c) in parts:
    w = W_ * m / tot
    b += R(x, 100, w - 6, 120, c, c, 0, 10) + T(x + 14, 140, (k + " " if k else "") + t, 18, 800, W if c != LN else V) + T(x + 14, 170, h, 16, 800, W if c != LN else V)
    x += w
b += T(60, 255, "4 pts", 18, 800, V) + T(60 + 1080 * 8 / 50, 255, "10 pts", 18, 800, C) + T(60 + 1080 * 33 / 50, 255, "6 pts", 18, 800, M) + T(1140, 255, "/ 20", 18, 800, V, "end")
for i, s in enumerate(["Open the Tally link in the Zoom chat. Answer in the form.", "Your notes, the packs and the field cards are allowed.", "If Tally fails: write in a document and email it before 15:00 CET."]):
    b += dot(80, 320 + i * 55, 8, M) + T(100, 327 + i * 55, s, 19, 400, INK)
b += T(600, 520, "Read the whole form first: 1 minute well spent", 22, 800, M, "middle")
svg("2d-e2-timeline", b)
print("ok")
