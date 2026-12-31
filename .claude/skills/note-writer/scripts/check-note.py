#!/usr/bin/env python3
"""note に載せる原稿の書式・front matter・分量を測る。

  python3 check-note.py article.md [--min 800] [--max 2500] [--title 36] [--h2-max 7]

当たりを行番号つきで出し、1件でもあれば終了コード 1 を返す。「注意」は終了コードに含めない。

見るもの
  front matter : title があるか、長さ。hashtags が3〜5個か。eyecatch の指定とファイルの有無
  書式         : note で使わない記法（# と #### 以下の見出し、インラインコード、脚注、HTML、:::）
  画像         : 画像のファイルがあるか、キャプション（alt）があるか
  分量         : 本文の字数、大見出しの本数、画像の数、リンクカードの数
  冒頭         : 最初の見出しまでに画像かカードがあるか（注意）
"""
import os
import re
import sys


def main(argv):
    o = {'--min': 800, '--max': 2500, '--title': 36, '--h2-max': 7}
    files, it = [], iter(argv)
    for a in it:
        if a in o:
            o[a] = int(next(it))
        else:
            files.append(a)
    if not files:
        print(__doc__)
        return 0
    path = files[0]
    base = os.path.dirname(os.path.abspath(path))
    text = open(path, encoding='utf-8').read()
    hits, notes = [], []

    fm = {}
    m = re.match(r'\A---\n(.*?)\n---\n', text, flags=re.S)
    if not m:
        hits.append('front matter が無い（title, hashtags, eyecatch を書く）')
        body, offset = text, 0
    else:
        for line in m.group(1).split('\n'):
            k, _, v = line.partition(':')
            fm[k.strip()] = v.strip()
        body, offset = text[m.end():], m.group(0).count('\n')

    # 年間のまとめ（front matter に length: long）は、本人の合意のうえで長くしてよい
    if fm.get('length') == 'long':
        o['--max'] = max(o['--max'], 5000)
        o['--h2-max'] = max(o['--h2-max'], 9)

    # 挨拶やお知らせの短い記事（length: short）は、本人の指定で短くし、見出しを置かなくてよい
    short = fm.get('length') == 'short'
    if short:
        o['--min'] = min(o['--min'], 200)

    title = fm.get('title', '').strip('"\'')
    if not title:
        hits.append('front matter: title が空')
    elif len(title) > o['--title']:
        notes.append(f'front matter: title が{len(title)}字（目安は{o["--title"]}字まで）')
    tags = [t.strip().strip('"\'#') for t in fm.get('hashtags', '').strip('[]').split(',') if t.strip()]
    if not 3 <= len(tags) <= 5:
        hits.append(f'front matter: hashtags が{len(tags)}個（3〜5個）')
    eye = fm.get('eyecatch', '').strip('"\'')
    if not eye:
        hits.append('front matter: eyecatch（見出し画像）の指定が無い')
    elif not os.path.exists(os.path.join(base, eye)):
        notes.append(f'front matter: 見出し画像 {eye} がまだ無い（1280×670px で作る）')

    in_code = False
    chars = h2 = images = cards = 0
    lead_has_visual = seen_heading = False
    for i, raw in enumerate(body.split('\n'), offset + 1):
        s = raw.strip()
        if s.startswith('```'):
            in_code = not in_code
            continue
        if in_code or not s:
            continue
        hm = re.match(r'(#{1,6}) ', s)
        if hm:
            seen_heading = True
            lv = len(hm.group(1))
            if lv == 1:
                hits.append(f'{i}: # の見出し。タイトルは front matter に書き、本文は ## から始める')
            elif lv >= 4:
                hits.append(f'{i}: {"#" * lv} の見出し。note は大見出し（##）と小見出し（###）だけ')
            elif lv == 2:
                h2 += 1
            continue
        im = re.match(r'!\[([^\]]*)\]\(([^)]+)\)', s)
        if im:
            images += 1
            lead_has_visual |= not seen_heading
            if not im.group(1).strip():
                hits.append(f'{i}: 画像にキャプションが無い。何が写っているかを書く')
            src = im.group(2)
            if not src.startswith('http') and not os.path.exists(os.path.join(base, src)):
                notes.append(f'{i}: 画像 {src} がまだ無い')
            continue
        if re.match(r'https?://\S+$', s):
            cards += 1
            lead_has_visual |= not seen_heading
            continue
        if s.startswith(':::'):
            hits.append(f'{i}: ::: の枠は note に無い。地の文で書く')
            continue
        if re.search(r'`[^`]+`', s):
            hits.append(f'{i}: インラインコード。note では表示できないので、日本語で言うかコードブロックにする')
        if re.search(r'\[\^[^\]]+\]', s):
            hits.append(f'{i}: 脚注。note に無いので、括弧か地の文で書く')
        if re.search(r'<(?!https?:)[a-zA-Z/][^>]*>', s):
            hits.append(f'{i}: HTML タグ。note へ貼ると文字のまま出る')
        # THE SAUNA の公式サイトへのテキストリンクは、SKILL.md の決まりで入れるので注意を出さない
        if re.search(r'(?<!\!)\[[^\]]+\]\(https?://(?!the-sauna\.app)[^)]+\)', s):
            notes.append(f'{i}: 文中のリンク。カードにしたいなら URL だけの行にする')
        if re.match(r'\|\s*:?-{3,}', s):
            notes.append(f'{i}: Markdown の表。note には表が無く、貼ると記号のまま出るので、画像にして貼る')
        if not s.startswith('|'):
            plain = re.sub(r'\*\*|^[-*>] |^\d+\. |https?://\S+', '', re.sub(r'(?<!!)\[([^\]]+)\]\(https?://[^)]+\)', r'\1', s))
            chars += len(plain)

    if chars < o['--min'] or chars > o['--max']:
        hits.append(f'全体: 本文が{chars}字（{o["--min"]}〜{o["--max"]}字）')
    if h2 > o['--h2-max']:
        hits.append(f'全体: 大見出しが{h2}本（{o["--h2-max"]}本まで。4〜6本が目安）')
    if h2 == 0 and not short:
        hits.append('全体: 大見出し（##）が無い')
    if images == 0:
        notes.append('全体: 本文に画像が無い。画面写真か実物の写真を1つ入れる')
    if not lead_has_visual:
        notes.append('冒頭: 最初の見出しまでに画像もカードも無い。スマホの最初の1画面に1つ入れる')

    for h in hits:
        print(f'{path}:{h}')
    for n in notes:
        print(f'{path}:注意 {n}')
    summary = f'本文{chars}字・大見出し{h2}本・画像{images}・カード{cards}'
    print(f'OK（{summary}）' if not hits else f'{len(hits)}件（{summary}）')
    return 1 if hits else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
