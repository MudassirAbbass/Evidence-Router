import argparse
import json
import re
from pathlib import Path
from retrieval import Index, terms, route, resolve
from report import save


def options():
    p = argparse.ArgumentParser()
    p.add_argument('--docs', type=Path, default=Path('docs'))
    p.add_argument('--out', type=Path, default=Path('outputs'))
    p.add_argument('--backend', choices=['local', 'faiss'], default='local')
    p.add_argument('--size', type=int, default=240)
    p.add_argument('question', nargs='?')
    return p.parse_args()


if __name__ == '__main__':
    a = options()
    index = Index(a.docs, a.size, a.backend)
    questions = [q.strip() for q in a.question.splitlines() if q.strip()] if a.question and a.question.strip() else ['When is the Atlas release scheduled?', 'When is the Atlas budget approved?', 'Tell me more', 'What is the parking fee?']
    import csv
    rows=[dict(question=q, **resolve(a.docs,index,q,a.size,a.backend)) for q in questions]
    save(a.out,rows)
    with (a.out/'routes.csv').open('w',newline='',encoding='utf8') as f:
        writer=csv.writer(f)
        writer.writerow(['question','decision','reason','attempts','answer','sources'])
        for r in rows:
            writer.writerow([r['question'],r['route'],r['reason'],len(r['attempts']),r.get('answer',''),
                             ' | '.join(f"{e['source']} p{e['page']}" for e in r['evidence'])])
