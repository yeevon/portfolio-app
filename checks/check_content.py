import json
import re
from pathlib import Path

from common import PHONE, finish, load_or_fail, squash, strings

OWNER = 'content'
KEYS = {'name', 'title', 'availability', 'location', 'tagline', 'summary', 'facts', 'links', 'experience',
        'projects', 'skills', 'education', 'certifications', 'books', 'built_with'}
BOOKS = [('x64 Assembly Language Step-by-Step', 'Jeff Duntemann', 'reading'), ('T-SQL Fundamentals', 'Itzik Ben-Gan', 'read'),
         ('The Design of Everyday Things', 'Don Norman', 'read'),
         ('Zen and the Art of Motorcycle Maintenance', 'Robert M. Pirsig', 'read'),
         ('Grokking Algorithms', 'Aditya Bhargava', 'read')]
COMPANIES = ('S-Nimbus', 'Systems Integration & Development', 'USAA', 'CAMP Systems International',
             'Kerzner International', 'JRA Consultants', 'TracFone Wireless', 'Amov International')
PROJECTS = ['https://github.com/yeevon/jochi-loop', 'https://github.com/yeevon/signal-forge']


def words(text):
    return len(text.split())


def check(content, classes, design, source):
    problems = []
    if not isinstance(content, dict) or set(content) != KEYS:
        return [f'content.json must have exactly these keys: {", ".join(sorted(KEYS))}']
    known = squash(source)
    if PHONE.search('\n'.join(strings(content)) + design):
        problems.append('The phone number must not appear')
    if words(content['tagline']) > 25:
        problems.append('tagline is over 25 words')
    if not 40 <= words(content['summary']) <= 80:
        problems.append(f'summary has {words(content["summary"])} words; it needs 40 to 80')
    if not 4 <= len(content['facts']) <= 6 or any(len(f['value']) > 12 for f in content['facts']):
        problems.append('facts needs 4 to 6 entries with values of at most 12 characters')
    links = content['links']
    if (links.get('email') != 'mailto:delimajm@gmail.com' or links.get('github') != 'https://github.com/yeevon'
            or 'linkedin.com/in/jose-de-lima-aa8a5a23' not in links.get('linkedin', '')):
        problems.append('links must hold the email, LinkedIn and GitHub addresses from the sources')
    jobs = content['experience']
    for company in COMPANIES:
        if not any(company in job['company'] for job in jobs):
            problems.append(f'experience is missing {company}')
    for i, job in enumerate(jobs):
        if squash(job['dates']) not in known:
            problems.append(f'dates {job["dates"]!r} for {job["company"]} are not in the resume')
        low, high = (3, 4) if i < 3 else (0, 1)
        if not low <= len(job['highlights']) <= high:
            problems.append(f'{job["company"]} needs {low} to {high} highlights, not {len(job["highlights"])}')
        problems += [f'Highlight over 30 words: {h}' for h in job['highlights'] if words(h) > 30]
    if [p['url'].rstrip('/') for p in content['projects']] != PROJECTS:
        problems.append(f'projects must be exactly {PROJECTS}, in that order')
    problems += [f'Description of {p["name"]} is over 45 words' for p in content['projects'] if words(p['description']) > 45]
    if not 4 <= len(content['skills']) <= 6:
        problems.append('skills needs 4 to 6 groups')
    problems += [f'Skill {item!r} is not worded as in the sources' for group in content['skills']
                 for item in group['items'] if squash(item) not in known]
    if [(b['title'], b['author'], b['status']) for b in content['books']] != BOOKS or any(len(b) != 3 for b in content['books']):
        problems.append(f'books must be exactly {BOOKS}, in that order, with only title, author and status')
    if {'value': '20+ years', 'label': 'Working in software'} not in content['facts']:
        problems.append('facts must include "20+ years" with the label "Working in software"')
    built = content['built_with']
    if built['url'] != PROJECTS[0] or 'jochi-loop' not in built['text'] or not 12 <= words(built['text']) <= 30:
        problems.append(f'built_with needs url {PROJECTS[0]} and a text of 12 to 30 words naming jochi-loop')
    numbers = set(re.findall(r'\d+', source)) | {'0'}
    facts_only = {k: v for k, v in content.items() if k != 'books'}
    for text in strings(facts_only):
        unknown = [n for n in re.findall(r'\d+', text) if n not in numbers]
        if unknown:
            problems.append(f'Number {unknown[0]} in {text!r} is not in the sources')
    names = [c.get('name', '') for c in classes]
    if not 15 <= len(names) <= 45 or len(set(names)) != len(names):
        problems.append(f'classes.json needs 15 to 45 unique classes, not {len(names)}')
    problems += [f'Bad class entry {c}' for c in classes
                 if not re.fullmatch(r'[a-z][a-z0-9_-]*', c.get('name', '')) or not c.get('purpose', '').strip()]
    if words(design) < 200 or not re.search(r'#[0-9a-fA-F]{6}', design):
        problems.append('design.md must be a full brief (200 words or more) with hex colors')
    return problems


def main():
    content, classes, design = load_or_fail(OWNER, 'plan/content.json', 'plan/classes.json', 'plan/design.md')
    source = '\n'.join(p.read_text(encoding='utf-8') for p in sorted(Path('source').iterdir()))
    try:
        problems = check(content, classes, design, source)
    except (KeyError, TypeError, AttributeError) as exc:
        problems = [f'A plan file does not have the required shape: {type(exc).__name__} {exc}']
    approved = json.loads(Path('checks/approved-content.json').read_text(encoding='utf-8'))
    if content != approved:
        changed = sorted(k for k in approved if not isinstance(content, dict) or content.get(k) != approved[k])
        problems.append(f'The owner approved the wording in checks/approved-content.json; restore it exactly. Changed: {changed}')
    finish([{'owner': OWNER, 'reason': p} for p in problems])


main()
