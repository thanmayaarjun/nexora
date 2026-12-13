# Inline SVG diagrams for each lesson. Each returns (svg_body, viewbox_height, aria_label).
W = 720
INK = "#e2e8f0"
DIM = "#94a3b8"
LINE = "#7dd3fc"
GOLD = "#facc15"
BOX = "#1e293b"
GREEN = "#86efac"
RED = "#fca5a5"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def box(x, y, w, h, text, stroke=LINE, fill=BOX, size=15, bold=False, color=INK):
    lines = text.split("\n")
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2"/>']
    total = len(lines) * (size + 4)
    y0 = y + h / 2 - total / 2 + size
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x + w / 2}" y="{y0 + i * (size + 4):.1f}" text-anchor="middle" font-size="{size}" fill="{color}"{" font-weight=\"700\"" if bold else ""}>{esc(ln)}</text>')
    return "".join(out)


def arrow(x1, y1, x2, y2, color=LINE):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.5" marker-end="url(#ah)"/>'


def label(x, y, text, size=13, color=DIM, anchor="middle", bold=False):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}"{" font-weight=\"700\"" if bold else ""}>{esc(text)}</text>'


def rules_vs_ai():
    s = [label(20, 28, "REGULAR PROGRAM", 13, GOLD, "start", True),
         box(20, 40, 150, 56, "Rules written\nby a person"), arrow(170, 68, 220, 68),
         box(220, 40, 150, 56, "Input"), arrow(370, 68, 420, 68),
         box(420, 40, 150, 56, "Same output\nevery time"),
         label(645, 74, "Stuck on surprises", 13, RED),
         label(20, 142, "AI", 13, GOLD, "start", True),
         box(20, 154, 150, 56, "Lots of data\n& examples"), arrow(170, 182, 220, 182),
         box(220, 154, 150, 56, "Learns\npatterns", GOLD), arrow(370, 182, 420, 182),
         box(420, 154, 150, 56, "Prediction for\nsomething new"),
         label(645, 188, "Handles new cases", 13, GREEN)]
    return "".join(s), 230, "Diagram comparing a regular program, which turns rules and input into the same output, with AI, which learns patterns from data to make predictions."


def three_learning():
    s = []
    cols = [("SUPERVISED", "Labeled examples", "“dog” “muffin”", "Learns each label"),
            ("UNSUPERVISED", "Unlabeled data", "no answers given", "Finds groups itself"),
            ("REINFORCEMENT", "Try an action", "+ points / − points", "Learns best moves")]
    for i, (t, a, b, c) in enumerate(cols):
        x = 15 + i * 225
        s += [label(x + 100, 26, t, 14, GOLD, bold=True), box(x, 40, 200, 50, a), label(x + 100, 112, b, 13, DIM),
              arrow(x + 100, 120, x + 100, 146), box(x, 150, 200, 50, c, GOLD)]
    s.append('<path d="M 655 175 C 712 175 712 65 659 65" fill="none" stroke="#7dd3fc" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ah)"/>')
    s.append(label(570, 222, "↻ then repeat", 12, DIM))
    return "".join(s), 232, "Three columns: supervised learning learns labels from labeled examples, unsupervised learning finds groups in unlabeled data, and reinforcement learning learns the best moves from points."


def ai_types():
    s = [box(285, 10, 150, 44, "Types of AI", GOLD, bold=True),
         arrow(330, 54, 190, 88), arrow(390, 54, 530, 88),
         label(190, 104, "BY WHAT IT CAN DO", 12, DIM), label(530, 104, "BY WHAT IT REMEMBERS", 12, DIM),
         box(40, 116, 140, 64, "Narrow AI\n✓ exists today", GREEN), box(200, 116, 140, 64, "AGI\n? theoretical", RED),
         box(380, 116, 140, 64, "Reactive\nno memory"), box(540, 116, 140, 64, "Limited memory\nrecent past"),
         label(110, 204, "chess AI, voice assistants", 12), label(270, 204, "science fiction", 12),
         label(450, 204, "Deep Blue", 12), label(610, 204, "self-driving cars", 12)]
    return "".join(s), 220, "Tree diagram. By what it can do: Narrow AI exists today, AGI is theoretical. By what it remembers: reactive AI has no memory, limited memory AI uses the recent past."


