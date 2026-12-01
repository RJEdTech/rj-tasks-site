"""Builds index.html for the RJ Tasks for Students homepage (GitHub Pages).
Run after a new version goes live in the Edge store (update VERSION and UPDATED):  python3 build.py
"""
import hashlib, os
from illustrations import ILL_DOWNLOAD, ILL_EXTRACT, ILL_ADDRESS, ILL_DEVMODE, ILL_LOAD, ILL_PIN

VERSION = "1.9.0"
UPDATED = "November 20, 2026"
# Installed from the Edge store since November 2026; no download zip on this site.
FOLDER = f"rj-tasks-for-students-{VERSION}"
FORM_URL = ("https://forms.cloud.microsoft/Pages/ResponsePage.aspx?"
            "id=4SwuQZc-CEClZjjFdYLisQzihhIB-7hPp9L3AOSeJONUMko2MlZGRzNET1YyTU8wNUM1SjUzN01LSC4u")

import re
ills = {k: re.sub(r"rj-tasks-\d+\.\d+\.\d+", FOLDER, v) for k, v in {
    "{{ILL_DOWNLOAD}}": ILL_DOWNLOAD, "{{ILL_EXTRACT}}": ILL_EXTRACT, "{{ILL_ADDRESS}}": ILL_ADDRESS,
    "{{ILL_DEVMODE}}": ILL_DEVMODE, "{{ILL_LOAD}}": ILL_LOAD, "{{ILL_PIN}}": ILL_PIN}.items()}
html = open("template.html").read()
for k, v in ills.items():
    html = html.replace(k, v)
for k, v in {
    "{{ILL_DOWNLOAD}}": ILL_DOWNLOAD, "{{ILL_EXTRACT}}": ILL_EXTRACT, "{{ILL_ADDRESS}}": ILL_ADDRESS,
    "{{ILL_DEVMODE}}": ILL_DEVMODE, "{{ILL_LOAD}}": ILL_LOAD, "{{ILL_PIN}}": ILL_PIN,
    "{{VERSION}}": VERSION, "{{UPDATED}}": UPDATED, "{{FOLDER}}": FOLDER, "{{FORM_URL}}": FORM_URL.replace("&", "&amp;"),
}.items():
    html = html.replace(k, v)
assert "{{" not in html, "unfilled placeholder"
open("index.html", "w").write(html)
print("index.html", len(html), "bytes; version", VERSION)
