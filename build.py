"""Builds index.html for the RJ Tasks for Students homepage (GitHub Pages).
Runs by itself (.github/workflows/homepage.yml): the version comes from the Edge store
and the Updated date from the day it changed. To run by hand:  python3 build.py
"""
import hashlib, os
from illustrations import ILL_DOWNLOAD, ILL_EXTRACT, ILL_ADDRESS, ILL_DEVMODE, ILL_LOAD, ILL_PIN

import json, re, urllib.request

# The live version comes from the Edge Add-ons store, so the homepage follows the
# store by itself (.github/workflows/homepage.yml runs this a few times a day).
STORE_ID = "bpmcgpoplgdeklojcndcjmdffjmkaeji"


def _page_version():
    try:
        m = re.search(r"<dt>Version</dt><dd>([\d.]+)</dd>\s*<dt>Updated</dt><dd>([^<]+)</dd>", open("index.html", encoding="utf-8").read())
        return (m.group(1), m.group(2)) if m else (None, None)
    except FileNotFoundError:
        return (None, None)


def _store_version():
    url = f"https://microsoftedge.microsoft.com/addons/getproductdetailsbycrxid/{STORE_ID}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (RJ Tasks homepage build)"})
        v = json.load(urllib.request.urlopen(req, timeout=30)).get("version", "")
        return v if re.fullmatch(r"\d+(\.\d+){1,3}", v or "") else None
    except Exception as e:  # store unreachable: keep what the page says
        print("store check failed:", e)
        return None


PAGE_VERSION, PAGE_UPDATED = _page_version()
STORE_VERSION = None if os.environ.get("RJ_VERSION") else _store_version()
print("store version:", STORE_VERSION)
if os.environ.get("RJ_REQUIRE_STORE"):
    assert STORE_VERSION, "could not read the version from the Edge store"
VERSION = os.environ.get("RJ_VERSION") or STORE_VERSION or PAGE_VERSION
assert VERSION, "no version: store unreachable and index.html has none"
if os.environ.get("RJ_UPDATED"):
    UPDATED = os.environ["RJ_UPDATED"]
elif VERSION == PAGE_VERSION and PAGE_UPDATED:
    UPDATED = PAGE_UPDATED
else:
    from datetime import datetime
    from zoneinfo import ZoneInfo
    _d = datetime.now(ZoneInfo("America/Denver"))
    UPDATED = f"{_d:%B} {_d.day}, {_d.year}"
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
