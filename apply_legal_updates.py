from pathlib import Path
root = Path(__file__).resolve().parent
index = root / "index.html"
if not index.exists():
    raise SystemExit("index.html not found. Put this folder's files in the RAYCALC project root first.")
html = index.read_text(encoding="utf-8")
if 'href="privacy-policy.html"' not in html:
    marker = '    </div>\n    <div class="container footer-bottom">'
    legal = (
        '      <div class="footer-column"><h3>Legal &amp; Policies</h3>\n'
        '        <a href="about.html">About Us</a>\n'
        '        <a href="contact.html">Contact Us</a>\n'
        '        <a href="privacy-policy.html">Privacy Policy</a>\n'
        '        <a href="terms-and-conditions.html">Terms &amp; Conditions</a>\n'
        '        <a href="disclaimer.html">Disclaimer</a>\n'
        '        <a href="cookie-policy.html">Cookie Policy</a>\n'
        '        <a href="copyright-policy.html">Copyright Policy</a>\n'
        '      </div>\n'
    )
    if marker not in html:
        raise SystemExit("Expected footer insertion point not found; index.html was not changed.")
    html = html.replace(marker, legal + marker, 1)
    html = html.replace(
        '.footer-main { display: grid; grid-template-columns: 1.4fr 1fr 1fr 1fr;',
        '.footer-main { display: grid; grid-template-columns: 1.4fr repeat(4, 1fr);',
        1
    )
    index.write_text(html, encoding="utf-8")
    print("Added legal links to index.html.")
else:
    print("Legal links already detected; skipped index footer update.")

sitemap = root / "sitemap.xml"
if sitemap.exists():
    xml = sitemap.read_text(encoding="utf-8")
    for slug in ["about.html","contact.html","privacy-policy.html","terms-and-conditions.html","disclaimer.html","cookie-policy.html","copyright-policy.html"]:
        url = "https://raycalc.in/" + slug
        if url not in xml:
            xml = xml.replace("</urlset>", "  <url><loc>" + url + "</loc></url>\n</urlset>")
    sitemap.write_text(xml, encoding="utf-8")
    print("Added legal pages to sitemap.xml.")

robots = root / "robots.txt"
if not robots.exists():
    robots.write_text("User-agent: *\nAllow: /\n\nSitemap: https://raycalc.in/sitemap.xml\n", encoding="utf-8")
    print("Created robots.txt.")
else:
    txt = robots.read_text(encoding="utf-8")
    if "Sitemap:" not in txt:
        robots.write_text(txt.rstrip() + "\n\nSitemap: https://raycalc.in/sitemap.xml\n", encoding="utf-8")
        print("Added sitemap URL to robots.txt.")
