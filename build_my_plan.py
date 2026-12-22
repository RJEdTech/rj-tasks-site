"""Builds my-plan.html (run from the repo root: python3 build_my_plan.py). Pictures: real Canvas as the
test student (Daniel Taylor) with RJ Tasks for Students 3.0.0, Dec 21, 2026."""
import html, glob, os
from PIL import Image
FORM = ("https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=4SwuQZc-CEClZjjFdYLisQzihhIB-7hPp9L3AOSeJONUMko2MlZGRzNET1YyTU8wNUM1SjUzN01LSC4u")
SIZES = {os.path.basename(f): Image.open(f).size for f in glob.glob("assets/plan/*.webp")}
CAP = "Test student and sample classes."

def fig(img, alt, cap=CAP):
    w, h = SIZES[img]
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return (f'<figure class="ill"><a href="assets/plan/{img}"><img src="assets/plan/{img}" width="{w}" height="{h}" '
            f'alt="{html.escape(alt)}" loading="lazy"></a>{c}</figure>')

n = 0
def step(title, body, img, alt, wide=False):
    global n
    n += 1
    cls = "step wide" if wide else "step"
    return (f'<li class="{cls}" id="step-{n}"><div class="step-text"><span class="num" aria-hidden="true">{n}</span>'
            f'<h3>{title}</h3>{body}</div>{fig(img, alt)}</li>')

plan = [
 step("Open My Plan",
  "<ul><li><strong>1</strong> On your Dashboard, <strong>My Plan</strong> is the first tile in RJ Tasks. The number is how many things due soon aren't on your plan yet.</li>"
  "<li><strong>2</strong> Click <strong>Start planning</strong>. RJ Tasks asks three quick questions for each thing that's due.</li></ul>",
  "p1-start.webp", "My Plan tile and the Start planning button circled"),
 step("Pick what to work on first",
  "<p>Your work is listed with what's due soonest at the top. The first one is RJ Tasks' suggestion, but you choose.</p>",
  "p2-pick.webp", "The first assignment in the What will you work on first list circled"),
 step("Guess how long it will take",
  "<ul><li><strong>1</strong> RJ Tasks marks its guess. Pick whatever you think. A guess is fine.</li>"
  "<li><strong>2</strong> Not sure? <strong>Look at it first</strong> opens the assignment in a new tab.</li></ul>"
  "<p>After you finish, you tell RJ Tasks how long it really took, so its guesses get closer to your pace.</p>",
  "p3-time.webp", "The 45 minute guess and the Not sure link circled"),
 step("Pick a night",
  "<p>Choose the night you'll do it. Each night shows how much free time is left. Big projects and tests are split into shorter sessions on several nights; click <strong>Looks good</strong>, or <strong>Change nights</strong> to move them.</p>"
  "<p>Already late? RJ Tasks asks you to do it tonight, and reminds you to ask your teacher if you can still turn it in.</p>",
  "p4-night.webp", "The Tonight choice circled"),
 step("Plan the next one",
  "<ul><li><strong>1</strong> The dots show how much is planned.</li>"
  "<li><strong>2</strong> <strong>Plan the next one</strong> asks the same three questions for the next thing.</li>"
  "<li><strong>3</strong> Or start tonight's work right away.</li></ul>",
  "p5-next.webp", "Progress dots, Plan the next one and Start tonight's part now circled"),
 step("Each night, look at Tonight",
  "<ul><li><strong>1</strong> New homework shows up here as \"not on your plan yet.\" Plan it when it comes in, so your plan keeps up.</li>"
  "<li><strong>2</strong> <strong>Tonight</strong> lists what to do, in order, with the total time.</li>"
  "<li><strong>3</strong> <strong>Start</strong> opens the assignment. <strong>Done</strong> checks it off your plan.</li>"
  "<li><strong>4</strong> <strong>My week</strong> shows how full each night is.</li></ul>",
  "p6-tonight.webp", "Not on your plan yet, Tonight list, Start and Done, and My week circled"),
]
work = [
 step("Start opens the assignment",
  "<ul><li><strong>1</strong> On assignment, module, grades and other pages, RJ Tasks is a column on the right. Canvas moves over; nothing is covered.</li>"
  "<li><strong>2</strong> <strong>Fold</strong> tucks it to the side when you need room.</li>"
  "<li><strong>3</strong> Don't need the Tell Mr. Beyer button? The <strong>×</strong> hides it. Settings → Where it appears brings it back.</li>"
  "<li><strong>4</strong> Above your teacher's directions, an RJ Tasks box shows your teacher's steps, and tonight's part once it's on your plan.</li></ul>",
  "p7-column.webp", "The RJ Tasks column, the Fold button, the × on Tell Mr. Beyer and the RJ Tasks box on an assignment circled", wide=True),
 step("Check off your teacher's steps",
  "<ul><li><strong>1</strong> <strong>Listen</strong> reads the page to you (Canvas's Immersive Reader). <strong>Ask my teacher</strong> is in step 10.</li>"
  "<li><strong>2</strong> If your teacher numbered the steps, they're here, word for word. Check each one off as you go.</li>"
  "<li><strong>3</strong> Turn the work in on Canvas first, then click <strong>I finished it</strong>.</li></ul>"
  "<p>Your teacher's directions are still below, unchanged.</p>",
  "p8-steps.webp", "Listen and Ask my teacher, the steps checklist and I finished it circled", wide=True),
 step("Check the rubric before you turn it in",
  "<p>If the assignment has a rubric, RJ Tasks lists what your teacher will look for under <strong>Before you turn it in</strong>. Check each one off before you submit.</p>",
  "p12-rubric.webp", "The Before you turn it in checklist from the rubric circled", wide=True),
 step("Ask your teacher",
  "<ul><li><strong>1</strong> Click <strong>Ask my teacher</strong>.</li>"
  "<li><strong>2</strong> Pick how you want to start. An email opens, addressed to your teacher, with that first sentence. Finish it and press Send. RJ Tasks never sends anything for you.</li></ul>",
  "p9-ask.webp", "Ask my teacher and the three email starters circled", wide=True),
 step("Say how long it took",
  "<p>Tap the closest time, or Skip. RJ Tasks uses your answers to make its next guesses closer to your pace.</p>",
  "p10-howlong.webp", "The How long did it take choices circled", wide=True),
 step("Go to the next thing",
  "<p>RJ Tasks checks it off your plan and links to the next thing on tonight's list.</p>",
  "p11-next.webp", "The Next tonight link circled", wide=True),
 step("Fold and unfold the column",
  "<p>Folded, RJ Tasks is a thin strip on the right with the number of things missing or due today. Click the strip to open it again. It stays the way you leave it, page to page.</p>",
  "p13-folded.webp", "The folded RJ Tasks strip circled"),
]

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Plan your week with My Plan</title>
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; font-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<meta name="description" content="How to use My Plan in RJ Tasks for Students: pick a night for each thing that's due, see what to do tonight, and check off your teacher's steps.">
<link rel="icon" type="image/png" href="assets/icon-48.png">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<header class="topbar">
  <div class="wrap">
    <span class="who">Regis Jesuit · Ed Tech</span>
    <nav aria-label="Page sections"><a href="./">RJ Tasks for Students</a></nav>
  </div>
