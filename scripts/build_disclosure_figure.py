"""Build the training-disclosure figure (section 5) from Epoch AI's all_ai_models.csv.

Usage:  python3 scripts/build_disclosure_figure.py path/to/all_ai_models.csv [--png]

Writes figures/disclosure-data.json (group counts), figures/disclosure.html (the
interactive figure, self-contained) and, with --png, figures/disclosure-compute.png
(the static version used in the PDF; needs Playwright).

Data: Epoch AI, "Data on AI models", https://epoch.ai/data/ai-models, CC BY 4.0.
Grouping rules (also described in section 5 of the report):
  Output: Video, Image or Audio when the Task lists a matching generation task and the
  Domain does not include "Language" (video first, then image, then audio); Text when the
  Domain is exactly "Language" and the Task includes language modeling, chat, code
  generation or question answering. Multimodal language models are excluded.
  Release type: Open weights (any licence); API or hosted (API, hosted or limited access);
  Unreleased or not stated (everything else).
  Percentages are rounded once, to whole numbers.
"""
import base64, csv, io, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VID = ['Video generation', 'Text-to-video', 'Image-to-video', 'Video-to-video']
IMG = ['Image generation', 'Text-to-image', 'Image-to-image', 'Image editing']
AUD = ['Speech synthesis', 'Text-to-speech', 'Audio generation', 'Speech-to-speech', 'Music generation']
TXT = ['Language modeling', 'Chat', 'Code generation', 'Question answering']
has = lambda s, keys: any(k in s for k in keys)


def output(domain, task):
    lang = 'Language' in domain
    if not lang and has(task, VID): return 'Video'
    if not lang and has(task, IMG): return 'Image'
    if not lang and has(task, AUD): return 'Audio'
    if domain == 'Language' and has(task, TXT): return 'Text'
    return None


def release(a):
    if 'Open weights' in a: return 'open'
    if a.startswith(('API', 'Hosted', 'Limited')): return 'api'
    return 'other'


def load(path):
    csv.field_size_limit(10**9)
    rows = []
    for r in csv.DictReader(open(path, encoding='utf-8')):
        mod, date = output(r['Domain'], r['Task']), r['Publication date'][:10]
        if not mod or len(date) < 4 or not 2023 <= int(date[:4]) <= 2026:
            continue
        rows.append({
            'model': r['Model'], 'date': date, 'mod': mod, 'rel': release(r['Model accessibility']),
            'c': bool(r['Training compute (FLOP)'].strip()),
            'dev': bool(r['Training compute (FLOP)'].strip()) and 'Reported' in r['Training compute estimation method'],
            't': bool(r['Training time (hours)'].strip() or r['Training chip-hours'].strip()),
            'h': bool(r['Training hardware'].strip()),
            'p': bool(r['Post-training compute (FLOP)'].strip()),
        })
    return rows


def aggregate(rows):
    groups = []
    for mod in ('Text', 'Image', 'Video', 'Audio'):
        for rel in ('open', 'api', 'other'):
            g = [d for d in rows if d['mod'] == mod and d['rel'] == rel]
            rec = {'mod': mod, 'rel': rel, 'n': len(g)}
            for key in ('c', 't', 'h', 'p'):
                hit = sorted((d for d in g if d[key]), key=lambda d: d['date'], reverse=True)
                rec[key] = len(hit)
                rec[key + '_names'] = [d['model'] for d in hit] if len(hit) <= 5 else []
            rec['c_dev'] = sum(d['dev'] for d in g)
            groups.append(rec)
    return {'n': len(rows), 'source': 'Epoch AI, Data on AI models (CC BY 4.0), downloaded December 3, 2026', 'groups': groups}


def logo_uri():
    from PIL import Image
    im = Image.open(ROOT / 'assets' / 'saig-logo.png'); im.thumbnail((400, 104))
    buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def main():
    data = aggregate(load(sys.argv[1]))
    fig = ROOT / 'figures'
    (fig / 'disclosure-data.json').write_text(json.dumps(data, indent=1) + '\n', encoding='utf-8')
    html = (fig / 'disclosure-template.html').read_text(encoding='utf-8')
    html = html.replace('__LOGO__', logo_uri()).replace('__DATA__', json.dumps(data, separators=(',', ':')))
    (fig / 'disclosure.html').write_text(html, encoding='utf-8')
    print(f"{data['n']} models; wrote figures/disclosure.html")
    if '--png' in sys.argv:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            page = pw.chromium.launch().new_page(viewport={'width': 900, 'height': 800}, device_scale_factor=3)
            page.goto((fig / 'disclosure.html').as_uri() + '?metric=c&static&embed')
            page.wait_for_timeout(800)
            page.locator('#card').screenshot(path=str(fig / 'disclosure-compute.png'), omit_background=True)
        print('wrote figures/disclosure-compute.png')


if __name__ == '__main__':
    main()
