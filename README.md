# note-creator

[Ken.T の note](https://note.com/ken_t_code) の記事を、Claude Code と一緒に書くためのリポジトリです。

構成の決め方、Ken.T の語り口、AI が書いた文に見える箇所の直し方を、スキル（Claude が読む手順書）と検査スクリプトにまとめています。進め方と検査は [minorun-blog-skill](https://github.com/minorun365/minorun-blog-skill) をもとにし、文体は Ken.T の note とブログ「[タダケンのEnjoy Tech](https://tadaken3.hatenablog.jp/)」の記事32本から作りました。

## 使い方

このリポジトリで Claude Code を開いて、書きたいことを頼みます。

> 今月の「個人開発で暮らしたい」を書きたい。今月は◯◯をリリースして、△△に登壇した。

Claude は次の順に進めます。

1. `articles/日付-スラッグ/` を作り、`brief.md` にネタを整理する。足りない事実は聞いてくる
2. 構成案とタイトル案（3つまで）を出す
3. 合意したら `article.md` に本文を書く
4. 検査を流して直す
5. 「緊張と弛緩」で面白さを判定し、`review.md` にレポートを書く
6. 本人が note のエディタへ貼って公開する

## 中身

| 場所 | 内容 |
|---|---|
| `.claude/skills/note-writer/SKILL.md` | 依頼から公開までの進め方、紙面の作法、書いたあとの検査 |
| `.claude/skills/note-writer/references/voice.md` | タイトルの型、書き出し、語り口、締め方 |
| `.claude/skills/note-writer/references/story.md` | 書く前の筋書き、記事の種類ごとの骨格（連載、リリース、作ってみた、書評、お知らせ、エッセイ） |
| `.claude/skills/note-writer/references/ai-smell.md` | AI が書いた文に見える語・文・見出し・構成と、その直し方 |
| `.claude/skills/note-writer/references/note.md` | note の書式、分量、ハッシュタグ、公開の手順 |
| `.claude/skills/note-writer/references/review.md` | 読み物として面白いかの判定（緊張と弛緩）。S〜D の評価とレポートの形 |
| `.claude/skills/note-writer/scripts/` | 記事を測る検査スクリプト5本 |
| `articles/_template/` | 記事のひな形（`brief.md` と `article.md`） |
| `docs/voice-sources.md` | 文体の資料にした記事の一覧 |

## コマンド

新しい記事のフォルダを作ります。

```bash
scripts/new-article.sh sauna-driven-dev
```

記事を検査します。Python 3 だけで動きます。

```bash
scripts/check.sh articles/2026-12-04-sauna-driven-dev/article.md
```

note の記事を手元へ取り込みます。文体の資料を見直すときに使います。

```bash
python3 scripts/fetch-note.py ken_t_code
```

## 検査で見ているもの

| スクリプト | 見るもの |
|---|---|
| `check-note.py` | note で使えない記法、タイトル、ハッシュタグ、見出し画像、本文の字数 |
| `check-phrases.py` | AI が書いた文に出やすい語、ダッシュ、太字と「！」の数 |
| `check-density.py` | 段落と文の長さ、薄い節、文字のかたまり |
| `check-commas.py` | 読点の打ちすぎと詰まり |
| `check-story.py` | 同じ形の見出し、数字の詰め込み、見出しの読点（警告だけ） |

基準は、Ken.T が手で書いたと思われる記事で試して決めました。口ぐせに当たって直したくない語は、`check-phrases.py` の `--allow` で外せます。

## 面白さの判定

検査スクリプトが見るのは書式と文の形です。読み物として面白いかどうかは、Claude が原稿を読んで「緊張と弛緩」の3つの軸（緊張、弛緩、偏愛）で判定し、S〜D の評価を付けます。「この記事を判定して」と頼むと、記事のフォルダに `review.md` ができます。

考え方は、柳川慶太さんが公開している「note記事添削Gem」をもとにしています。

## 文体の資料を育てる

`voice.md` は、書いた記事が増えたら見直します。本人が直した文と、その理由をスキルへ書き足していくと、次の記事から同じ指摘が要らなくなります。

## まだ無いもの

- 見出し画像と図を作る仕組み。参考にした minorun-blog-skill には、HTML で図を組んで検査する仕組みがあります
- note へ貼ったときに書式がどこまで引き継がれるかの確認。最初の1本で確かめて `note.md` を直します

## License

Apache License 2.0。minorun-blog-skill（Copyright 2026 Minoru Onda）から引いた部分は `NOTICE` に書いています。
