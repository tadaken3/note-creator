# ネタと筋書き

## 読者とやりたいこと

- 読者は、iOSアプリを個人開発している人と、これから始めたい人。
- Macの前に座る時間が取れなくても、アプリの改善を進めたい。「iOSアプリはMacがないと作れない」と思って手が止まっている。
- 読み終えたら、分析から配信までの6つの工程を、どのサービスに任せれば手元のMacなしで回せるかがわかる。

## 記事の種類

作ってみた、やってみた

## 材料

- スライド「MacなしでiOSアプリを開発する」（Speaker Deck、2026-12-05公開、17枚）。いまのところ、本文に書ける事実はすべてここから。
  https://speakerdeck.com/kent_code3/mac-ios
- スライド3〜4枚目: 「iOSアプリの開発に、Macは必要ですか？」「Macを開かずに、分析から配信まで回しています。」
- スライド6枚目（全体図）: 分析（muse）→ 起票（GitHub Issues）→ 開発（Claude Code）→ ビルド（Xcode Cloud か GitHub Actions → TestFlight）→ 確認（iPhone）→ 配信（App Store Connect）。配信後の数字（RevenueCat / App Store Connect）を、また分析へ戻す。「配信して終わりではなく、数字を見て次のIssueへ戻る」
- スライド7枚目: 「この一周に、Macは出てこない。ビルドも署名も、手元のMacではなくクラウドで行う」
- スライド8枚目（工程1–2）: museでRevenueCatとApp Store Connectの数字を分析する。見つけた課題と打ち手をGitHubのIssueに書く。Issueがそのまま Claude Code への指示書になる。
- スライド9枚目（工程3–4）: Claude CodeがIssueを読み、クラウド上で実装する。ビルドと署名はXcode CloudかGitHub ActionsのMacランナーが担う。できたビルドはTestFlightに届く。開発中のゲーム「THE SAUNA」はGitHub ActionsのMacランナーでビルドしている。
- スライド10枚目（工程5–6）: TestFlightから自分のiPhoneにインストールする。実機で触り、直したい点はIssueに戻す。問題がなければApp Store Connectで審査に出して配信する。
- スライド11枚目（整理の表）: コードを書く→Claude Code、ビルドして署名する→Xcode CloudかGitHub Actions、実機に入れて試す→TestFlightとiPhone、審査に出して配信する→App Store Connect。
- スライド12〜13枚目: Issueを起点にすると、分析と開発が一つの輪でつながる。まず1つのIssueをClaude Codeに渡してみる。開発の輪が回りだしたら、ビルドと配信へ広げていく。
- スライド15〜16枚目: 「THE SAUNA」（サウナ経営シミュレーション）もMacなしで作っている。TestFlightのベータ版の案内。
- TestFlightのURL（前回の記事で本人から受け取ったもの）: https://testflight.apple.com/join/FZSTb8nq
- 関連する自分のnote: 前回の「THE SAUNA」の記事（`articles/2026-12-04-concept-video-driven-dev/`）。公開済みならURLをもらってカードにする。
- 本人の話（2026-12-05）: museはMetaのスタンドアローン型のAIエージェント。App Store ConnectやRevenueCatにアクセスできるようにして、データを取得して分析できるようにしている。
- 本人の話（2026-12-05）: Macの代わりにはiPhoneかChromebookを使っている。Macなしで回すようになったのは、Claude Codeなどでどこでも開発できるようにしたかったから。
- 本人の話（2026-12-05）: この流れは、Your Timeや旬メモの機能追加で使っている。
- 本人の話（2026-12-05）: Xcode Cloudの場合は、最初にMacでワークフローを作る必要がある。Your Timeと旬メモは、もともとXcode Cloudでワークフローを組んでいた。GitHub ActionsのMacランナーを使えば、完全にMacなしで開発できる。App Store Connectで証明書を取得して、GitHub Secretsに入れている。THE SAUNAは完全にMacなしで、iPhoneとChromebookだけで開発している。
- 本人の話（2026-12-05）: 詰まった所は特になし。
- 前回の記事（公開済み、本人から）: https://note.com/ken_t_code/n/n25ef9148f5b2
- 本人の話（2026-12-05）: 証明書とGitHub Secretsの設定は、ChromebookでClaude Codeに聞きながら進めた。
- 本人の話（2026-12-05）: サウナの帰りにiPhoneでIssueを書いたら、家に着く頃にはTestFlightに届いている。厳密にはIssueもmuseが記載していて、本人はmuseに依頼するだけ。
- 本人の話（2026-12-05）: 最近のYour Timeと旬メモのリリースがこの流れなので、リリースから実例を拾ってよい。
- 旬メモのリリースv1.4.2（GitHub、2026-11-15）から拾った実例: Issue #211「レビュー依頼に価値体験ベースのトリガーを追加する（現在レビュー2件）」。App Storeの評価は2件。既存のトリガーは買い物メモ削除の累計3回だけ。Issueの作成が10:25（UTC）、PR #212のマージが10:55で、約30分。
- 旬メモのPR #223とYour TimeのPR #328（どちらも2026-11-27）: App Store Connect APIで、What's Newの入力と審査提出をGitHub Actionsから実行できるようにした。
- museの発表元の確認（2026-12-05）: Metaが2026年9月に出したパーソナルAIエージェント。https://about.fb.com/news/2026/09/introducing-muse
- 画像はスライドの6、15枚目をそのまま使っている。見出し画像（img/eyecatch.png、1280×670px）は1枚目から作った。

