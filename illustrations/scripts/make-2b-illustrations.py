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

def diamond(cx, cy, w, h, fill, stroke):
    return f'<path d="M{cx-w/2} {cy} L{cx} {cy-h/2} L{cx+w/2} {cy} L{cx} {cy+h/2} Z" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
PINK = "#fde8ef"

# journey map vs user flow
b = T(300, 50, "Journey map", 26, 800, V, "middle") + T(300, 78, "the person: stages, goals, feelings", 16, 400, MU, "middle")
b += T(900, 50, "User flow", 26, 800, M, "middle") + T(900, 78, "the product: screens, choices, paths", 16, 400, MU, "middle")
b += L(600, 40, 600, 570, LN, 3)
rows = ["Stage", "Goal", "Question", "Feeling"]
for i, r in enumerate(rows):
    y = 110 + i * 100
    b += T(40, y + 45, r, 16, 800, C)
    for j in range(3):
        b += R(130 + j * 150, y, 135, 80, PALE if i % 2 == 0 else W, V, 2, 10)
b += '<path d="M150 545 C 230 505, 300 560, 390 520 S 520 470, 560 500" stroke="#e3036f" stroke-width="3" fill="none"/>'
b += T(130, 580, "feelings go up and down", 14, 400, M)
boxes = [(650, 130, "Settings"), (650, 290, "Offer"), (900, 290, "Confirm"), (1060, 130, "Done"), (900, 450, "Error")]
for (x, y, s) in boxes:
    b += R(x, y, 120, 70, W, M, 2, 10) + T(x + 60, y + 42, s, 16, 800, M, "middle")
b += L(710, 200, 710, 290, M, 2) + L(770, 325, 900, 325, M, 2) + L(960, 290, 1080, 200, M, 2) + L(960, 360, 960, 450, M, 2, "6 6")
b += diamond(840, 230, 70, 50, PINK, M) + T(840, 236, "?", 18, 800, M, "middle")
b += T(985, 420, "if it fails", 14, 400, MU)
svg("2b-journey-vs-flow", b)

# cancel flow, 7 stages, 3 content moments
stages = ["Trigger", "Find how\nto cancel", "Retention\noffer", "Confirm", "Confirmation", "Access until\nend of period", "Plus has\nended"]
qs = {1: "Where do I\ncancel?", 3: "Will I be\ncharged again?", 4: "Do I lose\nmy data?"}
b = T(600, 50, "Budeezy: cancel Plus inside the app", 26, 800, V, "middle")
for i, s in enumerate(stages):
    x = 40 + i * 163
    hl = i in qs
    b += R(x, 230, 145, 100, PINK if hl else W, M if hl else V, 3 if hl else 2, 12)
    b += TL(x + 72, 270 if "\n" in s else 286, s.split("\n"), 17, 800, M if hl else V, "middle")
    b += dot(x + 72, 230, 15, M if hl else V, str(i + 1), W, 14)
    if i < 6: b += L(x + 145, 280, x + 163, 280, V, 2)
    if hl:
        b += R(x + 2, 380, 141, 80, W, C, 2, 12, "6 4") + TL(x + 72, 412, qs[i].split("\n"), 15, 800, C, "middle")
        b += L(x + 72, 330, x + 72, 380, C, 2, "6 6")
b += T(600, 520, "Content moment = a question in the user's head that the words must answer", 19, 400, M, "middle")
svg("2b-cancel-flow", b)

# screen states
st = [("Default", "Cancel subscription", V, W, W), ("Loading", "Cancelling…", V, "#b9a3d6", W), ("Success", "Done. You won't be charged again.", "#1f7a4a", "#e8f5ee", "#1f7a4a"),
      ("Error", "We couldn't cancel. You haven't been charged.", M, PINK, M), ("Empty", "No active subscription", MU, W, MU)]
b = T(600, 55, "One action, five states: each needs words", 26, 800, V, "middle")
for i, (n, txt, c, fill, tc) in enumerate(st):
    y = 95 + i * 95
    b += T(60, y + 48, n, 22, 800, c)
    if n in ("Default", "Loading"):
        b += R(260, y + 10, 340, 62, c if n == "Default" else fill, c, 0, 31) + T(430, y + 50, txt, 20, 800, tc, "middle")
    else:
        b += R(260, y + 10, 880, 62, fill, c, 2, 12) + T(285, y + 50, txt, 19, 400 if n == "Empty" else 800, tc)
