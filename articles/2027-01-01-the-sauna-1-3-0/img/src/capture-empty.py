# だれもいないお店（「人なし」）を、時計と日付を出して撮る。都心のお店と、山あいのお店。使い方は capture.py と同じ。
import os, sys
out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
sys.argv = ['make_store_shots.py', 'iphone']
src = open('tools/make_store_shots.py').read()
head, rest = src.split('if "onemore" in sys.argv', 1)
shop = rest[rest.index('# --- 1. にぎわう店'):rest.index('# --- ヘッダーと検索結果用')]
__file__ = os.path.abspath('tools/make_store_shots.py')
exec(compile(head + shop, __file__, 'exec'))

def take(name, v, g):
    room = next(r for r in g.rooms if r['kind'] == 'sauna')
    v.start_watch(); v.watch['guests'] = False
    for j, dx in enumerate((0.5, 1.5, 3.0)):
        v.center = v.iso.p(room['x'] + room['w'] / 2 + dx, room['y'] + room['d'] / 2, 8)
        for i in range(3):
            for _ in range(50): a.update()
            v.watch['menu'] = 0
            for on, tag in ((True, 'clock'), (False, 'plain')):
                device.clock_on = device.date_on = on
                Image.fromarray(shot()).save(f'{out}/{name}-{tag}-{j}{i}.png')
    device.clock_on = device.date_on = False

take('city', v, g)
a._play(Game(3, 'mountain'), new=True)
v, g = a.scene, a.game
v.tutorial = None; g.funds = 300_000_000
put(g, 'tent', 3)
g.set_stove(next(r['id'] for r in g.rooms if r['kind'] == 'sauna'), 'wood')
g.fame, g.month, g.funds = 2.0, 21, 12_600_000
g.goal = len(goals.GOALS); v.speed_index = 1
run(300)
take('mountain', v, g)