def industries():
    s = [box(285, 90, 150, 50, "AI finds\npatterns", GOLD, bold=True)]
    spots = [(20, 20, "Health care\nX-rays"), (20, 160, "Farming\nweeds"), (550, 20, "Transportation\nroutes"), (550, 160, "Banking\nodd spending")]
    for x, y, t in spots:
        s.append(box(x, y, 150, 50, t))
        s.append(arrow(x + 150 if x < 300 else x, y + 25, 285 if x < 300 else 435, 115))
    s += [arrow(360, 140, 360, 178, GREEN), box(270, 180, 180, 40, "A person checks it", GREEN, size=14)]
    return "".join(s), 230, "Four industries, health care, farming, transportation and banking, feed into AI that finds patterns, and a person checks the result."


def next_word():
    s = [label(20, 30, "Prompt so far:", 13, DIM, "start"),
         box(20, 40, 210, 50, "“The sky is …”", GOLD, size=17),
         arrow(230, 65, 280, 65)]
    words = [("blue", 72), ("clear", 14), ("falling", 6), ("green", 2)]
    for i, (w_, p) in enumerate(words):
        y = 30 + i * 36
        s.append(label(350, y + 19, w_, 15, INK, "end"))
        s.append(f'<rect x="360" y="{y + 4}" width="{p * 3.6:.0f}" height="22" rx="4" fill="{GOLD if i == 0 else LINE}" opacity="{1 if i == 0 else 0.55}"/>')
        s.append(label(368 + p * 3.6, y + 20, f"{p}%", 13, INK, "start"))
    s.append(label(360, 186, "Picks a likely word, adds it, then predicts the next one.", 13, DIM, "start"))
    return "".join(s), 200, "Bar chart of made-up example probabilities for the next word after 'The sky is': blue 72 percent, clear 14, falling 6, green 2."


def prompt_parts():
    parts = [("TASK", "Explain how black holes\nare created", GOLD), ("FORMAT", "2 short\nparagraphs", LINE),
             ("EXTRA", "an everyday\nanalogy", LINE), ("AUDIENCE", "7th grade\nscience students", GREEN)]
    s = []
    for i, (t, d, c) in enumerate(parts):
        x = 20 + i * 172
        s += [label(x + 80, 26, t, 13, c, bold=True), box(x, 36, 160, 70, d, c, size=13)]
    s += [label(360, 140, "Weak: “tell me about space”", 15, RED),
          label(360, 168, "Strong: names the task, format, extras and audience", 15, GREEN)]
    return "".join(s), 185, "The black hole prompt split into four parts: task, format, extra and audience."


def coach_vs_shortcut():
    s = [label(180, 26, "AI AS A COACH", 14, GREEN, bold=True), label(540, 26, "AI AS A SHORTCUT", 14, RED, bold=True)]
    good = ["Explain this in simpler words", "Quiz me before the test", "Give feedback on my draft"]
    bad = ["Write my essay", "Solve my worksheet", "Paste answers without thinking"]
    for i, (g, b) in enumerate(zip(good, bad)):
        s += [box(30, 40 + i * 52, 300, 42, "✓ " + g, GREEN, size=14), box(390, 40 + i * 52, 300, 42, "✗ " + b, RED, size=14)]
    s += [label(180, 214, "You do the thinking → you learn", 13), label(540, 214, "AI does the thinking → you don’t", 13)]
    return "".join(s), 225, "Two columns. Coach uses: explain in simpler words, quiz me, give feedback. Shortcut uses: write my essay, solve my worksheet, paste answers."


