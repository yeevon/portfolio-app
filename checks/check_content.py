"""Check site/content.json: valid shape, and nothing that the resume does not say."""
import json
import re
import sys

from common import PHONE, finish, norm, read

OWNER = 'content'
ROLES = ['S-Nimbus', 'Systems Integration & Development', 'USAA', 'CAMP Systems International',
         'Kerzner International', 'JRA Consultants', 'TracFone Wireless', 'Amov International']
STRINGS = ['name', 'headline', 'location', 'summary']


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)


def main():
    findings = []

    def fail(check, reason):
        findings.append(dict(owner=OWNER, check=check, reason=reason))

    resume = norm(read('source/resume.txt'))
    try:
        data = json.loads(read('site/content.json'))
    except (OSError, ValueError) as exc:
        fail('json', f'site/content.json is missing or not valid JSON: {exc}')
        finish(findings)
    if not isinstance(data, dict):
        fail('json', 'site/content.json must be a JSON object')
        finish(findings)
    for key in STRINGS:
        if not isinstance(data.get(key), str) or not data[key].strip():
            fail('shape', f'"{key}" must be a non-empty string')
    contact = data.get('contact')
    if not isinstance(contact, dict) or not all(isinstance(contact.get(k), str) and contact[k] for k in ('email', 'linkedin')):
        fail('shape', '"contact" must be an object with non-empty "email" and "linkedin" strings')
    for key in ('education', 'certifications'):
        if not isinstance(data.get(key), list) or not data[key] or not all(isinstance(i, str) and i for i in data[key]):
            fail('shape', f'"{key}" must be a non-empty list of strings')
    experience = data.get('experience')
    if not isinstance(experience, list) or not experience:
        fail('shape', '"experience" must be a non-empty list')
        experience = []
    for index, role in enumerate(experience):
        ok = isinstance(role, dict) and all(isinstance(role.get(k), str) and role[k] for k in ('title', 'company', 'dates')) \
            and isinstance(role.get('highlights'), list) and role['highlights'] and all(isinstance(h, str) and h for h in role['highlights'])
        if not ok:
            fail('shape', f'experience[{index}] needs non-empty "title", "company", "dates" and a non-empty "highlights" list of strings')
    skills = data.get('skills')
    if not isinstance(skills, list) or not skills or not all(
            isinstance(g, dict) and isinstance(g.get('group'), str) and isinstance(g.get('items'), list) and g['items']
            and all(isinstance(i, str) and i for i in g['items']) for g in skills):
        fail('shape', '"skills" must be a non-empty list of {"group": str, "items": [str, ...]}')
    finish(findings)

    text = ' '.join(strings(data))
    if PHONE.search(text):
        fail('privacy', 'Remove the phone number: this is a public website')
    covered = norm(' '.join(r['company'] + ' ' + r['title'] for r in experience))
    for name in ROLES:
        if norm(name) not in covered and not any(norm(name) in norm(h) for r in experience for h in r['highlights']):
            fail('coverage', f'Missing role: {name}')
    for role in experience[:6]:
        for field in ('company', 'dates'):
            if norm(role[field]) not in resume:
                fail('facts', f'experience {field} {role[field]!r} is not written that way in the resume')
        if norm(role['title']) not in resume:
            fail('facts', f'experience title {role["title"]!r} is not written that way in the resume')
    for number in sorted(set(re.findall(r'\d[\d,.]*\+?%?', text))):
        if number.rstrip('.,') not in read('source/resume.txt'):
            fail('facts', f'The number {number!r} does not appear in the resume')
    for group in skills:
        for item in group['items']:
            if norm(item) not in resume:
                fail('facts', f'Skill {item!r} is not in the resume')
    for key in ('email', 'linkedin'):
        if norm(contact[key]) not in resume:
            fail('facts', f'contact {key} {contact[key]!r} is not in the resume')
    finish(findings[:12])


if __name__ == '__main__':
    main()
