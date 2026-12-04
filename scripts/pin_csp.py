#!/usr/bin/env python3
"""Re-pin the Content Security Policy hashes after editing a page.

Every page allows only its own inline <script> and <style> to run, identified by a SHA-256 hash
in its CSP meta tag. Any edit to the script or style changes that hash, so run this after editing:

    python3 scripts/pin_csp.py index.html 404.html 403.html
"""
import base64, hashlib, re, sys

def sha(text):
    return "sha256-" + base64.b64encode(hashlib.sha256(text.encode()).digest()).decode()

for path in sys.argv[1:]:
    html = open(path, encoding="utf-8").read()
    js = re.search(r"<script>(.*?)</script>", html, re.S).group(1)
    css = re.search(r"<style>(.*?)</style>", html, re.S).group(1)
    html = re.sub(r"script-src '[^']+'", "script-src '" + sha(js) + "'", html, count=1)
    html = re.sub(r"style-src '[^']+'", "style-src '" + sha(css) + "'", html, count=1)
    open(path, "w", encoding="utf-8").write(html)
    print("pinned", path)
