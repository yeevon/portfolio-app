"""Render the site with headless Chrome: four screenshots and shots/metrics.json."""
import html
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

VIEWS = {'desktop': (1440, 900), 'mobile': (390, 844)}
MAX_HEIGHT = 16000
MEASURE = r'''<script>
addEventListener('load', () => {
  const ctx = document.createElement('canvas').getContext('2d', {willReadFrequently: true});
  const rgba = c => { ctx.clearRect(0,0,1,1); ctx.fillStyle = c; ctx.fillRect(0,0,1,1); return [...ctx.getImageData(0,0,1,1).data]; };
  const lum = c => { const [r,g,b] = c.map(v => { v /= 255; return v <= .04045 ? v/12.92 : ((v+.055)/1.055)**2.4; }); return .2126*r+.7152*g+.0722*b; };
  const label = e => e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/).join('.') : '');
  // Text over a gradient, image or translucent layer is left to the visual review.
  const backdrop = e => { for (; e; e = e.parentElement) { const s = getComputedStyle(e); if (s.backgroundImage !== 'none') return null;
    const c = rgba(s.backgroundColor); if (c[3] === 255) return c; if (c[3] > 0) return null; } return [255,255,255,255]; };
  const low = new Set(), wide = new Set(), w = innerWidth;
  for (const e of document.body.querySelectorAll('*')) {
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (r.width < 2 || r.height < 2 || s.visibility === 'hidden') continue;
    if (r.right > w + 1 && !e.closest('svg')) wide.add(label(e));
    if (![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || e.closest('svg')) continue;
    if (r.bottom < 0 || r.right < 0) continue;
    const bg = backdrop(e), fg = rgba(s.color); if (!bg || fg[3] < 255) continue;
    const [a, b] = [lum(fg.slice(0,3)), lum(bg.slice(0,3))].sort((x, y) => y - x), ratio = (a+.05)/(b+.05);
    const size = parseFloat(s.fontSize), large = size >= 24 || (size >= 18.66 && +s.fontWeight >= 700);
    if (ratio < (large ? 3 : 4.5)) low.add(label(e) + ' ' + ratio.toFixed(2) + ':1');
  }
  const glance = {};
  for (const e of document.querySelectorAll('[data-glance]')) { const r = e.getBoundingClientRect();
    glance[e.dataset.glance] = {top: Math.round(r.top), bottom: Math.round(r.bottom), visible: r.width > 1 && r.height > 1}; }
  parent.postMessage(JSON.stringify({height: document.documentElement.scrollHeight, scroll_width: document.documentElement.scrollWidth,
    too_wide: [...wide].slice(0, 8), low_contrast: [...low].slice(0, 12), glance}), '*');
});
</script>'''


def chrome(profile, *args):
    return subprocess.run(['google-chrome-stable', '--headless=new', f'--user-data-dir={profile}', '--hide-scrollbars',
                           '--no-first-run', '--disable-gpu', '--allow-file-access-from-files', *args],
                          capture_output=True, text=True, timeout=90, check=True).stdout


def frame(folder, name, page, width, height):
    path = folder/name
    path.write_text('<!doctype html><body style="margin:0;background:#888"><pre id="out" hidden></pre>'
                    '<script>addEventListener("message", e => { document.getElementById("out").textContent = e.data; });</script>'
                    f'<iframe src="{page}" style="border:0;display:block;margin:0 auto;width:{width}px;height:{height}px"></iframe>',
                    encoding='utf-8')
    return path.as_uri()


def main():
    shots = Path('shots')
    shots.mkdir(exist_ok=True)
    metrics = {}
    with tempfile.TemporaryDirectory() as temp:
        folder, profile = Path(temp)/'site', Path(temp)/'profile'
        shutil.copytree('site', folder)
        page = (folder/'index.html').read_text(encoding='utf-8')
        (folder/'measure.html').write_text(page.replace('</body>', MEASURE + '</body>'), encoding='utf-8')
        for view, (width, height) in VIEWS.items():
            dom = chrome(profile, f'--window-size={max(width, 600)},{height}', '--virtual-time-budget=4000', '--dump-dom',
                         frame(folder, 'm.html', 'measure.html', width, height))
            metrics[view] = json.loads(html.unescape(re.search(r'<pre id="out"[^>]*>(.*?)</pre>', dom, re.S).group(1)))
            metrics[view].update(width=width, viewport_height=height)
            for part, tall in (('top', height), ('full', min(metrics[view]['height'], MAX_HEIGHT))):
                chrome(profile, f'--window-size={max(width, 600)},{tall}', '--virtual-time-budget=4000',
                       f'--screenshot={(shots/f"{view}-{part}.png").resolve()}',
                       frame(folder, 's.html', 'index.html', width, tall))
    (shots/'metrics.json').write_text(json.dumps(metrics, indent=2) + '\n', encoding='utf-8')


main()
