"""Turn reviews/build.json into findings owned by the build step."""
import json

from common import finish, read

try:
    data = json.loads(read('reviews/build.json'))
    items = data['findings']
    if not isinstance(items, list) or len(items) > 3 or not all(isinstance(i, dict) and isinstance(i.get('reason'), str) and i['reason'].strip() for i in items):
        raise ValueError('"findings" must be a list of at most 3 objects, each with a non-empty "reason" string')
except (OSError, ValueError, KeyError, TypeError) as exc:
    finish([dict(owner='review', check='verdict', reason=f'reviews/build.json is missing or invalid: {exc}')])
finish([dict(owner='build', check='review', reason=i['reason'].strip()) for i in items])
