import json
import re
import sys

PHONE = re.compile(r'\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}')


def norm(text):
    return re.sub(r'\s+', ' ', text.replace('\u2013', '-').replace('\u2014', '-').replace('\u2019', "'")).strip().lower()


def read(path):
    with open(path, encoding='utf-8') as handle:
        return handle.read()


def finish(findings):
    if findings:
        print(json.dumps(findings))
        sys.exit(1)
