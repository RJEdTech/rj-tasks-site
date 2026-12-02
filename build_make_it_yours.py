"""Builds make-it-yours.html (run from the repo root: python3 build_make_it_yours.py). Pictures: real Canvas as the test student
(Daniel Taylor), and the real RJ Tasks Settings page."""
import html
FORM = ("https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=4SwuQZc-CEClZjjFdYLisQzihhIB-7hPp9L3AOSeJONUMko2MlZGRzNET1YyTU8wNUM1SjUzN01LSC4u")
STORE = "https://microsoftedge.microsoft.com/addons/detail/rj-tasks-for-students/bpmcgpoplgdeklojcndcjmdffjmkaeji"
SIZES = {}
from PIL import Image
import glob, os
for f in glob.glob("assets/mi/*.webp"):
    SIZES[os.path.basename(f)] = Image.open(f).size
CAP = "Test student and sample classes."

def fig(img, alt, cap=CAP):
    w, h = SIZES[img]
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return (f'<figure class="ill"><a href="assets/mi/{img}"><img src="assets/mi/{img}" width="{w}" height="{h}" '
            f'alt="{html.escape(alt)}" loading="lazy"></a>{c}</figure>')

n = 0
def step(title, body, img, alt, wide=False, cap=CAP):
    global n
    n += 1
    cls = "step wide" if wide else "step"
    return (f'<li class="{cls}" id="step-{n}"><div class="step-text"><span class="num" aria-hidden="true">{n}</span>'
            f'<h3>{title}</h3>{body}</div>{fig(img, alt, cap)}</li>')

