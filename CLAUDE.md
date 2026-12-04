# note-creator

Ken.T（https://note.com/ken_t_code）の note 記事を書くためのリポジトリ。

- note の記事を書く、直す、構成を考えるときは、先に note-writer スキル（`.claude/skills/note-writer/SKILL.md`）を読む。
- 記事は `articles/日付-スラッグ/` に置く。`scripts/new-article.sh スラッグ` で作る。
- 本文を書く前に `brief.md` を埋め、構成案とタイトル案（3つまで）を本人に見せて合意を取る。
- 本人が言っていない体験、数字、感想を書かない。足りない事実は聞く。
- 書き換えるたびに `scripts/check.sh articles/…/article.md` を流し、OK にしてから見せる。
- 検査が OK になったら、`references/review.md` の「緊張と弛緩」で面白さを判定し、記事のフォルダに `review.md` を書く。
- note への公開は本人が手で行う。手順は `.claude/skills/note-writer/references/note.md`。
- 本人から文章の指摘を受けたら、なぜ不自然だったかを突き止めて、スキルの該当ファイルへ書き足す。
