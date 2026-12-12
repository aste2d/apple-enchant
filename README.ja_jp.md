# Apple Enchant

[![Download on Modrinth](https://img.shields.io/badge/Download_on-Modrinth-00AF5C?style=for-the-badge&logo=modrinth&logoColor=white)](https://modrinth.com/datapack/apple-enchant) [![Join Discord](https://img.shields.io/badge/Join-Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/EDyrpjbCv4) [![Star on GitHub](https://img.shields.io/badge/Star_on-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/aste2d/apple-enchant) [![Support on Ko-fi](https://img.shields.io/badge/Support_on-Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/aste2d)

![金のリンゴをエンチャントして、経験値を取り戻す](https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/apple-enchant-banner.png)

経験値を使って金のリンゴをエンチャントしたり、加工して経験値を取り戻したりできます。初期設定での遊び方を紹介します。

Read in other languages: [English](https://github.com/aste2d/apple-enchant/blob/main/README.md) · [简体中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_cn.md) · [繁體中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_tw.md)

## 金のリンゴをエンチャントする

1. インベントリに金のリンゴを入れます。
2. エンチャントテーブルの上で **3 秒間**スニークを続けます。
3. **1,395 ポイントの経験値**を使い、エンチャントされた金のリンゴを手に入れます。

これはレベル 0 から 30 になるまでの経験値です。途中でやめると最初からやり直しになります。経験値が足りていれば、そのまま次のリンゴもエンチャントできます。

<div align="left">
  <img src="https://cdn.modrinth.com/data/cached_images/cb49ed8c48e3f7be089ad9151ed6678e87cd07f0.jpeg" alt="Enchanting Golden Apple" width="48%">
  <img src="https://cdn.modrinth.com/data/cached_images/c318b2bce838eb8d403943caad4f51cf51ebb43b.jpeg" alt="Golden apple enchanting on an enchanting table" width="48%">
</div>

---

## 経験値を取り戻す

エンチャントされた金のリンゴを焼き、**完成品を取り出す**と経験値を受け取れます。

| 使う設備 | 手に入るもの | 時間 | 回収できる経験値 |
| --- | --- | --- | --- |
| かまど | 金塊 | 600 秒 | 1,395 |
| 燻製器 | リンゴ | 600 秒 | 1,395 |
| 溶鉱炉 | 砕けた金のリンゴ | 200 秒 | 395 |

<div align="left">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-furnace.png" alt="かまど" width="620">
</div>

<div align="left">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-smoker.png" alt="燻製器" width="620">
</div>

<div align="left">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-blast-furnace.png" alt="溶鉱炉" width="620">
</div>

### 砕けた金のリンゴ

溶鉱炉で作る砕けた金のリンゴは、一時的な防御効果を与えます。

- 食べると**徐々に弱まる耐性が 25 秒間**続きます。
- **発光と透明化も 5 秒間**付与されます。
- **満腹度アイコン 2 個分**を回復し、満腹でも食べられます。ただし体力は回復しません。

## 進捗

金のニンジンの進捗タブで Apple Enchant を探してください。

**Apple Enchant → リンゴに魔法を → 経験値を取り戻す**

金のリンゴのエンチャントに成功すると「リンゴに魔法を」を達成します。加工後の完成品と経験値を受け取ると「経験値を取り戻す」を達成します。完成品の種類は問いません。

---

## 制作のきっかけ

エンチャントされた金のリンゴを、サバイバルで積み重ねたものを使って再び手に入れられるようにしたいと考えました。経験値を代価にし、エンチャントテーブルを使うことで、慣れ親しんだバニラの仕組みにつながる形にしています。

経験値を回収する仕組みは、エンチャントされたリンゴの使い道にもう一つの選択肢を加えるものです。砕けた金のリンゴは、その力を使い果たした後の品です。元の回復効果ではなく、短時間で徐々に弱まる防御効果を与えます。

---

<details>
<summary>導入・設定・技術情報</summary>

以下は 1.3.x の技術情報です。**1.3.3** では **Minecraft 1.20.1** 向けの完全版 Fabric / Quilt・Forge MOD を追加しました。**1.3.2** は **1.20.5–1.21.3** の完全版 MOD と固定ルールのデータパックに対応します。上記は現在の初期設定での遊び方です。MOD 版ではサーバー管理者が設定を変更できます。

### 対応する Minecraft バージョン

| エディション | 対応する正式リリース |
| --- | --- |
| 完全版 Fabric / Quilt MOD | 1.20.1, 1.20.5–1.21.11、26.1 / 26.1.1 / 26.1.2、26.2、26.3 |
| 完全版 NeoForge MOD | 1.20.5–1.21.11、26.1 / 26.1.1 / 26.1.2、26.2、26.3 |
| Fabric MOD と単独データパック | 26.4 |
| 完全版 Forge MOD | Fabric / Quilt と同じ。ただし 1.20.5 と 1.21.2 は公式 Forge がないため対象外 |
| 単独データパック | 1.20.5–1.21.11、26.1 / 26.1.1 / 26.1.2、26.2、26.3 |

使用する Minecraft バージョンが表示されたファイルを選んでください。**1.20.5–1.21.1 のデータパック版のみ**、特別なリンゴはエンチャントされたきらめくスイカの薄切りの見た目を保ち、醸造にも使えます。完全版 MOD では、これらの旧バージョンでも醸造への使用を防ぎます。[互換性テストの記録](https://github.com/aste2d/apple-enchant/blob/main/docs/COMPATIBILITY.md)。

### エディションと導入

| | MOD 版 | データパック版 |
| --- | --- | --- |
| 導入先 | Fabric、Quilt、Forge、NeoForge の専用サーバー。Fabric / Quilt は Fabric API も必要です。1.20.1 は Java 17、1.20.5–1.21.x は Java 21、26.x は Java 25 | 対応するリリースをワールドの `datapacks` フォルダーに配置 |
| 設定 | OP 向けのゲーム内設定 | 固定のルール。設定メニューなし |
| アイテムの見た目 | 任意のサーバーリソースパックで専用の 16×16 テクスチャを表示 | エンチャントの輝きが付いたバニラのきらめくスイカの薄切り |
| クライアント側の導入 | MOD は不要 | MOD・リソースパックともに不要 |

[Modrinth](https://modrinth.com/datapack/apple-enchant/versions) または [GitHub Releases](https://github.com/aste2d/apple-enchant/releases) からダウンロードしてください。同じワールドでは、いずれか一方のエディションを使用します。MOD の JAR をサーバーの `mods` フォルダーに入れて再起動してください。Forge / NeoForge の 1.3.1 以降は設定・専用テクスチャ・アイテム移行に対応したネイティブ MOD です。旧 1.3.0 は固定ルールのデータパックを包んだものです。Minecraft 1.20.1 は完全版 MOD のみで、データパック版は提供していません。

MOD にはリソースパック機能を同梱しています。パックを受け入れると専用のリンゴが表示され、拒否するとエンチャントの輝きが付いたきらめくスイカの薄切りになります。機能は変わりません。

### 設定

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

上記の時間は毎秒 20 ティックを基準としています。かまど・燻製器は 12,000 ティック、溶鉱炉は 4,000 ティックです。焚き火では、この MOD の経験値を回収できません。

### アイテムの詳細

MOD のアイテム ID は **`aste:shattered_golden_apple`** です。初期設定では溶鉱炉で作ります。

| 特性 | 動作 |
| --- | --- |
| 食料 | 満腹度 4、隠し満腹度 9.6 を回復。満腹時も食べられます |
| 耐性 | 耐性 V から IV、III、II、I へと弱まり、各段階は 5 秒間 |
| その他の効果 | 発光と透明化がそれぞれ 5 秒間 |
| 体力回復 | 直接の体力回復、再生能力、衝撃吸収の効果はありません |
| 醸造 | 通常のきらめくスイカの薄切りの代わりに醸造へ使うことはできません |
| 見た目 | 斜体の名前とエンチャントの輝き。サーバーパック受け入れ時は専用テクスチャ |

データパックだけでは新しいアイテム ID を登録できないため、バニラのアイテムを基にしています。基になるアイテムとコンポーネント形式はリリースによって異なり、独立した `aste:` アイテムではありません。

### データパックのアイテムを移行

MOD 版へ切り替えたら、設定の末尾にある **Migrate datapack item（データパックのアイテムを移行）** を選びます。実行したプレイヤーの所持品だけでなく、ワールド全体で継続的に移行を有効にします。

- 認識された旧 Apple Enchant アイテムを `aste:shattered_golden_apple` に変換します。
- インベントリ、コンテナ、ドロップ、入れ子の収納を対象とします。オフラインプレイヤーや未読み込み領域の物品は、読み込み・アクセス時に変換します。ワールド全体を一度に読み込むことはありません。
- 個数、プレイヤーが付けた名前、無関係なカスタムデータは保持します。通常のアイテムは変換しません。
- データパック **1.0.0、1.0.1、1.0.2、1.1** のアイテム形式について、バニラのワールド更新後の移行を検証済みです。

これはアイテムを移行する機能です。26.3 向けの MOD JAR を古い Minecraft で動かす機能ではありません。

</details>

---

## License

**All Rights Reserved**

✅ **You are free to:**

- Add this mod or datapack to your modpacks (provided with the **[Modrinth download link](https://modrinth.com/datapack/apple-enchant)**).
- Share the official [Modrinth page](https://modrinth.com/datapack/apple-enchant) with others.
- Modify the code strictly for **personal use**.

❌ **Without explicit permission, you CANNOT:**

- Reupload this mod or datapack or its files anywhere else.
- Use the code, assets, or mechanics in other public projects.