b += T(1140, 140, "sub.cancel.confirm", 15, 400, MU, "end")
svg("2b-states", b)

# decision points + string IDs
b = R(470, 40, 260, 70, V, V, 0, 12) + T(600, 83, "Tap “Cancel Plus”", 20, 800, W, "middle")
b += L(600, 110, 600, 150, V, 3) + diamond(600, 200, 220, 100, PALE, V) + T(600, 206, "Already cancelled?", 17, 800, V, "middle")
b += L(490, 200, 260, 200, V, 2) + L(260, 200, 260, 260, V, 2) + T(370, 190, "yes", 16, 800, C, "middle")
b += L(710, 200, 940, 200, V, 2) + L(940, 200, 940, 260, V, 2) + T(830, 190, "no", 16, 800, C, "middle")
b += R(90, 260, 340, 110, W, M, 2, 12) + TL(110, 295, ["“Plus ends on {endDate}.”", "sub.cancel.already.body"], 16, 800, M)
b += diamond(940, 320, 220, 100, PALE, V) + T(940, 326, "Payment pending?", 17, 800, V, "middle")
b += L(830, 320, 700, 320, V, 2) + L(700, 320, 700, 420, V, 2) + T(765, 310, "yes", 16, 800, C, "middle")
b += L(940, 370, 940, 420, V, 2) + T(955, 400, "no", 16, 800, C)
b += R(520, 420, 340, 110, W, M, 2, 12) + TL(540, 455, ["“We'll cancel once your", "last payment goes through.”", "sub.cancel.pending.body"], 15, 800, M)
b += R(880, 420, 280, 110, W, M, 2, 12) + TL(900, 455, ["Confirmation dialog", "sub.cancel.dialog.title"], 16, 800, M)
b += T(60, 570, "Every branch needs words, and every string needs an ID", 18, 400, MU)
svg("2b-decision-tree", b)

# walk the flow: 4 questions
qs4 = ["Will the user know what to do at this step?", "Will they see the right option?", "Will they understand how it helps their goal?", "Will they know they are closer to done?"]
b = R(60, 80, 330, 450, W, V, 3, 26) + R(85, 120, 280, 30, PALE, LN, 0, 6) + T(100, 141, "Settings › Subscription", 15, 800, V)
b += TL(100, 200, ["Budeezy Plus", "€4.99 a month", "Renews on 31 October"], 16, 400, MU)
b += R(100, 430, 250, 54, V, V, 0, 27) + T(225, 464, "Manage subscription", 16, 800, W, "middle")
for i, q in enumerate(qs4):
    y = 90 + i * 115
    b += dot(470, y + 40, 24, C, str(i + 1), W, 20) + R(510, y, 640, 80, W, C, 2, 12) + T(530, y + 48, q, 20, 800, V)
b += T(600, 575, "The 4 questions of a cognitive walkthrough, asked of the words", 18, 400, M, "middle")
svg("2b-walkthrough", b)

# every device
b = T(600, 50, "Same string, different places", 26, 800, V, "middle")
b += R(60, 100, 230, 420, W, V, 3, 26) + T(175, 140, "Phone", 18, 800, V, "middle") + R(85, 420, 180, 50, V, V, 0, 25) + T(175, 452, "Select a plan", 16, 800, W, "middle")
b += R(340, 120, 460, 300, W, V, 3, 12) + T(570, 160, "Desktop", 18, 800, V, "middle") + R(470, 330, 200, 50, V, V, 0, 25) + T(570, 362, "Select a plan", 16, 800, W, "middle")
b += R(850, 100, 300, 160, "#2a1f33", "#2a1f33", 0, 20) + T(870, 135, "Lock screen", 14, 800, "#ffffff")
b += R(865, 155, 270, 80, "#ffffff", LN, 0, 12) + T(880, 185, "Budeezy", 14, 800, V) + T(880, 212, "Your Plus subscription ends tomo…", 14, 400, "#2a1f33")
b += R(850, 300, 300, 120, W, M, 2, 12) + T(870, 340, "Voice assistant", 16, 800, M) + TL(870, 372, ["“Say ‘yes’ to confirm.”"], 16, 400, MU)
b += T(60, 570, "✗ “Tap here” on a desktop  ·  ✓ “Select” works everywhere  ·  check where it gets cut off", 18, 800, M)
svg("2b-devices", b)