## 本人に確かめること

- タイトルは案1を仮で入れている。本人の返事がまだない。
- 構成は、本人の話を受けて「Xcode Cloudは最初だけMacが必要」の節を足し、整理の表を「Issueを渡すとiPhoneにビルドが届く」の節へ入れた。
- 「RevenueCatは、アプリ内課金を管理するサービスです」「Macランナーとは、GitHubが用意しているクラウド上のMacのことです」は、読者向けに足した用語の説明。
- 「ボクの仕事は、何を作るかの判断と、iPhoneでの確認になりました」は、スライド12枚目の「自分は判断と確認に集中しよう」から書いた。
- 「一度もMacを使わずに、TestFlightでベータ版を配るところまで来ました」は、「完全にMacなし」とTestFlightの案内から書いた。
- Issue #211には累計ダウンロード508件と、検索からのタップ率（10.2%→6.3%）も書いてあるが、本人がこの記事のために出した数字ではないので本文には入れていない。入れてよいか。
- 「約30分」はIssueの作成からPRのマージまでの時間。TestFlightに届くまでの時間ではない。
- 費用（Macランナー、Xcode Cloud）は答えがなかったので書いていない。

## タイトル案（3つまで）

1. MacなしでiOSアプリを開発する方法
2. iOSアプリの開発に、Macは必要ですか？
3. Macを開かずに、iOSアプリを分析から配信まで回している話

## 筋書き

| 節 | 読者のどの困りごとに答えるか | 引く実物 | 見せ方 |
|---|---|---|---|
| 冒頭 | 何の話で、何が得られるか | スライド3〜4枚目、手元はiPhoneかChromebook（本人の話） | スライドのカード |
| どこでも開発できるようにしたかった | なぜMacなしにしたのか | きっかけ、使っているアプリ（本人の話） | 文章だけ（本人の事情を語る節なので） |
| 分析から配信までの6つの工程 | 全体として何をどこに任せるのか | スライド6〜7枚目 | 全体図の画像 |
| 数字を読んでやることをIssueに書く | 何を作るかをどう決めるのか | スライド8枚目、museの説明（本人の話） | 文章だけ（Issueの実例がないため） |
| Issueを渡すとiPhoneにビルドが届く | ビルドと署名、実機確認はどうするのか | スライド9〜11枚目 | 小さい表（4行） |
| Xcode Cloudは最初だけMacが必要 | 本当に一度もMacを使わずに済むのか | 本人の話、スライド15枚目 | THE SAUNAの画面、前回の記事のカード |
| 最初の一歩は1つのIssueから | 自分で始めるには | スライド13、16枚目 | TestFlightのリンク |
| noteでフォローしてくれると嬉しいです | 締めの定型 | voice.md | プロフィールのカード |
