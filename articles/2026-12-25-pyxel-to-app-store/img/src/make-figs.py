"""記事の図を作る。python3 make-figs.py → node render.js
fig-blur は、ゲームと同じフォント（umplus_j10r.bdf）の字を実機と同じ計算で拡大した再現図。
直す前: 288→393 に最近傍で拡大し、端末の画素で3倍。直した後: どのドットも4画素。"""
import sys, json, pathlib
from PIL import Image
D = pathlib.Path(__file__).parent
BDF = sys.argv[1] if len(sys.argv) > 1 else '/home/user/tadaken3/the-sauna/sauna_inc/assets/umplus_j10r.bdf'

shot = Image.open(D/'store-01.png').convert('RGB')
w, h = shot.size
shot.resize((1280, round(1280*h/w)), Image.LANCZOS).save(D.parent/'fig-game.png')
k = w/2576
shot.crop([round(v*k) for v in (345, 250, 2231, 1100)]).save(D/'game.png')

def glyphs(text):
    want = {}
    for c in text:
        want[ord(c)] = c
    out, enc, rows, on, bbx = {}, None, [], False, None
    for l in open(BDF, encoding='latin1'):
        l = l.strip()
        if l.startswith('ENCODING'): enc = int(l.split()[1])
        elif l.startswith('BBX'): bbx = list(map(int, l.split()[1:]))
        elif l == 'BITMAP': on, rows = True, []
        elif l == 'ENDCHAR':
            on = False
            if enc in want: out[want[enc]] = (bbx, rows)
        elif on: rows.append(l)
    return out

TEXT = '水風呂'
g = glyphs(TEXT); src = Image.new('1', (11*len(TEXT)+2, 13))
for i, c in enumerate(TEXT):
    (bw, bh, bx, by), rows = g[c]
    for y, r in enumerate(rows):
        v, n = int(r, 16), len(r)*4
        for x in range(bw):
            if v >> (n-1-x) & 1: src.putpixel((1+i*11+x+bx, 1+(10-bh-by-2)+y+1), 1)
def paint(size, f):
    im = Image.new('RGB', size, '#1b1612')
    for y in range(size[1]):
        for x in range(size[0]):
            if src.getpixel(f(x, y)): im.putpixel((x, y), (243, 236, 226))
    return im
s = 393/288
W, H = src.size
cs = (int(W*s), int(H*s))
before = paint(cs, lambda x, y: (min(W-1, int((x+.5)/s)), min(H-1, int((y+.5)/s)))).resize((cs[0]*3, cs[1]*3), 0)
after = paint((W, H), lambda x, y: (x, y)).resize((W*4, H*4), 0)
for n, im in (('before', before), ('after', after)):
    im.resize((im.width*4, im.height*4), 0).save(D/f'{n}.png')

CSS = '''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=DotGothic16&family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">
<style>body{margin:0}.w{width:1280px;box-sizing:border-box;padding:60px 64px 52px;position:relative;font-family:'Noto Sans JP',sans-serif;color:#f3ece2;
background:linear-gradient(rgba(255,255,255,.08) 2px,transparent 2px) 0 0/120px 120px,linear-gradient(90deg,rgba(255,255,255,.08) 2px,transparent 2px) 0 0/120px 120px,#1d3461}
.w:before{content:'';position:absolute;inset:14px;border:3px solid rgba(255,255,255,.75)}
h1{margin:0 0 38px;font:400 58px/1.3 'DotGothic16';padding-bottom:20px;border-bottom:5px solid #fff}em{font-style:normal;color:#ffd25a}
'''
def page(name, css, body):
    (D/f'{name}.html').write_text(CSS+css+'</style></head><body><div class="w">'+body+'</div></body></html>', encoding='utf8')

steps = [('Pythonのコード', 'Pyxelでゲームを書く'), ('Web版', 'ブラウザで動く形にする'), ('iOSアプリ', 'CapacitorでWeb版を包む'), ('App Store', 'GitHub Actionsでビルドして送る')]
page('fig-flow', '''.s{display:flex;align-items:center;gap:34px;background:#1a2f57;border:4px solid #fff;border-radius:16px;padding:22px 34px}
.n{font:400 64px/1 'DotGothic16';color:#f6c08a;width:50px}.t{font-weight:900;font-size:44px;width:400px}.d{font-weight:500;font-size:34px;color:#e6ecf5}
.a{text-align:center;color:#ffd25a;font-size:30px;line-height:1;padding:9px 0}''',
 '<h1>Pyxelのゲームが<em>iPhoneアプリ</em>になるまで</h1>'+'<div class="a">▼</div>'.join(f'<div class="s"><div class="n">{i}</div><div class="t">{t}</div><div class="d">{d}</div></div>' for i, (t, d) in enumerate(steps, 1)))

rows = [('通信', '起動のときに、必要な<br>ファイルを外から読む', '全部アプリの中に<br>入れておく'), ('セーブ', '読み込み直すと<br>消える', '端末に保存して<br>控えも作る'), ('音', 'アプリに戻ると<br>止まることがある', 'タップしたときに<br>鳴らし直す')]
page('fig-three', '''table{width:100%;border-collapse:collapse;background:#1a2f57}td,th{border:3px solid rgba(255,255,255,.75);padding:26px 28px;text-align:left;font-size:36px;line-height:1.45;font-weight:700}
th{font-size:32px;background:#10203f;color:#b9c6dc}td:first-child{font:400 52px 'DotGothic16';color:#f6c08a;white-space:nowrap}td:last-child{color:#ffd25a}''',
 '<h1>そのままだと困ること<em>3つ</em></h1><table><tr><th></th><th>そのままだと</th><th>やったこと</th></tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>')

page('fig-blur', '''.g{display:grid;grid-template-columns:1fr 1fr;gap:36px}.c{border:4px solid #fff;border-radius:16px;background:#1b1612;overflow:hidden}
.c img{display:block;width:100%;height:230px;object-fit:contain;image-rendering:pixelated}.c p{margin:0;padding:20px 26px;background:#1a2f57;font-weight:700;font-size:34px;line-height:1.45}.c b{display:block;font:400 44px/1.4 'DotGothic16'}.x b{color:#ff8aa8}.y b{color:#8fdc6a}''',
 '<h1>iPhoneでの<em>1ドットの大きさ</em></h1><div class="g"><div class="c x"><img src="before.png"><p><b>直す前</b>3画素と6画素が混ざる</p></div><div class="c y"><img src="after.png"><p><b>直したあと</b>どれも4画素</p></div></div>')

page('eyecatch', '''.w{height:670px;padding:0;overflow:hidden}.w:before{display:none}
img{position:absolute;right:-420px;top:0;height:670px;image-rendering:pixelated}
.f{position:absolute;inset:0;background:linear-gradient(90deg,#1d3461 0 48%,rgba(29,52,97,0) 70%)}
.t{position:absolute;left:56px;top:52px;font-weight:900;font-size:124px;line-height:1.3;white-space:nowrap;text-shadow:0 0 18px #1d3461,0 0 18px #1d3461,0 0 6px #1d3461}
.k{position:absolute;left:62px;bottom:44px;font-weight:700;font-size:34px;text-shadow:0 0 10px #1d3461}''',
 '<img src="game.png"><div class="f"></div><div class="t">Pyxelの<br>ゲームを<br><em>App Storeへ</em></div><div class="k">Ken.T ｜ THE SAUNA開発者</div>')
(D/'figs.json').write_text(json.dumps(['fig-flow', 'fig-three', 'fig-blur', 'eyecatch']))
