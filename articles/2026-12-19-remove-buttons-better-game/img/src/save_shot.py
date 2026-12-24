"""タイトル（はじめからの注意）と、お店をえらぶ画面（セーブの枠）を撮る。
使い方: cd 作業ツリー && SDL_AUDIODRIVER=dummy xvfb-run -a python3 save_shot.py 出力フォルダ 接頭辞 before|after
"""
import ctypes, os, sys
import numpy as np
OUT, PRE, MODE = sys.argv[1], sys.argv[2], sys.argv[3]
ROOT = os.path.abspath("sauna_inc"); sys.path.insert(0, ROOT); os.chdir(ROOT)
import pyxel
from PIL import Image
pyxel.run = lambda u, d: None
import device
device.screen_size = lambda: (512, 288)
store = {}
device.load = lambda key=device.SAVE_KEY: store.get(key)
device.save = lambda data, key=device.SAVE_KEY: None
device.load_meta = lambda: {"best_rank": 100, "cleared": ["tokyo", "city"], "bgm": False, "se": False,
                            "tutorial": "done", "achievements": [], "slot": 0}
device.save_meta = lambda m: None
device.clear_save = lambda slot=0: None
device.save_archive = lambda a: None
device.load_archive = lambda: []
device.is_touch = lambda: True
from sim.game import Game
def make(seed, stage, name, month):
    g = Game(seed, stage)
    g.month = month
    try: g.name = name
    except Exception: pass
    return g.to_dict()
if MODE == "before":
    store[device.SAVE_KEY] = make(7, "tokyo", "真夜中のサウナ", 30)
else:
    store[device.slot_key(0)] = make(7, "tokyo", "真夜中のサウナ", 30)
    store[device.slot_key(1)] = make(3, "city", "まちの湯", 14)
import app as appmod
a = appmod.App(); os.chdir(ROOT)
W, H = pyxel.width, pyxel.height
def save(name):
    a.draw()
    pal = np.array([[x >> 16 & 255, x >> 8 & 255, x & 255] for x in pyxel.colors], dtype=np.uint8)
    buf = np.ctypeslib.as_array(ctypes.cast(pyxel.screen.data_ptr(), ctypes.POINTER(ctypes.c_uint8)), shape=(H, W))
    Image.fromarray(pal[buf].copy()).resize((W * 2, H * 2), Image.NEAREST).save(os.path.join(OUT, PRE + name + ".png"))
    print("saved", name)
a._show_title()
if MODE == "before":
    a.scene.confirm_until = 10**9
    save("title_confirm")
else:
    a._show_slots()
    save("slots")