# exercise: password reset, blank state tabs (no answers)
b = R(80, 70, 340, 480, W, V, 3, 26) + T(250, 130, "Reset your password", 20, 800, V, "middle")
b += R(110, 170, 280, 46, PALE, LN, 1, 8) + T(125, 199, "Email address", 15, 400, MU)
b += R(110, 250, 280, 50, V, V, 0, 25) + T(250, 282, "Send reset link", 16, 800, W, "middle")
b += T(560, 110, "List every state of this screen", 24, 800, V)
for i in range(6):
    y = 140 + i * 68
    b += R(560, y, 560, 52, W, C, 2, 10, "8 6") + T(580, y + 33, f"State {i+1}: ?", 18, 800, C)
svg("2b-password-exercise", b)

# voice is constant
b = f'<circle cx="600" cy="300" r="110" fill="{V}"/>' + T(600, 292, "Voice", 30, 800, W, "middle") + T(600, 326, "who we are", 18, 400, W, "middle")
places = [(170, 120, "Onboarding"), (1030, 120, "Push notification"), (170, 480, "Error message"), (1030, 480, "Help article"), (600, 560, "AI assistant"), (600, 50, "Email")]
for (x, y, s) in places:
    b += R(x - 110, y - 30, 220, 56, W, C, 2, 28) + T(x, y + 6, s, 18, 800, C, "middle") + L(x, y, 600 + (x - 600) * 0.35, 300 + (y - 300) * 0.35, LN, 2)
b += T(600, 300 + 165, "", 1)
svg("2b-voice-constant", b)

# cereal vs bank (no logos, own drawing)
b = R(110, 80, 340, 420, PINK, M, 3, 16) + T(280, 140, "CEREAL", 30, 800, M, "middle")
b += TL(280, 230, ["“Do you work in", "marketing? Please", "buy our cereal.”"], 22, 800, V, "middle")
b += T(280, 460, "bold, deadpan, recognisable", 17, 400, MU, "middle")
b += R(750, 160, 360, 230, V, V, 0, 22) + T(780, 210, "BANK", 26, 800, W) + R(780, 240, 60, 44, "#e9d7ff", "#e9d7ff", 0, 6)
b += TL(930, 450, ["Same joke on an", "overdraft warning?"], 20, 800, M, "middle")
b += T(600, 295, "→", 60, 800, C, "middle") + T(600, 560, "A voice must fit the audience and the stakes, even in an error message", 18, 400, MU, "middle")
svg("2b-cereal-vs-bank", b)

# voice chart (Budeezy)
pairs = [("Straight about money", "Preachy"), ("On your side", "An institution protecting itself"), ("Quietly encouraging", "A cheerleader"), ("Expert, in plain words", "Showing off")]
b = T(600, 50, "“The friend who is good with money and never judges you”", 22, 800, C, "middle")
b += T(330, 105, "We are…", 24, 800, V, "middle") + T(870, 105, "We are not…", 24, 800, M, "middle")
for i, (a, n) in enumerate(pairs):
    y = 130 + i * 105
    b += R(80, y, 500, 80, PALE, V, 2, 12) + T(330, y + 49, a, 22, 800, V, "middle")
    b += R(620, y, 500, 80, W, M, 2, 12) + T(870, y + 49, n, 22, 400, M, "middle")
svg("2b-voice-chart", b)

# generic test
b = R(380, 150, 440, 300, W, V, 3, 14) + T(600, 200, "Our voice", 24, 800, V, "middle")
b += TL(600, 250, ["Friendly", "Clear", "Respectful"], 24, 400, MU, "middle")
for (x, s) in [(170, "Bank"), (600, "Cereal brand"), (1030, "Hospital")]:
    b += R(x - 110, 490, 220, 60, PALE, C, 2, 30) + T(x, 528, s + " ✓", 20, 800, C, "middle")
    b += L(x, 490, 600, 450, LN, 2, "6 6")
