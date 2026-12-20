"""ゲームのある版（作業ツリー）で、経営メニューの画面を撮る。
使い方: cd 作業ツリー && SDL_AUDIODRIVER=dummy xvfb-run -a python3 shot.py 出力フォルダ 接頭辞
"""
import ctypes, os, sys, traceback
import numpy as np
OUT, PRE = sys.argv[1], sys.argv[2]
ROOT = os.path.abspath("sauna_inc"); sys.path.insert(0, ROOT); os.chdir(ROOT)
import pyxel
from PIL import Image
pyxel.run = lambda u, d: None
tap = {"on": False}
real_btnp = pyxel.btnp
pyxel.btnp = lambda k, *a, **kw: tap["on"] if k == pyxel.MOUSE_BUTTON_LEFT else real_btnp(k, *a, **kw)
import device
device.screen_size = lambda: (512, 288)
for n, f in (("load", lambda key=None: None), ("save", lambda data, key=None: None),
             ("load_meta", lambda: {"best_rank": 100, "cleared": ["tokyo", "city"], "bgm": False, "se": False,
                                    "tutorial": "done", "achievements": []}),
             ("save_meta", lambda m: None), ("clear_save", lambda slot=0: None),
             ("save_archive", lambda a: None), ("load_archive", lambda: []), ("is_touch", lambda: True)):
    setattr(device, n, f)
import app as appmod
a = appmod.App(); os.chdir(ROOT)
import const as c, text_ja as t
from sim.game import Game
W, H = pyxel.width, pyxel.height
def save(name):
    v = a.scene
    try: v.message = None; v.confetti.clear()
    except Exception: pass
    a.draw()
    pal = np.array([[x >> 16 & 255, x >> 8 & 255, x & 255] for x in pyxel.colors], dtype=np.uint8)
    buf = np.ctypeslib.as_array(ctypes.cast(pyxel.screen.data_ptr(), ctypes.POINTER(ctypes.c_uint8)), shape=(H, W))
    Image.fromarray(pal[buf].copy()).resize((W * 2, H * 2), Image.NEAREST).save(os.path.join(OUT, PRE + name + ".png"))
    print("saved", name)
def run(n):
    v, g = a.scene, a.game
    for _ in range(n):
        a.update()
        if getattr(v, "overlay", None) == "incident":
            g.incident = None; v.overlay = v.overlay_data = None
def put(game, kind, w=None):
    while game.find_space(kind, w=w) is None and game.extend(): pass
    x, side = game.find_space(kind, w=w)
    return game.build(kind, 0, x, side, w)
def tryit(f):
    try: return f()
    except Exception: traceback.print_exc(limit=1)
try: a._play(Game(7, "tokyo"), new=True)
except TypeError: a._play(Game(7, "tokyo"))
v, g = a.scene, a.game
v.tutorial = None
g.funds = 400_000_000
tryit(lambda: [g.extend() for _ in range(6)])
tryit(lambda: put(g, "shop"))
tryit(lambda: put(g, "loyly", 4))
tryit(lambda: put(g, "bath", 3))
tryit(lambda: put(g, "restaurant", 4))
for item in ("hat", "tshirt", "towel", "sticker"):
    tryit(lambda: g.order(item))
    tryit(lambda: g.set_goods_auto(item, "high" if item == "hat" else "same"))
g.fame, g.fans, g.month, g.funds = 1.3, 340.0, 13, 28_400_000
tryit(lambda: setattr(v, "speed_index", 1))
run(c.TICKS_PER_MONTH * 2 + 200)
for tab, extra in (("方針", "guests"), ("ブランド", "goods")):
    v.manage.open(); v.manage.tab = t.TABS.index(tab); a.update(); save(tab)
    if hasattr(v.manage, extra):
        setattr(v.manage, extra, True); a.update(); save(tab + "_" + extra); setattr(v.manage, extra, False)
    v.manage.close()
