"""研修の「外気浴を横に広げる」章を撮る。使い方: cd 作業ツリー && xvfb-run python3 tut_shot.py 出力 接頭辞 mode"""
import ctypes, os, sys
import numpy as np
OUT, PRE, MODE = sys.argv[1], sys.argv[2], sys.argv[3]
ROOT = os.path.abspath("sauna_inc"); sys.path.insert(0, ROOT); os.chdir(ROOT)
import pyxel
from PIL import Image
pyxel.run = lambda u, d: None
import device
device.screen_size = lambda: (512, 288)
for n, f in (("load", lambda key=None: None), ("save", lambda data, key=None: None),
             ("load_meta", lambda: {"best_rank": 100, "cleared": [], "bgm": False, "se": False, "achievements": []}),
             ("save_meta", lambda m: None), ("clear_save", lambda slot=0: None),
             ("save_archive", lambda a: None), ("load_archive", lambda: []), ("is_touch", lambda: True)):
    setattr(device, n, f)
import app as appmod
a = appmod.App(); os.chdir(ROOT)
import const as c
from sim.game import Game
from view import tutorial as tv
W, H = pyxel.width, pyxel.height
def save(name):
    a.draw()
    pal = np.array([[x >> 16 & 255, x >> 8 & 255, x & 255] for x in pyxel.colors], dtype=np.uint8)
    buf = np.ctypeslib.as_array(ctypes.cast(pyxel.screen.data_ptr(), ctypes.POINTER(ctypes.c_uint8)), shape=(H, W))
    Image.fromarray(pal[buf].copy()).resize((W * 2, H * 2), Image.NEAREST).save(os.path.join(OUT, PRE + name + ".png"))
    print("saved", name)
try: a._play(Game(7, "tokyo"), new=True)
except TypeError: a._play(Game(7, "tokyo"))
v, g = a.scene, a.game
for _ in range(120): a.update()
v.start_tutorial(tv.KEYS.index("expand"))
for _ in range(30): a.update()
print("rooms", [(r["id"], r["kind"], r["floor"]) for r in g.rooms])
if MODE == "before":
    other = next(r for r in g.rooms if r["kind"] == "locker")
    v.selected = other["id"]; v.panel.open_room(other["id"])
    for _ in range(5): a.update()
    save("expand_panel")
else:
    # 枠の外（左上のお店の絵）を押す
    v.tap(60, 120) if hasattr(v, "tap") else None
    for _ in range(5): a.update()
    save("expand_block")
