# Apple Enchant

[![Download on Modrinth](https://img.shields.io/badge/Download_on-Modrinth-00AF5C?style=for-the-badge&logo=modrinth&logoColor=white)](https://modrinth.com/datapack/apple-enchant) [![Join Discord](https://img.shields.io/badge/Join-Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/EDyrpjbCv4) [![Star on GitHub](https://img.shields.io/badge/Star_on-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/aste2d/apple-enchant) [![Support on Ko-fi](https://img.shields.io/badge/Support_on-Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/aste2d)

![附魔金蘋果，取回經驗](https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/apple-enchant-banner.png)

用經驗為金蘋果附魔，也可以加工附魔金蘋果，把經驗取回來。下面介紹預設玩法。

Read in other languages: [English](https://github.com/aste2d/apple-enchant/blob/main/README.md) · [简体中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_cn.md) · [日本語](https://github.com/aste2d/apple-enchant/blob/main/README.ja_jp.md)

## 為金蘋果附魔

1. 在背包裡放一顆金蘋果。
2. 站在附魔台上，按住潛行 **3 秒**。
3. 消耗 **1,395 點經驗**，獲得一顆附魔金蘋果。

這些經驗相當於從 0 級升到 30 級。中途停止需要重新開始；經驗足夠時，繼續潛行就能接著附魔下一顆。

<div align="left">
  <img src="https://cdn.modrinth.com/data/cached_images/cb49ed8c48e3f7be089ad9151ed6678e87cd07f0.jpeg" alt="Enchanting Golden Apple" width="48%">
  <img src="https://cdn.modrinth.com/data/cached_images/c318b2bce838eb8d403943caad4f51cf51ebb43b.jpeg" alt="Golden apple enchanting on an enchanting table" width="48%">
</div>

---

## 取回經驗

把附魔金蘋果放進去加工，完成後**取出產物**，就能領回經驗。

| 使用設備 | 獲得物品 | 等待時間 | 取回經驗 |
| --- | --- | --- | --- |
| 熔爐 | 金粒 | 600 秒 | 1,395 點 |
| 煙燻爐 | 蘋果 | 600 秒 | 1,395 點 |
| 高爐 | 破碎金蘋果 | 200 秒 | 395 點 |

<div align="left">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-furnace.png" alt="熔爐" width="620">
</div>

<div align="left">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-smoker.png" alt="煙燻爐" width="620">
</div>

<div align="left">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-blast-furnace.png" alt="高爐" width="620">
</div>

### 破碎金蘋果

高爐產出的破碎金蘋果提供短暫的防禦效果。

- 吃下後獲得**逐漸減弱的抗性，持續 25 秒**。
- 同時獲得 **5 秒發光和隱形**。
- 恢復 **2 格飢餓值**，吃飽時也能食用，但不會恢復生命值。

## 進度

在金胡蘿蔔進度頁面裡找到 Apple Enchant。

**Apple Enchant → 為蘋果附魔 → 取回經驗**

成功為一顆金蘋果附魔，解鎖「為蘋果附魔」。加工附魔金蘋果後取出產物並領回經驗，解鎖「取回經驗」，不要求產物一定是破碎金蘋果。

---

## 設計初衷

我希望附魔金蘋果能重新成為可再生資源，同時讓取得它需要付出生存中的積累。經驗為附魔過程提供了代價，而附魔台讓這個過程仍然貼近熟悉的原版機制。

取回經驗則給玩家另一種使用附魔金蘋果的選擇。破碎金蘋果是魔力消耗後的產物：它提供短暫、逐漸衰減的保護，而不保留原本的治療效果。

---

<details>
<summary>安裝、設定與技術說明</summary>

以下技術說明介紹 1.3.x 的玩法。**1.3.3** 新增 **Minecraft 1.20.1** 的完整 Fabric / Quilt 和 Forge 模組；**1.3.2** 為 **1.20.5–1.21.3** 提供完整模組和固定玩法資料包。上方介紹的是目前預設玩法，伺服器管理員可以在模組版中調整。

### Minecraft 相容範圍

| 版本類型 | 支援的正式版 |
| --- | --- |
| 完整 Fabric / Quilt 模組 | 1.20.1, 1.20.5–1.21.11、26.1 / 26.1.1 / 26.1.2、26.2、26.3 |
| 完整 NeoForge 模組 | 1.20.5–1.21.11、26.1 / 26.1.1 / 26.1.2、26.2、26.3 |
| Fabric 模組和獨立資料包 | 26.4 |
| 完整 Forge 模組 | 同 Fabric / Quilt，但不含 1.20.5 和 1.21.2（Forge 官方未發布對應版本） |
| 獨立資料包 | 1.20.5–1.21.11、26.1 / 26.1.1 / 26.1.2、26.2、26.3 |

請選擇標註對應 Minecraft 版本的檔案。僅 **1.20.5–1.21.1 資料包版**的破碎金蘋果保留附魔鑲金西瓜片外觀，且仍可用於釀造；完整模組版在這些舊版本上也會禁止此用途。[相容測試紀錄](https://github.com/aste2d/apple-enchant/blob/main/docs/COMPATIBILITY.md)。

### 版本與安裝

| | 模組版 | 資料包版 |
| --- | --- | --- |
| 安裝位置 | Fabric、Quilt、Forge 或 NeoForge 獨立伺服器；Fabric / Quilt 需要 Fabric API。1.20.1 使用 Java 17，1.20.5–1.21.x 使用 Java 21，26.x 使用 Java 25 | 將對應版本放入存檔的 `datapacks` 資料夾 |
| 自訂設定 | OP 可使用遊戲內設定 | 固定規則，不提供設定選單 |
| 物品外觀 | 透過可選的伺服器資源包顯示自訂 16×16 材質 | 帶附魔光效的原版鑲金西瓜片 |
| 用戶端需求 | 不需要安裝用戶端模組 | 不需要用戶端模組或資源包 |

從 [Modrinth](https://modrinth.com/datapack/apple-enchant/versions) 或 [GitHub Releases](https://github.com/aste2d/apple-enchant/releases) 下載。同一存檔只使用其中一種版本。模組 JAR 放入伺服器的 `mods` 資料夾後重新啟動即可。Forge / NeoForge 1.3.1 及後續版本是包含完整設定、自訂材質和物品移轉的原生模組；舊的 1.3.0 檔案是固定玩法的資料包封裝。Minecraft 1.20.1 僅提供完整模組，不提供資料包。

模組已包含資源包支援。接受伺服器資源包時顯示自訂蘋果；拒絕時顯示帶附魔光效的鑲金西瓜片，物品功能相同。

### 設定

OP 輸入 **`/aste settings`**，點選 **Apple Enchant**。單獨安裝本模組時，該指令直接開啟它的設定選單。

| 頁面 | 設定 | 預設值 / 說明 |
| --- | --- | --- |
| 第一頁 | 金蘋果附魔 | 啟用 |
| 第一頁 | 消耗經驗點 | 1,395 |
| 第一頁 | 額外消耗等級 | 0 |
| 第一頁 | 附魔速度 | 標準：3 秒；快速：1 秒；慢速：6 秒 |
| 第二頁 | 經驗回收 | 三種設備均啟用；預設配方見上表 |
| 第二頁 | 各設備產物 | 可選破碎金蘋果、金蘋果、金粒、蘋果或自訂物品 ID |
| 第二頁 | 加工時長與返還經驗 | 各設備分別輸入數值；時長單位為遊戲刻 |
| 第二頁末尾 | 遷移資料包物品 | 手動操作，預設尚未啟用遷移 |

選單支援英文、簡體中文、繁體中文和日文，跟隨玩家的語言設定。

上方時間按每秒 20 遊戲刻計算：熔爐與煙燻爐為 12,000 刻，高爐為 4,000 刻。營火不提供本模組的經驗回收。

### 物品詳細資料

模組中的物品 ID 為 **`aste:shattered_golden_apple`**，預設由高爐產出。

| 屬性 | 行為 |
| --- | --- |
| 食物 | 恢復 4 點飢餓值、9.6 點飽和度；吃飽時也可食用 |
| 抗性 | 從抗性 V 開始，依次衰減為 IV、III、II、I，每階段 5 秒 |
| 其他效果 | 發光與隱形，各持續 5 秒 |
| 治療 | 不直接恢復生命值，不提供回復或吸收效果 |
| 釀造 | 不能代替普通鑲金西瓜片參與釀造 |
| 外觀 | 斜體名稱與附魔光效；接受伺服器資源包後顯示自訂材質 |

純資料包不能註冊新的物品 ID，因此使用原版物品承載特殊蘋果。承載物品和元件格式隨資料包版本變化，並不是真正註冊的 `aste:` 物品。

### 遷移資料包物品

切換至模組版後，在設定末尾點選 **Migrate datapack item（遷移資料包物品）**。這會為整個存檔持續啟用遷移，不限於點選者的背包。

- 識別到的舊版 Apple Enchant 物品會轉換為 `aste:shattered_golden_apple`。
- 涵蓋玩家背包、容器、掉落物和巢狀儲物。離線玩家物品與未載入區域內的物品在載入或存取時轉換，不會一次強制載入整個世界。
- 保留數量、玩家改名和無關的自訂資料，不轉換普通物品。
- 已驗證資料包 **1.0.0、1.0.1、1.0.2 和 1.1** 的物品經原版存檔升級後的遷移。

此功能遷移物品身分，不代表 26.3 的模組 JAR 可以執行於舊版 Minecraft。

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