b += T(600, 90, "Could a bank, a cereal brand and a hospital all sign it?", 24, 800, M, "middle")
b += T(600, 125, "If yes, it is too generic", 18, 400, MU, "middle")
svg("2b-generic-test", b)

# how we talk (style guide checklist)
items = ["Words we use and avoid", "We and you; present tense, active voice", "Contractions, case, punctuation", "Numbers, dates, currencies",
         "Jargon policy per audience", "Humour and emoji rules", "Examples per component", "Notes per language"]
b = T(600, 55, "How we talk: what the voice guide decides", 24, 800, V, "middle")
for i, s in enumerate(items):
    x = 90 + (i % 2) * 530; y = 100 + (i // 2) * 110
    b += R(x, y, 490, 80, W, C, 2, 12) + f'<path d="M{x+30} {y+42} l12 12 l22 -26" stroke="{M}" stroke-width="5" fill="none"/>' + T(x + 85, y + 48, s, 19, 800, V)
svg("2b-how-we-talk", b)

# dark patterns
b = T(600, 50, "Voice is not a licence to manipulate", 26, 800, V, "middle")
cards = [("Confirmshaming", ["No thanks, I don't", "like saving money"]), ("Trick wording", ["Don't keep my", "subscription active?"]), ("Pre-ticked consent", ["\u2611 Send me offers", "from partners"])]
for i, (h, ls) in enumerate(cards):
    x = 50 + i * 380
    b += R(x, 110, 340, 300, W, M, 3, 16) + T(x + 170, 160, h, 22, 800, M, "middle")
    b += R(x + 25, 200, 290, 130, PINK, M, 1, 10) + TL(x + 170, 255, ls, 19, 400, "#2a1f33", "middle")
    b += dot(x + 300, 205, 22, M, "\u2717", W, 22)
b += T(600, 480, "EU: pre-ticked boxes are not valid consent (Planet49, 2019)", 19, 800, C, "middle")
b += T(600, 520, "Online platforms must not deceive or manipulate users (DSA, Art. 25)", 19, 800, C, "middle")
svg("2b-dark-patterns", b)

# chart exercise (empty)
b = T(600, 50, "Users should describe Budeezy as …", 24, 800, C, "middle")
b += T(330, 105, "We are…", 24, 800, V, "middle") + T(870, 105, "We are not…", 24, 800, M, "middle")
for i in range(4):
    y = 130 + i * 105
    b += R(80, y, 500, 80, W, V, 2, 12, "8 6") + R(620, y, 500, 80, W, M, 2, 12, "8 6")
b += T(600, 580, "Then: could a bank, a cereal brand and a hospital all sign it?", 18, 400, MU, "middle")
svg("2b-chart-exercise", b)

# four tones, one voice
tones = [("Monthly summary", "matter-of-fact", "You spent €1,240 in September, €60 less than August."),
         ("Goal reached", "warm, still factual", "You saved €500 for your trip. That's your goal."),
         ("Failed payment", "calm, direct", "Your payment for Plus didn't go through. Update your card."),
         ("Security alert", "serious, urgent", "New sign-in from Lyon, France. Wasn't you? Secure your account.")]
b = T(600, 45, "Same voice, four tones", 26, 800, V, "middle")
for i, (h, t, s) in enumerate(tones):
    y = 75 + i * 128
    b += R(50, y, 1100, 108, W if i < 3 else PINK, C if i < 3 else M, 2, 14)
    b += T(75, y + 42, h, 21, 800, V) + T(75, y + 76, t, 17, 400, C)
    b += T(400, y + 62, "“" + s + "”", 19, 400, "#2a1f33")
svg("2b-four-tones", b)

# tone matrix
cols2 = ["Moment", "User feels", "Tone", "Sounds like"]
rows2 = [("Deciding to cancel", "Uncertain", "Neutral, factual", "You'll keep Plus until 31 October."),
         ("Retention offer", "Impatient", "Brief, low-key", "Stay for €2.49 a month? · No thanks"),
         ("Cancellation done", "Relieved", "Reassuring", "Done. You won't be charged again."),
         ("Something went wrong", "Worried", "Calm, responsible", "We couldn't cancel. You haven't been charged.")]
xs = [50, 330, 520, 720]
b = ""
for j, c in enumerate(cols2): b += T(xs[j] + 10, 70, c, 20, 800, (V, C, M, MU)[j])
for i, r in enumerate(rows2):
    y = 95 + i * 115
    b += R(40, y, 1120, 95, PALE if i % 2 == 0 else W, LN, 1, 10)
    for j, v in enumerate(r): b += T(xs[j] + 10, y + 55, v, 17 if j == 3 else 18, 800 if j in (0, 3) else 400, (V, C, M, "#2a1f33")[j])
b += T(600, 575, "The voice stays the same; the tone follows the user's feeling", 18, 400, M, "middle")
svg("2b-tone-matrix", b)

# AI assistant: honest vs fake-human
b = T(300, 50, "✗ Pretends to be human", 24, 800, M, "middle") + T(900, 50, "✓ Easy, and honest", 24, 800, V, "middle")
b += L(600, 30, 600, 570, LN, 3)
b += R(60, 90, 480, 80, PINK, M, 2, 16) + T(80, 125, "Hi, I'm Sophie 😊 I totally", 18, 400, "#2a1f33") + T(80, 152, "understand how you feel.", 18, 400, "#2a1f33")
b += R(60, 190, 480, 80, PINK, M, 2, 16) + T(80, 225, "Sure, you can afford it!", 18, 400, "#2a1f33") + T(80, 252, "Booking it for you now…", 18, 400, "#2a1f33")
b += R(60, 290, 480, 60, PINK, M, 2, 16) + T(80, 327, "(typing… typing…)", 18, 400, MU)
b += R(660, 90, 480, 80, PALE, V, 2, 16) + T(680, 125, "I'm Budeezy's AI assistant. I can", 18, 400, "#2a1f33") + T(680, 152, "look at your budgets, not your bank login.", 18, 400, "#2a1f33")
b += R(660, 190, 480, 80, PALE, V, 2, 16) + T(680, 225, "In March you have €420 left after bills.", 18, 400, "#2a1f33") + T(680, 252, "Want to see the details?", 18, 400, "#2a1f33")
b += R(660, 290, 480, 60, W, V, 2, 30) + T(900, 327, "Talk to a person", 18, 800, V, "middle")
b += TL(900, 420, ["Says it's AI · no feelings · honest limits", "confirms before money moves · a person is one tap away"], 17, 800, C, "middle")
b += T(300, 420, "over-trust, oversharing, feeling deceived", 17, 800, M, "middle")
svg("2b-ai-assistant", b)

# exercise: four moments (empty bubbles)
mom = ["Success", "Failed payment", "Account deletion", "AI assistant: “Can I afford a holiday in March?”"]
b = T(600, 50, "Write four moments in the same voice", 24, 800, V, "middle")
for i, m in enumerate(mom):
    x = 60 + (i % 2) * 550; y = 90 + (i // 2) * 240
    b += T(x, y + 25, m, 19, 800, C) + R(x, y + 45, 520, 150, W, V, 2, 18, "8 6")
    b += f'<path d="M{x+40} {y+195} l0 25 l25 -25 z" fill="{W}" stroke="{V}" stroke-width="2"/>'
svg("2b-four-moments", b)

# does the voice travel
b = T(600, 50, "Does the voice travel?", 26, 800, V, "middle")
mk = [(200, "France", ["“The friend” → tu?", "Finance usually says vous"]),
      (600, "Germany", ["“The friend” → du?", "Finance usually says Sie"]),
      (1000, "UAE", ["Arabic has a masculine", "and a feminine “you”"])]
for (x, n, ls) in mk:
    b += f'<circle cx="{x}" cy="230" r="120" fill="{PALE}" stroke="{C}" stroke-width="3"/>' + T(x, 200, n, 26, 800, V, "middle")
    b += TL(x, 245, ls, 17, 400, MU, "middle")
b += R(150, 420, 900, 120, W, M, 2, 16)
b += T(600, 465, "The voice (who we are) stays. Its expression adapts:", 20, 800, M, "middle")
b += T(600, 505, "formality, directness, humour. Hypotheses to test with local users.", 20, 400, MU, "middle")
svg("2b-voice-travels", b)
print("ok")
