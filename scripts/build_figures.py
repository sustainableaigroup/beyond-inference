"""Build the report's interactive figures and their static PDF images.

Usage:  python3 scripts/build_figures.py [name ...] [--png]

Each figures/src/<name>.html (except files starting with "_") is wrapped in
figures/src/_frame.html and written to figures/<name>.html. With --png, a static
image for the PDF is written to figures/<name>.png (needs Playwright).

Source file format:
    @page-title: Browser tab title
    @source: Source line shown in the figure footer (HTML allowed)
    @body
    ...figure HTML...
    @script
    ...figure JavaScript (uses the SAIG helpers defined in the frame)...

The training-disclosure figure has its own builder (build_disclosure_figure.py)
because it is generated from the Epoch AI download.
"""
import base64, io, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / 'figures' / 'src', ROOT / 'figures'


def logo_uri():
    from PIL import Image
    im = Image.open(ROOT / 'assets' / 'saig-logo.png'); im.thumbnail((400, 104))
    buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def parse(text):
    meta = dict(re.findall(r'^@(page-title|source): (.*)$', text, flags=re.M))
    body = text.split('\n@body\n', 1)[1].split('\n@script\n', 1)
    return meta, body[0], body[1]


def build(name, frame, logo):
    meta, body, script = parse((SRC / f'{name}.html').read_text(encoding='utf-8'))
    html = (frame.replace('{{PAGE_TITLE}}', meta['page-title']).replace('{{SOURCE}}', meta['source'])
                 .replace('{{BODY}}', body).replace('{{SCRIPT}}', script).replace('{{LOGO}}', logo))
    (OUT / f'{name}.html').write_text(html, encoding='utf-8')
    print('wrote figures/' + name + '.html')


def screenshot(names):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name in names:
            page = browser.new_page(viewport={'width': 900, 'height': 900}, device_scale_factor=3)
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto((OUT / f'{name}.html').as_uri() + '?static&embed')
            page.wait_for_timeout(800)
            if errors:
                raise SystemExit(f'{name}: {errors}')
            page.locator('#card').screenshot(path=str(OUT / f'{name}.png'), omit_background=True)
            print('wrote figures/' + name + '.png')


def main():
    names = [a for a in sys.argv[1:] if not a.startswith('--')] or sorted(
        p.stem for p in SRC.glob('*.html') if not p.name.startswith('_'))
    frame, logo = (SRC / '_frame.html').read_text(encoding='utf-8'), logo_uri()
    for name in names:
        build(name, frame, logo)
    if '--png' in sys.argv:
        screenshot(names)


if __name__ == '__main__':
    main()
