# THE SAUNA 1.3.0 の「眺める・撮影」と、清掃スタッフの画面を撮る（the-sauna の f9db855 で確認）。ゲームのリポジトリの直下で、
#   TZ=Asia/Tokyo SDL_AUDIODRIVER=dummy xvfb-run -a python3 このファイル 出力フォルダ
# 店の準備は、ゲームの tools/make_store_shots.py の「1. にぎわう店」をそのまま読む。
import os, sys
out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
sys.argv = ['make_store_shots.py', 'iphone']
src = open('tools/make_store_shots.py').read()
head, rest = src.split('if "onemore" in sys.argv', 1)
shop = rest[rest.index('# --- 1. にぎわう店'):rest.index('# --- ヘッダーと検索結果用')]
__file__ = os.path.abspath('tools/make_store_shots.py')
exec(compile(head + shop, __file__, 'exec'))
import text_ja as t

def keep(name, frame):
    Image.fromarray(frame).save(f'{out}/{name}.png')

keep('normal', shot())
# 清掃スタッフの画面（オート修繕をオン）
g.repair_auto = 50
v.open_cleaner()
for _ in range(10): a.update()
keep('cleaner', shot())
v.manage.close() if hasattr(v.manage, 'close') else v._close_panels()
v.start_watch()
for _ in range(60): a.update()
v.watch['menu'] = 100
keep('watch-menu', shot())
v.watch['menu'] = 0
for i in range(6):
    for _ in range(45): a.update()
    v.watch['menu'] = 0
    device.clock_on = device.date_on = device.logo_on = False
    v.watch['guests'] = True
    keep(f'watch-{i}', shot())
    device.clock_on = device.date_on = True
    keep(f'clock-{i}', shot())
    device.logo_on = True
    keep(f'logo-{i}', shot())
    device.clock_on = device.date_on = device.logo_on = False
    v.watch['guests'] = False
    keep(f'empty-{i}', shot())
# サウナ室と水風呂に寄せる（人ありと人なしを、同じ場所で）
room = next(r for r in g.rooms if r['kind'] == 'sauna')
v.center = v.iso.p(room['x'] + room['w'] / 2 + 1.5, room['y'] + room['d'] / 2, 8)
for i in range(4):
    for _ in range(60): a.update()
    v.watch['menu'] = 0
    v.watch['guests'] = True
    keep(f'bath-{i}', shot())
    v.watch['guests'] = False
    keep(f'bath-empty-{i}', shot())
