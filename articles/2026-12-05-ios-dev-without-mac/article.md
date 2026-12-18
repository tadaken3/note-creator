---
title: iPhoneとChromebookだけでiOSアプリを開発している話
hashtags: [個人開発, アプリ, iOSアプリ開発, ClaudeCode, AIとやってみた]
eyecatch: img/eyecatch.png
price: 0
status: published
url: https://note.com/ken_t_code/n/n302fbc2d22bc
---

こんにちは。
Ken.Tです。

iOSアプリの開発には、Macが必要だと思っていませんか？

ボクは最近、Macを開かずにiOSアプリを開発しています。数字の分析からApp Storeへの配信まで、手元で使うのはiPhoneかChromebookです。この流れをスライドにまとめたので、noteにも書いておきます。

https://speakerdeck.com/kent_code3/mac-ios

## どこでも開発できるようにしたかった

Macなしで回すようになったのは、Claude Codeなどを使ってどこでも開発できるようにしたかったからです。

例えば、サウナの帰りにiPhoneでmuseに依頼すると、家に着く頃にはTestFlightにビルドが届いています。

いまは「Your Time」と「旬で選ぶ買い物メモ」の機能追加を、この流れで出しています。開発中のサウナ経営シミュレーションゲーム「THE SAUNA」は、**最初からiPhoneとChromebookだけ**で作っています。

## 分析から配信までの6つの工程

やっていることを順に並べると、分析から配信まで6つの工程になります。工程ごとに使っているサービスを書いたのが次の図です。

![分析から配信までの全体図。配信後の数字を見て、次のIssueへ戻る](img/fig-overview.jpg)

**この一周にMacは出てきません。**ビルドも署名も、手元のMacではなくクラウドで行っています。

配信したら終わりではなく、配信後の数字を見てまた次のIssueを書きます。

## 数字を読んでやることをIssueに書く

最初の工程は分析で、museを使っています。museとは、Metaが出しているスタンドアローン型のAIエージェントのことです。

RevenueCatとApp Store Connectにアクセスできるようにしてあるので、museがデータを取ってきて分析してくれます。見つけた課題と打ち手をGitHubのIssueに書くのもmuseで、ボクはmuseに依頼するだけです。

この**IssueがそのままClaude Codeへの指示書**になります。

例えば、旬で選ぶ買い物メモはApp Storeのレビューが2件しかありませんでした。レビュー依頼が出るきっかけが「買い物メモを3回削除したとき」しかなかったので、「アプリの価値を感じた直後にも依頼する」というIssueになりました。

## Issueを渡すとiPhoneにビルドが届く

Issueを渡すと、Claude Codeがそれを読んでクラウドの上で実装してくれます。先ほどのレビュー依頼のIssueは、museが起票してから約30分後には実装がマージされていました。これすごくないですか？

ビルドと署名は、Xcode CloudかGitHub ActionsのMacランナーの担当です。Macランナーとは、GitHubが用意しているクラウド上のMacのことです。

できたビルドはTestFlightに届くので、自分のiPhoneにインストールして触ります。直したい点が見つかったらIssueに戻し、問題がなければApp Store Connectから審査に出して配信します。

Macでやっていた仕事を、いま誰が担っているかを表にしました。

| Macでやっていたこと | いまの担い手 |
|---|---|
| コードを書く | Claude Code |
| ビルドして署名する | Xcode CloudかGitHub Actions |
| 実機に入れて試す | TestFlightとiPhone |
| 審査に出して配信する | App Store Connect |

最近は、App Storeに載せる更新内容の入力と審査への提出も、GitHub Actionsから実行できるようにしました。ボクの仕事は、何を作るかの判断とiPhoneでの確認になっています。

## Xcode Cloudは最初だけMacが必要

1つ注意点があって、Xcode Cloudを使う場合は最初にMacでワークフローを作る必要があります。

Your Timeと旬で選ぶ買い物メモは、もともとXcode Cloudでワークフローを組んでいたので、いまもそのまま使っています。

一方で、**GitHub ActionsのMacランナーを使えば、完全にMacなしで開発できます。**署名に使う証明書はApp Store Connectで取得して、GitHubのSecretsに入れています。

THE SAUNAはこのやり方です。設定はChromebookでClaude Codeに聞きながら進めて、一度もMacを使わずにTestFlightでベータ版を配るところまで来ました。

![開発中の「THE SAUNA」。ビルドはGitHub ActionsのMacランナーで行っている](img/fig-sauna.jpg)

THE SAUNAの作り始めについては、以下のnoteにまとめたので、ご参考になれば幸いです。

https://note.com/ken_t_code/n/n25ef9148f5b2

## 最初の一歩は1つのIssueから

6つの工程を一度に組む必要はないかなと思っています。まずは1つのIssueをClaude Codeに渡してみて、開発が回りだしたら、ビルドと配信へ広げていくのがオススメです。

Macなしで作っているTHE SAUNAは、TestFlightでベータ版を公開しています。よかったら遊んでみてください！

https://testflight.apple.com/join/FZSTb8nq

## noteでフォローしてくれると嬉しいです

個人開発について情報発信しているので、noteをフォローしていただけると励みになります！「1%良い選択を、毎日に。」をモットーにアプリを開発しています。

https://note.com/ken_t_code

今日も個人開発頑張っていきましょう。
それでは！
