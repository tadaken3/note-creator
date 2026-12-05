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

## 本人に確かめること

スライドには手順はあるが、体験（きっかけ、詰まった所、数字）がない。次の答えが本文の材料になる。

- 「muse」とは何か。読者に1〜2文で説明する必要がある（自作のツールか、既存のサービスか）。
- Macなしで回すようになったきっかけ。いつ頃から、どんな事情で（外出先、子育ての合間、など）。
- Macの代わりに、手元では何を使っているか（iPhoneだけ、iPad、ブラウザのClaude Codeなど）。
- 実際にこの一周で出したアップデートの例を1つ。どのアプリの、どんなIssueだったか。
- 最初の準備（Xcodeプロジェクトの作成、証明書や署名の設定、Xcode Cloudのワークフロー作成）にはMacを使ったか。使ったなら、正直にそう書きたい。
- Xcode CloudとGitHub Actionsの使い分け。THE SAUNAがGitHub Actionsなのはなぜか。既存の3本はどちらか。
- 詰まった所、うまくいかなかった所。
- かかる費用（GitHub ActionsのMacランナー、Xcode Cloud）を書くか。
- 前回の記事（コンセプト動画駆動開発）のnoteのURL。

## タイトル案（3つまで）

1. MacなしでiOSアプリを開発する方法
2. iOSアプリの開発に、Macは必要ですか？
3. Macを開かずに、iOSアプリを分析から配信まで回している話

## 筋書き

| 節 | 読者のどの困りごとに答えるか | 引く実物 | 見せ方 |
|---|---|---|---|
| 冒頭 | 何の話で、何が得られるか | スライド1、4枚目。きっかけ（本人に確認） | スライドのカード |
| iOSアプリの開発にMacは必要ですか？ | Macの前に座れないと開発が進まない | スライド3〜4枚目。きっかけと手元の道具（本人に確認） | 文章だけ（本人の事情を語る節なので） |
| 分析から配信まで6つの工程を一周する | 全体として何をどこに任せるのか | スライド6〜7枚目 | 全体図の画像 |
| 数字を読んで、やることをIssueに書く | 何を作るかをどう決めるのか | スライド8枚目。museの説明と、実際のIssueの例（本人に確認） | Issueの例の引用か画面写真 |
| Issueを渡すとiPhoneにビルドが届く | ビルドと署名、実機確認はどうするのか | スライド9〜10、15枚目。THE SAUNAの画面 | THE SAUNAの開発中の画面 |
| Macの仕事はクラウドが分担している | 結局、Macの役目は誰が担うのか。最初の準備は？ | スライド11枚目。最初の準備にMacを使ったか（本人に確認） | 小さい表（4行） |
| まずは1つのIssueから | 自分で始めるには | スライド13、16枚目。TestFlightのURL | TestFlightのリンク、締めの定型とカード |