see = [
 step("Use Card View on your Dashboard",
  "<p>Grades, missing work and what's due show up on your class <strong>cards</strong>. If your Dashboard is a list, switch it:</p>"
  "<ul><li><strong>1</strong> Click the <strong>⋮</strong> at the top right of the Dashboard.</li>"
  "<li><strong>2</strong> Choose <strong>Card View</strong>.</li></ul>"
  f'<p>Don\'t see RJ Tasks at all? <a href="{STORE}">Get it from the Edge Add-ons store</a>.</p>',
  "mi-cardview.webp", "Dashboard menu open with Card View circled"),
 step("Read each class card",
  "<ul><li><strong>1</strong> Your grade in that class. <strong>Set goal</strong> shows what it would take to reach the grade you want.</li>"
  "<li><strong>2</strong> Missing work. Click it to list each one.</li>"
  "<li><strong>3</strong> New feedback and announcements from your teacher.</li>"
  "<li><strong>4</strong> What's due next in that class. Click one to open it.</li></ul>",
  "mi-card.webp", "One class card with the grade, missing chip, new from teacher chip and Due next list circled"),
 step("Scroll down for your widgets",
  "<p>Under your class cards:</p><ul><li><strong>1</strong> <strong>Up Next</strong>: your next 5 things to do.</li>"
  "<li><strong>2</strong> <strong>Semester GPA</strong>: an estimate, not your official GPA. The official one is in myRJ.</li>"
  "<li><strong>3</strong> <strong>Quick notes</strong>: type a reminder right on your Dashboard.</li></ul>",
  "mi-widgets.webp", "Up Next, Semester GPA and Quick notes widgets below the class cards", wide=True),
]
yours = [
 step("Open Settings",
  "<p>Click the <strong>gear</strong> next to <strong>Tasks</strong>. Settings opens in a new tab. Changes save on their own.</p>",
  "mi-gear.webp", "The gear next to Tasks, circled"),
 step("Pick a theme, card size and rounded corners",
  "<p>Under <strong>Dashboard card look</strong>:</p><ul><li><strong>1</strong> A <strong>theme</strong>: Classic RJ, Pastel, Neon, Sunset, Ocean, Forest, Midnight or High contrast.</li>"
  "<li><strong>2</strong> <strong>Card size</strong>: Compact fits more classes on the screen.</li>"
  "<li><strong>3</strong> <strong>Rounded, raised cards</strong>.</li></ul>"
  "<p>Go back to your Dashboard to see it.</p>",
  "mi-set-cards.webp", "Settings: Dashboard card look with the themes, card size and Rounded, raised cards circled", cap="The RJ Tasks Settings page."),
 step("Take the glare off the white",
  "<p>Under <strong>Page background</strong>, try <strong>Warm paper</strong> or <strong>Cool gray</strong>. Or check <strong>Dark mode for Canvas</strong>.</p>"
  "<p>Quizzes stay light, and anything your teachers post keeps the colors they chose.</p>",
  "mi-set-glare.webp", "Settings: Page background choices and Dark mode", cap="The RJ Tasks Settings page."),
 step("Change one class's color or name",
  "<p>This is Canvas's own menu, so it also shows in the Canvas app.</p>"
  "<ul><li><strong>1</strong> Click the <strong>⋮</strong> on a class card.</li><li><strong>2</strong> Stay on <strong>Color</strong>.</li>"
  "<li><strong>3</strong> Pick a color, or type a nickname above it.</li><li><strong>4</strong> Click <strong>Apply</strong>.</li></ul>"
  "<p>Your colors show when the theme is <strong>Canvas colors</strong>.</p>",
  "mi-color.webp", "Card menu with Color tab, color choices and Apply circled"),
 step("Hide cards you don't use",
  "<p>Go to <strong>Courses</strong> → <strong>All Courses</strong>. Click the <strong>☆</strong> next to each class you want on your Dashboard <strong>(1)</strong>.</p>"
  "<p>Once you star one, only starred classes show. Clubs and resource pages stay in Courses.</p>",
  "mi-stars.webp", "All Courses page with the Favorite star column circled", wide=True),
]
track = [
 step("Quick notes or a task?",
  "<ul><li><strong>1</strong> The <strong>Notes</strong> tab holds short reminders with no due date.</li>"
  "<li><strong>2</strong> <strong>Has a due date?</strong> Click <strong>Add a task instead</strong>. It shows in Up Next and in Canvas.</li>"
  "<li><strong>3</strong> Type your note here. <strong>Copy</strong> moves it into Word.</li></ul>"
  "<p>Class and lecture notes go in OneNote or Word.</p>",
  "mi-notes.webp", "Notes tab with Add a task instead and the notes box circled"),
 step("Check off work you turned in on paper",
  "<p>Some work never gets turned in online. Click the <strong>✓</strong> <strong>(1)</strong> to clear it from your list. It's also marked done in Canvas's planner.</p>",
  "mi-check.webp", "Up Next with the check button circled"),
 step("Get confetti",
  "<p>Finish all of a class's work and you get confetti. It's on unless you turned it off: Settings → <strong>Extras</strong>.</p>",
  "mi-set-confetti.webp", "Settings: Extras with Confetti when you finish a class's work", wide=True, cap="The RJ Tasks Settings page."),
]

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Make RJ Tasks yours</title>
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; font-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<meta name="description" content="Themes, card colors, page background, quick notes, widgets and more in RJ Tasks for Students: where to find each one.">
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
  <h1>Make RJ Tasks yours</h1>
  <p class="lede">Themes, colors, notes, grades on your cards: most of what students asked for is already in RJ Tasks for Students. Here's where to find each one. Click any picture to see it bigger.</p>
  <p class="tip">Only your Dashboard, menus and RJ Tasks change. Anything your teachers post always looks exactly the way they made it.</p>
  <ul class="jump-list"><li><a href="#see">See more at a glance</a></li><li><a href="#yours">Change the look</a></li><li><a href="#track">Keep track</a></li><li><a href="#help">Ask for more</a></li></ul>

  <h2 id="see">1. See more at a glance</h2>
  <ol class="steps">{''.join(see)}</ol>
  <h2 id="yours">2. Change the look</h2>
  <ol class="steps">{''.join(yours)}</ol>
  <h2 id="track">3. Keep track</h2>
  <ol class="steps">{''.join(track)}</ol>

  <h2 id="help">Want something that isn't here?</h2>
  <ul>
    <li><strong>An idea or something broken:</strong> use the <a href="{FORM}">RJ Tasks bug report and idea form</a>. RJ sign-in required. A screenshot helps.</li>
    <li><strong>Everything else RJ Tasks does:</strong> the <a href="walkthrough.html">step-by-step walkthrough</a> and <a href="whats-new.html">What's new</a>.</li>
  </ul>
</main>
<footer><div class="wrap">Make RJ Tasks yours · Regis Jesuit High School Ed Tech · <a href="./">RJ Tasks for Students</a></div></footer>
</body>
</html>
"""
open("make-it-yours.html", "w").write(page)
print("make-it-yours.html", len(page), "steps", n)
