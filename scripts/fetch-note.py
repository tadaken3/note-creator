#!/usr/bin/env python3
"""note の公開記事を Markdown にして手元へ取り込む。文体の資料（voice.md）を見直すときに使う。

  python3 scripts/fetch-note.py ken_t_code [--out corpus/note] [--max 50]

note.com の公開 API を読むだけで、ログインはしない。有料記事は無料で読める部分だけが入る。
取り込んだ記事は corpus/ に置かれ、git には入れない（.gitignore 済み）。
"""
import html
import json
import os
import re
import sys
import time
import urllib.request

API = 'https://note.com/api'


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'note-corpus-fetch'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)['data']


def to_markdown(body):
    b = body or ''
    b = re.sub(r'<pre[^>]*>(.*?)</pre>', lambda m: '\n```\n' + re.sub(r'<[^>]+>', '', m.group(1)) + '\n```\n', b, flags=re.S)

    def figure(m):
        f = m.group(0)
        link = re.search(r'data-src="([^"]+)"', f) or re.search(r'href="([^"]+)"', f)
        if 'embedded-service' in f and link:
            return '\n\n' + link.group(1) + '\n\n'
        img = re.search(r'<img[^>]*src="([^"]+)"', f)
        cap = re.sub(r'<[^>]+>', '', (re.search(r'<figcaption[^>]*>(.*?)</figcaption>', f, flags=re.S) or [None, ''])[1])
        return f'\n\n![{cap}]({img.group(1)})\n\n' if img else '\n\n'

    b = re.sub(r'<figure.*?</figure>', figure, b, flags=re.S)
    b = re.sub(r'<h2[^>]*>', '\n\n## ', b)
    b = re.sub(r'<h3[^>]*>', '\n\n### ', b)
    b = re.sub(r'<li[^>]*>\s*(<p[^>]*>)?', '\n- ', b)
    b = re.sub(r'<(strong|b)>(.*?)</\1>', r'**\2**', b, flags=re.S)
    b = re.sub(r'<blockquote[^>]*>\s*(<p[^>]*>)?', '\n\n> ', b)
    b = re.sub(r'<br\s*/?>', '\n', b)
    b = re.sub(r'</(p|h\d|ul|ol|blockquote|div)>', '\n\n', b)
    b = html.unescape(re.sub(r'<[^>]+>', '', b))
    return re.sub(r'\n{3,}', '\n\n', b).strip() + '\n'


def main(argv):
    out, limit, names, it = 'corpus/note', 50, [], iter(argv)
    for a in it:
        if a == '--out':
            out = next(it)
        elif a == '--max':
            limit = int(next(it))
        else:
            names.append(a)
    if not names:
        print(__doc__)
        return 0
    user = names[0]
    os.makedirs(out, exist_ok=True)
    keys, page = [], 1
    while len(keys) < limit:
        d = get(f'{API}/v2/creators/{user}/contents?kind=note&page={page}')
        keys += [(n['key'], n['name']) for n in d['contents']]
        if d.get('isLastPage') or not d['contents']:
            break
        page += 1
        time.sleep(1)
    for key, name in keys[:limit]:
        d = get(f'{API}/v3/notes/{key}')
        date = str(d.get('publish_at') or '')[:10]
        tags = [h['hashtag']['name'].lstrip('#') for h in d.get('hashtag_notes', [])]
        head = f'---\ntitle: "{name}"\nurl: https://note.com/{user}/n/{key}\ndate: {date}\nhashtags: [{", ".join(tags)}]\nprice: {d.get("price", 0)}\n---\n\n'
        path = os.path.join(out, f'{date}-{key}.md')
        open(path, 'w', encoding='utf-8').write(head + to_markdown(d.get('body')))
        print(path, name)
        time.sleep(1)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
