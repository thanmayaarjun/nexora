"""Builds Nexora's lesson, world, quest, achievements and sources pages.

Lesson titles and "Based on" lines come from lessons.json. Lesson text, examples, activities and quizzes come
from content.py, diagrams from diagrams.py, and citations from citations.py.

Run from the repository root:  python3 tools/build.py tools/lessons.json .
"""
import html
import json
import re
import os
import sys

DATA = json.load(open(sys.argv[1], encoding="utf-8"))
ROOT = sys.argv[2]
LETTERS = "ABCD"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import diagrams
from content import LESSONS as CONTENT

WORLDS = [
    dict(id=1, name="AI Foundations", tagline="What AI actually is, and how a machine can learn from examples.",
         cover="world1-cover.jpeg", cover_alt="A robot hand and a human hand reaching toward glowing AI letters", badge_img="badge-world1.png"),
    dict(id=2, name="The AI Toolbox", tagline="Chatbots, prompts, and using AI for school without getting burned.",
         cover="world2-cover.jpeg", cover_alt="A laptop screen showing a chatbot asking “What can I help with?”", badge_img="badge-world2.png"),
    dict(id=3, name="The Ethics Dimension", tagline="Bias, privacy, cheating, and who gets to make the rules.",
         cover="world3-cover.jpeg", cover_alt="A glowing network of dots and lines shaped like a brain on a pedestal", badge_img="badge-world3.png"),
]
for w in WORLDS:
    w["module_title"] = next(m["title"] for m in DATA["modules"] if m["num"] == w["id"])
    w["lessons"] = [l for l in DATA["lessons"] if l["num"].startswith(f"{w['id']}.")]
    for l in w["lessons"]:
        l["id"] = l["num"].replace(".", "-")
    assert len(w["lessons"]) == 4


def esc(s):
    return html.escape(s, quote=True)


