# 直す前の「客なし」で、だれもいないのにロッカーが開く画面を撮る。ゲームのリポジトリを 108b016（直す 1 つ前の版）にして、その直下で
#   SDL_AUDIODRIVER=dummy xvfb-run -a python3 このファイル 出力フォルダ
# 店の準備は capture.py と同じ。ロッカーに寄せて、続けて撮る。
import os, sys
out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
sys.argv = ['make_store_shots.py', 'iphone']
src = open('tools/make_store_shots.py').read()
head, rest = src.split('if "onemore" in sys.argv', 1)
shop = rest[rest.index('# --- 1. にぎわう店'):rest.index('# --- ヘッダーと検索結果用')]
__file__ = os.path.abspath('tools/make_store_shots.py')
exec(compile(head + shop, __file__, 'exec'))
v.start_watch()
fac = next(r for r in g.rooms if r['kind'] == 'locker')
v.center = v.iso.p(fac['x'] + fac['w'] / 2, fac['y'] + fac['d'] / 2, 8)
v.zoom_free = 2.0
for i in range(24):
    for _ in range(20): a.update()
    v.watch['menu'] = 0
    for guests, name in ((True, 'on'), (False, 'off')):
        v.watch['guests'] = guests
        Image.fromarray(shot()).save(f'{out}/{name}-{i:02d}.png')
