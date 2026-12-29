import hashlib
from pathlib import Path

from common import finish, load_or_fail

OWNER = 'review'
SHOTS = {f'shots/{v}-{p}.png' for v in ('desktop', 'mobile') for p in ('top', 'full')}
SCORES = ('clarity', 'visual_quality', 'readability', 'navigation', 'mobile')
FIXERS = ('content', 'page', 'styles')


def main():
    review, = load_or_fail(OWNER, 'reviews/site.json')
    problems = []
    try:
        if set(review['viewed']) != SHOTS:
            problems.append('viewed must list the four screenshots')
        for path in ('site/index.html', 'site/styles.css'):
            if review['reviewed'].get(path) != hashlib.sha256(Path(path).read_bytes()).hexdigest():
                problems.append(f'reviewed has the wrong SHA-256 for {path}; review the current files')
        problems += [f'glance.{k} is empty' for k in ('who', 'role', 'availability', 'strengths', 'next_action')
                     if not review['glance'].get(k)]
        low = [k for k in SCORES if review['scores'][k] < 4]
        if low and not review['findings']:
            problems.append(f'Scores below 4 need a finding: {", ".join(low)}')
        problems += [f'Finding owner must be one of {FIXERS}: {f}' for f in review['findings'] if f['owner'] not in FIXERS]
        routed = [{'owner': f['owner'], 'reason': f'{f["reason"]} (evidence: {f["evidence"]})'} for f in review['findings']]
    except (KeyError, TypeError, AttributeError) as exc:
        problems.append(f'reviews/site.json does not have the required shape: {type(exc).__name__} {exc}')
    finish([{'owner': OWNER, 'reason': p} for p in problems] if problems else routed)


main()
