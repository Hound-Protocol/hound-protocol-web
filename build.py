#!/usr/bin/env python3
"""Write index.html for the Hound Protocol site, with the logo inlined so it can animate.

Also writes docs.html, the documentation library, from docs.template.html.
The logo geometry comes from the Joint Operations website repository (tools/brand/logos.py), so both
sites always use the same mark. Usage: python3 build.py [PATH_TO_JOINT_OPERATIONS_WEB_REPO]
"""
import pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
JO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / "joint-operations-web").resolve()
sys.path.insert(0, str(JO / "tools/brand"))
import logos  # noqa: E402

W, R, K = logos.WHITE, logos.RED, logos.INK
T = logos.hp_transform()
slash, face = logos.hp_slash(R), logos.hp_head(W)
inner = f'<g transform="{T}">{face}{slash}</g>'
mark = f'<svg viewBox="0 0 200 200" aria-hidden="true">{inner}</svg>'
boot_mark = f'<svg class="b-mark" viewBox="0 0 200 200" aria-hidden="true"><g transform="{T}"><g class="b-slash">{slash}</g><g class="b-face">{face}</g></g></svg>'
hero_mark = f'<svg viewBox="0 0 200 200" role="img" aria-label="Hound Protocol"><g transform="{T}"><g class="slash">{slash}</g>{face}</g></svg>'

page = (HERE / "index.template.html").read_text(encoding="utf-8")
page = page.replace("{{MARK}}", mark).replace("{{BOOT_MARK}}", boot_mark).replace("{{HERO_MARK}}", hero_mark)
(HERE / "index.html").write_text(page, encoding="utf-8")
docs = (HERE / "docs.template.html").read_text(encoding="utf-8").replace("{{MARK}}", mark)
(HERE / "docs.html").write_text(docs, encoding="utf-8")
(HERE / "assets/img/favicon.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" rx="30" fill="{K}"/><g transform="translate(10 10) scale(0.9)">{inner}</g></svg>\n', encoding="utf-8")
print("Wrote index.html, docs.html and assets/img/favicon.svg")