def lateral_reading():
    s = [box(20, 70, 140, 60, "AI makes\na claim", GOLD), arrow(160, 100, 205, 100),
         box(205, 70, 140, 60, "Open a\nnew tab"), arrow(345, 100, 390, 100),
         box(390, 20, 140, 40, "Encyclopedia", size=14), box(390, 80, 140, 40, "News site", size=14), box(390, 140, 140, 40, "Library book", size=14),
         arrow(530, 40, 575, 80), arrow(530, 100, 575, 100), arrow(530, 160, 575, 120),
         box(575, 70, 125, 60, "Sources\nagree?", GOLD),
         label(637, 160, "yes → use it", 13, GREEN), label(637, 182, "no → drop it", 13, RED)]
    return "".join(s), 195, "Lateral reading flow: AI makes a claim, open a new tab, check an encyclopedia, news site and library book, then use the claim only if the sources agree."


def disclosure_flow():
    s = [box(20, 50, 200, 80, "1. Check what\nyour teacher allows"), arrow(220, 90, 260, 90),
         box(260, 50, 200, 80, "2. Use AI only\nin allowed ways"), arrow(460, 90, 500, 90),
         box(500, 50, 200, 80, "3. Cite it:\nprompt, tool,\ncompany, date", GOLD),
         label(360, 165, "Honest about AI help = academic integrity", 14, GREEN)]
    return "".join(s), 180, "Three steps: check what your teacher allows, use AI only in allowed ways, then cite the prompt, tool, company and date."


def bias_pipeline():
    stages = ["Collect\ndata", "Design\nthe AI", "Test\nthe AI", "Use it in\nthe world"]
    fixes = ["Include\neveryone", "Question\nchoices", "Test with\nmany people", "Keep people\nchecking"]
    s = [label(20, 22, "WHERE BIAS CAN GET IN", 12, RED, "start", True)]
    for i, (st, fx) in enumerate(zip(stages, fixes)):
        x = 20 + i * 178
        s.append(box(x, 34, 150, 62, st))
        if i < 3:
            s.append(arrow(x + 150, 65, x + 178, 65))
        s.append(arrow(x + 75, 96, x + 75, 128, GREEN))
        s.append(box(x, 130, 150, 56, fx, GREEN, size=14))
    s.append(label(20, 210, "HOW PEOPLE CAN CATCH IT (NIST)", 12, GREEN, "start", True))
    return "".join(s), 220, "Four stages, collect data, design, test and use, each with a way to catch bias: include everyone, question choices, test with many people, keep people checking."


def data_path():
    s = [box(20, 60, 130, 60, "You type\nor speak", GOLD), arrow(150, 90, 200, 90),
         box(200, 60, 140, 60, "AI service"), arrow(340, 90, 390, 90),
         box(390, 60, 140, 60, "Stored on\nservers"), arrow(530, 90, 570, 90),
         box(570, 60, 130, 60, "Used to\ntrain AI"),
         label(360, 160, "Never share: address • phone • passwords • schedule • photos", 14, RED)]
    return "".join(s), 175, "Your words go to the AI service, are stored on servers and can be used to train AI. Never share your address, phone, passwords, schedule or photos."


def energy_chart():
    data = [("2024", 415), ("2030 (forecast)", 945)]
    s = []
    for i, (yr, v) in enumerate(data):
        y = 30 + i * 70
        s.append(label(150, y + 30, yr, 15, INK, "end"))
        s.append(f'<rect x="165" y="{y + 8}" width="{v * 0.45:.0f}" height="36" rx="5" fill="{GOLD if i else LINE}"/>')
        s.append(label(175 + v * 0.45, y + 32, f"{v} TWh", 15, INK, "start", True))
    s.append(label(165, 180, "More than double in six years", 13, DIM, "start"))
    return "".join(s), 195, "Bar chart: data centers used about 415 terawatt-hours in 2024, forecast to reach about 945 by 2030."


DIAGRAMS = {f.__name__: f for f in [rules_vs_ai, three_learning, ai_types, industries, next_word, prompt_parts,
                                    coach_vs_shortcut, lateral_reading, disclosure_flow, bias_pipeline, data_path, energy_chart]}


def render(name):
    body, h, aria = DIAGRAMS[name]()
    return (f'<svg class="nx-diagram" viewBox="0 0 {W} {h}" role="img" aria-label="{esc(aria)}" '
            f'font-family="Mulish, sans-serif"><title>{esc(aria)}</title>'
            f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{LINE}"/></marker></defs>{body}</svg>')