</header>
<main class="wrap walk">
  <h1>Plan your week with My Plan</h1>
  <p class="lede">My Plan helps you decide when you'll do each thing that's due, so nothing sneaks up on you. It takes about a minute per assignment. Click any picture to see it bigger.</p>
  <p class="tip">New in RJ Tasks for Students 3.0. Your plan stays on your laptop. Teachers and parents don't see it.</p>
  <ul class="jump-list"><li><a href="#plan">Plan your week</a></li><li><a href="#work">Do the work</a></li><li><a href="#more">More</a></li></ul>

  <h2 id="plan">1. Plan your week</h2>
  <ol class="steps">{''.join(plan)}</ol>
  <h2 id="work">2. Do the work</h2>
  <ol class="steps" start="{len(plan) + 1}">{''.join(work)}</ol>

  <h2 id="more">More</h2>
  <ul>
    <li><strong>My usual nights</strong> (under My week): set how much time you usually have each night, like less on game nights. RJ Tasks plans around it.</li>
    <li><strong>One thing at a time</strong>: a check box at the bottom of My Plan shows just one thing to do and uses shorter work sessions.</li>
    <li><strong>Change</strong> next to any planned item moves it to another night.</li>
    <li><strong>Don't want it?</strong> RJ Tasks Settings → <strong>My Plan</strong> turns it off. Everything else in RJ Tasks stays.</li>
    <li><strong>An idea or something broken:</strong> use the <a href="{FORM}">RJ Tasks bug report and idea form</a>. RJ sign-in required.</li>
    <li><strong>Everything else RJ Tasks does:</strong> the <a href="walkthrough.html">walkthrough</a>, <a href="make-it-yours.html">Make it yours</a> and <a href="whats-new.html">What's new</a>.</li>
  </ul>
</main>
<footer><div class="wrap">Plan your week with My Plan · Regis Jesuit High School Ed Tech · <a href="./">RJ Tasks for Students</a></div></footer>
</body>
</html>
"""
open("my-plan.html", "w").write(page)
print("my-plan.html", len(page), "steps", n)
