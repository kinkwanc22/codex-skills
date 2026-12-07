"""Local CJK budget only; never edits source text or calls a model."""
import argparse
import hashlib
import json
import re
from pathlib import Path

def count(text):
    return len(re.findall(r'[\u3400-\u9fff]', text))

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--opening', required=True, type=Path)
    p.add_argument('--body', type=Path, help='Generated body without the opening or comparison block')
    p.add_argument('--cap', type=int, default=2000)
    p.add_argument('--output', required=True, type=Path)
    args = p.parse_args()
    opening = args.opening.read_text(encoding='utf-8-sig')
    remaining = args.cap - count(opening)
    if args.cap < 1 or remaining < 1:
        p.error('Opening exhausts the speech cap; resolve scope before generation, do not truncate it.')
    result = {'speech_cap': args.cap, 'opening_cjk': count(opening),
              'body_hard_max': remaining, 'body_target': int(remaining * .9),
              'opening_sha256': hashlib.sha256(opening.encode()).hexdigest(),
              'comparison_block_counted': False,
              'note': 'Length check only; point coverage, ending, voice and meaning require review.'}
    if args.body:
        body = args.body.read_text(encoding='utf-8-sig')
        result.update(body_cjk=count(body), speech_cjk=count(opening) + count(body),
                      within_cap=count(body) <= remaining,
                      body_sha256=hashlib.sha256(body.encode()).hexdigest())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))

if __name__ == '__main__':
    main()