def head(prefix):
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Nexora</title>
    <link rel="icon" href="data:," />
    <link rel="stylesheet" href="{prefix}style.css" />
    <script src="{prefix}js/nexora.js" defer></script>
  </head>"""


def header(prefix, active):
    links = [("index.html", "Home"), ("quest.html", "Quest"), ("achievements.html", "Achievements"), ("sources.html", "Sources")]
    nav = "\n".join(
        f'        <a{" class=\"active\" aria-current=\"page\"" if name == active else ""} href="{prefix}{href}">{name}</a>'
        for href, name in links
    )
    return f"""
    <span id="top" class="nx-top-anchor"></span>
    <header class="site-header">
      <a class="site-logo" href="{prefix}index.html">
        <img src="{prefix}assets/images/logo.png" width="36" height="24" alt="Nexora logo: a pixel-art laptop" />
        <span>Nexora</span>
      </a>
      <nav class="ai-nav-links" aria-label="Main navigation">
{nav}
      </nav>
      <a class="nav-xp" href="{prefix}achievements.html" title="Your XP and rank">
        <strong data-xp-total>0</strong> XP <span data-rank>Rookie</span>
      </a>
    </header>"""


def footer(prefix):
    return f"""
    <footer class="ai-footer">
      <strong>✦ Nexora</strong>
      <span>An AI learning site for high school students, 2026–27 •
        <a href="{prefix}sources.html">Sources</a></span>
      <a href="#top">Back to top ↑</a>
    </footer>"""


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.rstrip() + "\n")


def all_lessons():
    for w in WORLDS:
        for i, l in enumerate(w["lessons"]):
            yield w, i, l


ORDER = [l["id"] for _, _, l in all_lessons()]


def lesson_href(prefix, lid):
    return f"{prefix}modules/world{lid.split('-')[0]}/quest-world{lid}.html"


# ---------------------------------------------------------------- lesson pages

def question_html(n, q):
    name = f"q{n}"
    if q.get("type") == "tf":
        choices = [("T", "True", q["why_true"]), ("F", "False", q["why_false"])]
    else:
        choices = [(LETTERS[i], f"{LETTERS[i]}. {t}", why) for i, (t, why) in enumerate(q["options"])]
    choices = [(v, t, re.sub(r"^(Right|Not quite|No)\.\s+", "", why)) for v, t, why in choices]
    labels = "\n".join(
        f'              <label><input type="radio" name="{name}" value="{v}" data-why="{esc(why)}" /> <span>{esc(t)}</span></label>'
        for v, t, why in choices
    )
    return f'''          <fieldset class="nx-question" data-question data-answer="{q['answer']}">
            <legend><span>{n}.</span> {esc(q['q'])}</legend>
{labels}
            <p class="nx-explain" data-explain hidden aria-live="polite"><strong></strong><span></span></p>
          </fieldset>'''


def activity_html(a):
    if a["type"] == "prompt":
        checks = [("task", "Says exactly what to do (explain, describe, compare, list…)"),
                  ("audience", "Says who it’s for (a grade, an age, beginners…)"),
                  ("format", "Sets a length or format (2 paragraphs, 5 bullets, 100 words…)"),
                  ("extra", "Adds a detail that shapes the answer (an example, an analogy, a tone…)")]
        lis = "\n".join(f'            <li data-check="{k}"><span aria-hidden="true">○</span> {esc(t)}</li>' for k, t in checks)
        return f'''        <form data-activity data-activity-type="prompt">
          <p>{esc(a['intro'])}</p>
          <p class="nx-weak-prompt">Weak prompt: <q>{esc(a['weak'])}</q></p>
          <label class="nx-prompt-label" for="prompt-box">Your better prompt</label>
          <textarea id="prompt-box" rows="4" data-prompt-input placeholder="Example start: Explain…"></textarea>
          <ul class="nx-checklist" aria-live="polite">
{lis}
          </ul>
          <button type="submit" class="ai-card-button">Check my prompt</button>
          <p class="nx-feedback" data-activity-feedback aria-live="polite"></p>
        </form>'''
    opts = "".join(f'<option value="{esc(o)}">{esc(o)}</option>' for o in a["options"])
    items = "\n".join(f'''          <li data-answer="{esc(ans)}" data-why="{esc(why)}" data-hint="{esc(hint)}">
            <span class="nx-sort-text">{esc(text)}</span>
            <select aria-label="Category for: {esc(text)}"><option value="">Choose…</option>{opts}</select>
            <small data-item-note aria-live="polite"></small>
          </li>''' for text, ans, why, hint in a["items"])
    return f'''        <form data-activity data-activity-type="sort">
          <p>{esc(a['intro'])}</p>
          <ul class="nx-sort">
{items}
          </ul>
          <p class="nx-feedback" data-activity-feedback aria-live="polite"></p>
        </form>'''


def build_lesson(w, idx, l):
    prefix = "../../"
    lid = l["id"]
    c = CONTENT[l["num"]]
    paras = "\n".join(f"        <p>{esc(p)}</p>" for p in c["paragraphs"])
    examples = "\n".join(f'''        <div class="nx-callout">
          <h3>{esc(t)}</h3>
          <p>{body}</p>
        </div>''' for t, body in c["examples"])
    quiz = "\n".join(question_html(n, q) for n, q in enumerate(c["quiz"], 1))
    total = len(c["quiz"])
    pos = ORDER.index(lid)
    nxt = ORDER[pos + 1] if pos + 1 < len(ORDER) else None
    nav_next = (
        f'<a class="ai-card-button" href="{lesson_href(prefix, nxt)}">Next lesson →</a>'
        if nxt else f'<a class="ai-card-button" href="{prefix}achievements.html">See your achievements →</a>'
    )
    page = head(prefix) + f"""
  <body class="page-shell">{header(prefix, "Quest")}
    <main class="page-content nx-lesson" data-lesson="{lid}">
      <p class="nx-crumbs"><a href="{prefix}quest.html">Quest</a> / <a href="../module-world-{w['id']}.html">{esc(w['module_title'])}</a> / Lesson {l['num']}</p>
      <section class="page-hero">
        <p class="ai-eyebrow">WORLD {w['id']} • LESSON {l['num']}</p>
        <h1>{esc(l['title'])}</h1>
        <p class="nx-based-on">{esc(l['based_on'])}</p>
        <p class="nx-meta">Activity 5 XP + quiz 20 XP. <span data-lesson-status="{lid}" class="nx-status">Not started</span></p>
      </section>

      <section class="nx-panel nx-reading">
{paras}
      </section>

      <figure class="nx-panel nx-figure">
        {diagrams.render(c['diagram'])}
        <figcaption>{c['caption']}</figcaption>
      </figure>

      <section class="nx-panel nx-examples" aria-labelledby="ex-{lid}">
        <p class="ai-eyebrow">IN THE REAL WORLD</p>
        <h2 id="ex-{lid}">Real-world examples</h2>
{examples}
        <p class="nx-small">Full citations are on the <a href="{prefix}sources.html">Sources</a> page.</p>
      </section>

      <section class="nx-panel nx-activity" aria-labelledby="act-{lid}">
        <p class="ai-eyebrow">TRY IT (+5 XP)</p>
        <h2 id="act-{lid}">Hands-on activity</h2>
{activity_html(c['activity'])}
      </section>

      <section class="nx-panel nx-quiz" aria-labelledby="quiz-{lid}">
        <p class="ai-eyebrow">QUIZ (+20 XP)</p>
        <h2 id="quiz-{lid}">Lesson {l['num']} Quiz</h2>
        <p class="nx-small">Pick an answer and you’ll find out right away why it’s right or wrong. Your first pick counts. Get {-(-total * 7 // 10)} of {total} to pass.</p>
        <form data-quiz data-total="{total}">
{quiz}
          <p class="nx-feedback" data-quiz-result aria-live="polite"></p>
          <button type="button" class="ai-card-button nx-secondary" data-quiz-retry hidden>Try again</button>
        </form>
      </section>

      <nav class="nx-lesson-nav" aria-label="Lesson navigation">
        <a class="ai-card-button nx-secondary" href="../module-world-{w['id']}.html">← Back to World {w['id']}</a>
        {nav_next}
      </nav>
    </main>{footer(prefix)}
  </body>
</html>"""
    write(f"modules/world{w['id']}/quest-world{lid}.html", page)


# ---------------------------------------------------------------- module pages

def build_module(w):
    prefix = "../"
    cards = "\n".join(f"""        <article class="source-card nx-lesson-card">
          <p class="ai-eyebrow">LESSON {l['num']} • 25 XP</p>
          <h3>{esc(l['title'])}</h3>
          <p><span class="nx-status" data-lesson-status="{l['id']}">Not started</span></p>
          <a class="ai-card-button" href="world{w['id']}/quest-world{l['id']}.html">Open lesson →</a>
        </article>""" for l in w["lessons"])
    page = head(prefix) + f"""
  <body class="page-shell">{header(prefix, "Quest")}
    <main class="page-content">
      <p class="nx-crumbs"><a href="{prefix}quest.html">Quest</a> / World {w['id']}</p>
      <section class="page-hero nx-module-hero">
        <img class="nx-module-badge" src="{prefix}assets/images/{w['badge_img']}" width="140" height="140" alt="{esc(w['name'])} badge" />
        <div>
          <p class="ai-eyebrow">WORLD {w['id']}: {esc(w['name']).upper()} • 4 LESSONS • 100 XP</p>
          <h1>{esc(w['module_title'])}</h1>
          <p>Pass the quiz in all four lessons to earn the {esc(w['name'])} badge.</p>
          <div class="nx-world-progress">
            <span data-world-status="{w['id']}">○ NOT STARTED</span>
            <div class="ai-progress-track" data-world-bar="{w['id']}"><div style="width: 0%"></div></div>
          </div>
        </div>
      </section>

      <section class="nx-lesson-grid">
{cards}
      </section>
    </main>{footer(prefix)}
  </body>
</html>"""
    write(f"modules/module-world-{w['id']}.html", page)


# ---------------------------------------------------------------- quest page

def build_quest():
    cards = []
    for w in WORLDS:
        lis = "\n".join(
            f'              <li><a class="quest-link" href="{lesson_href("", l["id"])}">{esc(l["title"])}</a> <span class="nx-status" data-lesson-status="{l["id"]}">Not started</span></li>'
            for l in w["lessons"]
        )
        cards.append(f"""        <article class="ai-card">
          <div class="ai-card-image" style="background-image: url('assets/images/{w['cover']}')" role="img" aria-label="{esc(w['cover_alt'])}">
            <span>WORLD 0{w['id']}</span>
          </div>
          <div class="ai-card-body">
            <div class="ai-card-topline">
              <span>BEGINNER • 100 XP</span>
              <span data-world-status="{w['id']}">○ NOT STARTED</span>
            </div>
            <h3>{esc(w['name'])}</h3>
            <p>{esc(w['module_title'])}</p>
            <ol class="quest-item-list">
{lis}
            </ol>
            <a class="ai-card-button" href="modules/module-world-{w['id']}.html">Enter world →</a>
          </div>
        </article>""")
    page = head("") + f"""
  <body class="page-shell">{header("", "Quest")}
    <main class="page-content">
      <section class="page-hero">
        <p class="ai-eyebrow">YOUR LEARNING PATH</p>
        <h1>Quest map</h1>
        <p>There are 12 lessons split across three worlds. Each lesson has a diagram, real-world examples, a hands-on activity (5 XP) and a short quiz (20 XP). Pass all four quizzes in a world and you get that world's badge. You can go in any order, but World 1 is the place to start if AI is new to you.</p>
        <div class="nx-world-progress">
          <span>LESSONS PASSED: <strong data-lessons-passed>0 / 12</strong></span>
          <div class="ai-progress-track" data-progress-bar="lessons" role="progressbar" aria-label="Lessons passed" aria-valuemin="0" aria-valuemax="12" aria-valuenow="0"><div style="width: 0%"></div></div>
        </div>
      </section>

      <section class="ai-card-grid">
{chr(10).join(cards)}
      </section>
    </main>{footer("")}
  </body>
</html>"""
    write("quest.html", page)


# ---------------------------------------------------------------- achievements

def build_achievements():
    badges = "\n".join(f"""        <article class="achievement-card nx-badge-card" data-badge="{w['id']}">
          <p class="ai-eyebrow">BADGE 0{w['id']}</p>
          <img class="achievement-badge-image" src="assets/images/{w['badge_img']}" width="220" height="220" alt="{esc(w['name'])} badge" />
          <h3>World {w['id']}: {esc(w['name'])}</h3>
          <p>Pass the quiz in all four lessons of {esc(w['module_title'])}.</p>
          <div class="ai-progress-track" data-world-bar="{w['id']}"><div style="width: 0%"></div></div>
          <span class="achievement-status"><span data-badge-icon>☆</span> <span data-badge-label>LOCKED • 0 / 4</span></span>
          <a class="quest-link nx-badge-link" href="modules/module-world-{w['id']}.html">Go to World {w['id']} →</a>
        </article>""" for w in WORLDS)
    rows = "\n".join(
        f'            <li><a class="quest-link" href="{lesson_href("", l["id"])}">{l["num"]} {esc(l["title"])}</a> <span class="nx-status" data-lesson-status="{l["id"]}">Not started</span></li>'
        for _, _, l in all_lessons()
    )
    page = head("") + f"""
  <body class="page-shell">{header("", "Achievements")}
    <main class="page-content">
      <section class="page-hero">
        <p class="ai-eyebrow">PLAYER PROGRESS</p>
        <h1>Achievements</h1>
        <p>Your XP, rank and badges. There's no account, so your progress is saved in this browser only. If you switch devices or clear your browser data, you'll start over.</p>
      </section>

      <section class="ai-progress nx-stats">
        <div class="nx-stat"><strong data-xp-total>0</strong><span>of <span data-xp-max>300</span> XP</span></div>
        <div class="nx-stat"><strong data-rank>Rookie</strong><span>Current rank</span></div>
        <div class="nx-stat"><strong data-lessons-passed>0 / 12</strong><span>Lessons passed</span></div>
        <div class="nx-stat"><strong data-worlds-completed>0 / 3</strong><span>Badges earned</span></div>
        <p class="nx-ranks">Ranks: Rookie (0 XP) → Explorer (50) → Navigator (125) → Specialist (200) → AI Champion (300)</p>
      </section>

      <section class="page-grid nx-badge-grid">
{badges}
      </section>

      <section class="nx-panel">
        <h2>Lesson log</h2>
        <ol class="quest-item-list nx-quest-log">
{rows}
        </ol>
        <button type="button" class="ai-card-button nx-secondary" data-reset-progress>Reset my progress</button>
      </section>
    </main>{footer("")}
  </body>
</html>"""
    write("achievements.html", page)


# ---------------------------------------------------------------- sources

def build_sources():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from citations import WORKS, IMAGES

    def entry(text, url, acc):
        link = f'<a href="https://{url}">{esc(url)}</a>'
        return f"{text} {link}." + (f" {acc}" if acc else "")

    def sort_key(item):
        t = re.sub(r"<[^>]+>", "", item[1]).lstrip('"‘“')
        t = re.sub(r"^(The|A|An) ", "", t)
        t = t.replace("2025 AI Index", "Two Thousand Twenty-Five AI Index")  # MLA files numerals as spelled out
        return t.lower()

    works = "\n".join(
        f'          <li>{entry(t, u, a)} <span class="nx-cite-tag">Lesson {", ".join(ls)}</span></li>'
        for ls, t, u, a in sorted(WORKS, key=sort_key)
    )
    images = "\n".join(
        f'          <li>{entry(t, u, a)} <span class="nx-cite-tag">{label}</span></li>'
        for label, t, u, a in sorted(IMAGES, key=sort_key)
    )
    page = head("") + f"""
  <body class="page-shell">{header("", "Sources")}
    <main class="page-content">
      <section class="page-hero">
        <p class="ai-eyebrow">REFERENCES</p>
        <h1>Sources</h1>
        <p>Works cited in MLA style (9th edition). The tag after each entry shows which lesson uses it.</p>
      </section>

      <section class="source-card nx-source-group">
        <h3>Project documents (PDF)</h3>
        <ul class="nx-reference-list">
          <li><a href="docs/resources-and-ai-reflection.pdf">Resources and AI Reflection</a>: our tech stack, full Works Cited, and how we used AI to build Nexora (4 pages).</li>
          <li><a href="docs/student-copyright-checklist.pdf">Student Copyright Checklist</a>: every image, font and piece of content, with its source and permission (2 pages).</li>
        </ul>
      </section>

      <section class="source-card nx-source-group">
        <h3>Works Cited</h3>
        <ul class="nx-reference-list nx-mla">
{works}
        </ul>
      </section>

      <section class="source-card nx-source-group">
        <h3>Image Credits</h3>
        <ul class="nx-reference-list nx-mla">
{images}
        </ul>
        <p>Photos are used under the Unsplash License.</p>
      </section>

      <section class="source-card nx-source-group">
        <h3>Tech stack</h3>
        <ul class="nx-reference-list">
          <li><strong>HTML5 and CSS3</strong>: one HTML file per page and one stylesheet. No CSS framework.</li>
          <li><strong>Plain JavaScript</strong> (no frameworks or libraries): quizzes with instant feedback, activities, XP, ranks and badges.</li>
          <li><strong>Browser localStorage</strong>: saves progress on your own device. No accounts, cookies or tracking.</li>
          <li><strong>Inline SVG</strong>: the lesson diagrams, with text descriptions for screen readers.</li>
          <li><strong>Python 3</strong>: a small script in the “tools” folder that builds the lesson pages from one content file.</li>
          <li><strong>Git and GitHub</strong>: version control.</li>
        </ul>
      </section>

      <section class="source-card nx-credits">
        <h3>Fonts</h3>
        <p>The fonts are Mulish, Pixelify Sans and Press Start 2P, all used under the SIL Open Font License.</p>
      </section>
    </main>{footer("")}
  </body>
</html>"""
    write("sources.html", page)


for w in WORLDS:
    for i, l in enumerate(w["lessons"]):
        build_lesson(w, i, l)
    build_module(w)
build_quest()
build_achievements()
build_sources()
print("built")
