# THE SAUNA 1.2.1 の「技と道具」の画面を撮る（the-sauna の 63832e0 で確認）。ゲームのリポジトリの直下で、
#   SDL_AUDIODRIVER=dummy xvfb-run -a python3 このファイル 出力フォルダ
# 準備の部分は、ゲームの tools/make_store_shots.py をそのまま読む。
import os, sys
out=os.path.abspath(sys.argv[1]); os.makedirs(out,exist_ok=True)
sys.argv=['make_store_shots.py','iphone']
src=open('tools/make_store_shots.py').read().split('if "onemore" in sys.argv')[0]
__file__=os.path.abspath('tools/make_store_shots.py')
exec(compile(src,__file__,'exec'))
import onemore_scene as scene
game,_=scene.shop(Game,put)
a._play(game,new=True); v=a.scene; v.tutorial=None
import text_ja as t
m=v.manage; m.open(); m.tab=t.TABS.index('スタッフ'); m.person='aufguss'; m.moves=True
s=game.staff['aufguss']
for tool in c.TOOLS:
    s['tool']=tool
    for f in range(8):
        for _ in range(6): fr=shot()
        Image.fromarray(fr).save(f'{out}/{tool}-{f}.png')
print(fr.shape, m._moves_buttons())
