#!/usr/bin/env python3
"""記事の Markdown の文字の量を、多すぎと少なすぎの両側から測る。

  python3 check-density.py article.md [--line 20] [--para-lines 6] [--sentence 90] [--section-min 80] [--block 4] [--avg 70]

行数は、スマホで読んだときの1行の字数（--line。既定は note のスマホ表示に合わせた20字）で数える。
当たりを出し、1件でもあれば終了コード 1 を返す。超えたら、段落を割る前に情報を削る。

見るもの
  段落    : スマホで --para-lines 行（既定は6行＝120字）を超える段落
  文      : --sentence 字を超える文
  薄い節  : 図の無い節の本文が --section-min 字に満たない
            （冒頭の節・「おまけ」・子見出しを持つ節は除く）
  かたまり: 見出し・図・リンクカードの間に段落が --block 個（既定は4つ）を超えて続く
  平均    : 段落の平均が --avg 字（既定は70字）を超える
見出し・画像・リンク・箇条書き・表・コード・ノートは数えない。

minorun-blog-skill（Copyright 2026 Minoru Onda, Apache License 2.0）の同名スクリプトを、note 向けに変更したもの。
"""
import re
import sys

SKIP = ('#', '!', 'http', ':::', '|', '```', '-', '>', '<')


def opts(argv):
    o = {'--line': 20, '--para-lines': 6, '--sentence': 90, '--section-min': 80, '--block': 4, '--avg': 70}
    files, it = [], iter(argv)
    for a in it:
        if a in o:
            o[a] = int(next(it))
        else:
            files.append(a)
    return o, files


def main(argv):
    o, files = opts(argv)
    if not files:
        print(__doc__)
        return 0
    line, para_max = o['--line'], o['--line'] * o['--para-lines']
    s = re.sub(r'\A---.*?---\n', '', open(files[0], encoding='utf-8').read(), flags=re.S)
    s = re.sub(r'```.*?```', '```', s, flags=re.S)
    s = re.sub(r'(?<!!)\[([^\]]+)\]\(https?://[^)]+\)', r'\1', s)  # 文中のリンクは、読者に見える文字だけを数える
    chunks = [c.strip() for c in s.split('\n\n') if c.strip()]
    paras = [c.replace('\n', '') for c in chunks if not c.startswith(SKIP)]
    hits = []
    for p in paras:
        if len(p) > para_max:
            hits.append(f'段落 {len(p)}字（{para_max}字まで）: {p[:40]}…')
        for x in re.findall(r'[^。！？]+[。！？]', p):
            if len(x) > o['--sentence']:
                hits.append(f'文 {len(x)}字（{o["--sentence"]}字まで）: {x[:40]}…')
    secs = re.split(r'\n(?=#{1,3} )', s)[1:]
    for k, sec in enumerate(secs):
        ls = sec.split('\n')
        h = ls[0]
        lv = len(h) - len(h.lstrip('#'))
        nxt = secs[k + 1] if k + 1 < len(secs) else ''
        has_child = bool(nxt) and len(nxt) - len(nxt.lstrip('#')) > lv
        if k == 0 or 'おまけ' in h or has_child or any(l.startswith(('!', '<img')) for l in ls):
            continue
        body = ''.join(l for l in ls[1:] if l.strip() and not l.startswith(('!', 'http', ':::', '|', '```')))
        if len(body) < o['--section-min']:
            hits.append(f'節が薄い {len(body)}字（図なし・{o["--section-min"]}字以上）: {h}')
    blk, blocks = [], []
    for c in chunks:
        if c.startswith(SKIP):
            blocks.append(blk)
            blk = []
        else:
            blk.append(len(c.replace('\n', '')))
    blocks.append(blk)
    for b in blocks:
        rows = [-(-n // line) for n in b]
        if len(b) > o['--block']:
            hits.append(f'かたまりに{len(b)}段落（{o["--block"]}段落まで。画像かカードを挟むか、情報を削る）: 行数 {rows}')
    avg = sum(map(len, paras)) // max(len(paras), 1)
    if avg > o['--avg']:
        hits.append(f'段落の平均 {avg}字（{o["--avg"]}字以下）')
    print('\n'.join(hits) if hits else f'OK（段落の平均 {avg}字）')
    return 1 if hits else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
