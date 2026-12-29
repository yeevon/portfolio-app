from pathlib import Path

from common import finish, load_or_fail

DESKTOP = ('name', 'title', 'availability', 'location', 'facts', 'email', 'linkedin', 'github', 'resume')
MOBILE = ('name', 'title', 'availability', 'resume')


def main():
    metrics, = load_or_fail('shots', 'shots/metrics.json')
    findings = [{'owner': 'shots', 'reason': f'shots/{v}-{p}.png is missing'} for v in ('desktop', 'mobile')
                for p in ('top', 'full') if not Path(f'shots/{v}-{p}.png').is_file()]

    def styles(reason):
        findings.append({'owner': 'styles', 'reason': reason})

    for view, needed in (('desktop', DESKTOP), ('mobile', MOBILE)):
        m = metrics[view]
        if m['scroll_width'] > m['width'] + 1:
            styles(f'At {m["width"]}px the page scrolls sideways ({m["scroll_width"]}px wide): {", ".join(m["too_wide"])}')
        if m['low_contrast']:
            styles(f'Text contrast is too low at {m["width"]}px: {"; ".join(m["low_contrast"])}')
        below = [f'{k} ends at {m["glance"][k]["bottom"]}px' for k in needed
                 if not m['glance'][k]['visible'] or m['glance'][k]['bottom'] > m['viewport_height']]
        if below:
            styles(f'Not on the first screen at {m["width"]}x{m["viewport_height"]}: {"; ".join(below)}')
    finish(findings)


main()
