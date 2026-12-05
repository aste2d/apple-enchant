<div align="center">

# Apple Enchant

*サバイバルのバランスを意識した仕組みで、エンチャントされた金のリンゴを再生可能にします。*

[English](https://github.com/aste2d/apple-enchant/blob/main/README.md) · [简体中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_cn.md) · [繁體中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_tw.md) · [日本語](https://github.com/aste2d/apple-enchant/blob/main/README.ja_jp.md)

<a href="https://modrinth.com/datapack/apple-enchant"><img src="https://img.shields.io/badge/Download_on-Modrinth-00AF5C?style=for-the-badge&logo=modrinth&logoColor=white" alt="Download on Modrinth"></a>

</div>

## 目次

[エディションと導入](#editions) · [エンチャント](#enchanting) · [経験値の回収](#recovery) · [砕けた金のリンゴ](#item) · [設定](#settings) · [進捗](#advancements) · [アイテムの移行](#migration) · [作者より](#author) · [ライセンスとリンク](#license)

Apple Enchant は、経験値を使って金のリンゴをエンチャントし、加工によって経験値を回収できるようにします。以下の数値は **Minecraft 26.3 向け Fabric MOD 1.3.0** のものです。過去のデータパックはレシピが異なるため、対応バージョンのリリース情報を確認してください。

<a id="editions"></a>
## エディションと導入

| | MOD 版 | データパック版 |
| --- | --- | --- |
| 導入先 | Fabric 専用サーバー。26.3 には Fabric API と Java 25 が必要 | 対応するリリースをワールドの `datapacks` フォルダーに配置 |
| 設定 | OP 向けのゲーム内設定 | 固定のルール。設定メニューなし |
| アイテムの見た目 | 任意のサーバーリソースパックで専用の 16×16 テクスチャを表示 | エンチャントの輝きが付いたバニラのきらめくスイカの薄切り |
| クライアント側の導入 | MOD は不要 | MOD・リソースパックともに不要 |

[Modrinth](https://modrinth.com/datapack/apple-enchant/versions) から対応するバージョンをダウンロードしてください。同じワールドでは、いずれか一方のエディションを使用します。MOD の JAR をサーバーの `mods` フォルダーに入れて再起動してください。Modrinth が自動生成した旧 MOD パッケージはデータパックを包んだもので、新しい Fabric 版の設定やリソースパック機能は含みません。

MOD にはリソースパック機能を同梱しています。パックを受け入れると専用のリンゴが表示され、拒否するとエンチャントの輝きが付いたきらめくスイカの薄切りになります。機能は変わりません。

<a id="enchanting"></a>
## エンチャント

1. インベントリに金のリンゴを入れます。
2. エンチャントテーブルの上に立ち、スニークを続けます。
3. 初期設定では **3 秒**で完了し、**1,395 ポイントの経験値**と金のリンゴ 1 個を消費します。

エンチャントされた金のリンゴを 1 個獲得します。途中で中断すると進行状況はリセットされます。そのままスニークを続け、経験値が足りていれば次のリンゴも処理します。

1,395 ポイントは、レベル 0 から 30 になるために必要な経験値です。初期設定で消費するのは**経験値のポイント数**であり、一律 30 レベルではありません。追加のレベル消費もありません。処理中はパーティクルと音が発生します。

<div align="center">
  <img src="https://cdn.modrinth.com/data/cached_images/cb49ed8c48e3f7be089ad9151ed6678e87cd07f0.jpeg" alt="Enchanting Golden Apple" width="48%">
  <img src="https://cdn.modrinth.com/data/cached_images/c318b2bce838eb8d403943caad4f51cf51ebb43b.jpeg" alt="aste doing the thing" width="48%">
</div>

<a id="recovery"></a>
## 経験値の回収

エンチャントされた金のリンゴを以下の設備で加工し、完成品を取り出すと経験値を回収できます。

| 設備 | 初期設定の完成品 | 時間 | 回収経験値 |
| --- | --- | --- | --- |
| かまど | 金塊 | 30 秒 / 600 ティック | 1,395 |
| 燻製器 | リンゴ | 30 秒 / 600 ティック | 1,395 |
| 溶鉱炉 | 砕けた金のリンゴ | 10 秒 / 200 ティック | 395 |

秒数は通常の毎秒 20 ティックを基準としています。設備ごとに設定を変更できます。焚き火は、この MOD の経験値回収には使用しません。

<a id="item"></a>
## 砕けた金のリンゴ

MOD のアイテム ID は **`aste:shattered_golden_apple`** です。初期設定では溶鉱炉で作ります。下の画像は、完成品をこのアイテムに設定したかまどの画面です。

<div align="center">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/shattered-golden-apple-furnace.png" alt="Shattered Golden Apple">
</div>

| 特性 | 動作 |
| --- | --- |
| 食料 | 満腹度 4、隠し満腹度 9.6 を回復。満腹時も食べられます |
| 耐性 | 耐性 V から IV、III、II、I へと弱まり、各段階は 5 秒間 |
| その他の効果 | 発光と透明化がそれぞれ 5 秒間 |
| 体力回復 | 直接の体力回復、再生能力、衝撃吸収の効果はありません |
| 醸造 | 通常のきらめくスイカの薄切りの代わりに醸造へ使うことはできません |
| 見た目 | 斜体の名前とエンチャントの輝き。サーバーパック受け入れ時は専用テクスチャ |

データパックだけでは新しいアイテム ID を登録できないため、バニラのアイテムを基にしています。基になるアイテムとコンポーネント形式はリリースによって異なり、独立した `aste:` アイテムではありません。

<a id="settings"></a>
## 設定

OP は **`/aste settings`** を実行し、**Apple Enchant** を選択します。単独導入時は、このコマンドで直接設定メニューを開けます。

| ページ | 項目 | 初期設定・詳細 |
| --- | --- | --- |
| 1 | 金のリンゴのエンチャント | 有効 |
| 1 | 消費経験値 | 1,395 ポイント |
| 1 | 追加の消費レベル | 0 |
| 1 | エンチャント速度 | 標準：3 秒、速い：1 秒、遅い：6 秒 |
| 2 | 経験値の回収 | 3 種類とも有効。初期レシピは上表を参照 |
| 2 | 設備ごとの完成品 | 砕けた金のリンゴ、金のリンゴ、金塊、リンゴ、または任意のアイテム ID |
| 2 | 加工時間と回収経験値 | 設備ごとに数値を入力。時間の単位はティック |
| 2 の末尾 | データパックのアイテムを移行 | 手動操作。有効にするまで移行しません |

メニューはプレイヤーの言語設定に合わせて、英語、簡体字中国語、繁体字中国語、日本語で表示されます。

<a id="advancements"></a>
## 進捗

共通の**金のニンジンの進捗ツリー**に表示されます。

**Apple Enchant → リンゴに魔法を → 経験値を取り戻す**

プロジェクトの入口は MOD の紹介です。エンチャントの進捗は儀式の成功時に、経験値回収の進捗は Apple Enchant の回収レシピから完成品と経験値を受け取ったときに達成します。完成品が砕けた金のリンゴである必要はありません。

<a id="migration"></a>
## データパックのアイテムを移行

MOD 版へ切り替えたら、設定の末尾にある **Migrate datapack item（データパックのアイテムを移行）** を選びます。実行したプレイヤーの所持品だけでなく、ワールド全体で継続的に移行を有効にします。

- 認識された旧 Apple Enchant アイテムを `aste:shattered_golden_apple` に変換します。
- インベントリ、コンテナ、ドロップ、入れ子の収納を対象とします。オフラインプレイヤーや未読み込み領域の物品は、読み込み・アクセス時に変換します。ワールド全体を一度に読み込むことはありません。
- 個数、プレイヤーが付けた名前、無関係なカスタムデータは保持します。通常のアイテムは変換しません。
- データパック **1.0.0、1.0.1、1.0.2、1.1** のアイテム形式について、バニラのワールド更新後の移行を検証済みです。

これはアイテムを移行する機能です。26.3 向けの MOD JAR を古い Minecraft で動かす機能ではありません。

<a id="author"></a>
## 作者より

エンチャントされた金のリンゴを、サバイバルで積み重ねたものを使って再び手に入れられるようにしたいと考えました。経験値を代価にし、エンチャントテーブルを使うことで、慣れ親しんだバニラの仕組みにつながる形にしています。

経験値を回収する仕組みは、エンチャントされたリンゴの使い道にもう一つの選択肢を加えるものです。砕けた金のリンゴは、その力を使い果たした後の品です。元の回復効果ではなく、短時間で徐々に弱まる防御効果を与えます。

データパック版はシンプルに保ち、細かなカスタマイズは MOD 版で提供したいと考えています。食料の遊び方を広げたい場合は、私の [Food Balance](https://modrinth.com/datapack/food-balance) と [Mooshroom Energy](https://modrinth.com/datapack/energy) も合わせてご覧ください。

— aste

<a id="license"></a>
## ライセンスとリンク

**All Rights Reserved（すべての権利を留保）。** どの MOD パックにも自由に同梱でき、公式ダウンロードページの共有も可能です。個人利用のための改変は認めています。それ以外の再配布や、公開プロジェクトでのコード・素材の再利用には許可が必要です。

[公式サイト](https://www.aste2d.com) · [Modrinth](https://modrinth.com/datapack/apple-enchant) · [ソースコード・不具合報告](https://github.com/aste2d/apple-enchant) · [開発を支援](https://afdian.com/a/aste2d/plan)
