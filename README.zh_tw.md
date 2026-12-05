<div align="center">

# Apple Enchant

*以適合生存的方式，讓附魔金蘋果重新成為可再生資源。*

[English](https://github.com/aste2d/apple-enchant/blob/main/README.md) · [简体中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_cn.md) · [繁體中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_tw.md) · [日本語](https://github.com/aste2d/apple-enchant/blob/main/README.ja_jp.md)

<a href="https://modrinth.com/datapack/apple-enchant"><img src="https://img.shields.io/badge/Download_on-Modrinth-00AF5C?style=for-the-badge&logo=modrinth&logoColor=white" alt="Download on Modrinth"></a>

</div>

## 目錄

[版本與安裝](#editions) · [金蘋果附魔](#enchanting) · [經驗回收](#recovery) · [破碎金蘋果](#item) · [設定](#settings) · [進度](#advancements) · [物品遷移](#migration) · [作者的話](#author) · [授權與連結](#license)

Apple Enchant 讓你用經驗為金蘋果附魔，也能透過加工附魔金蘋果取回經驗。下文數值以 **Minecraft 26.3 的 Fabric 模組 1.3.0** 為準。早期資料包的配方不同，請查看對應遊戲版本的發布說明。

<a id="editions"></a>
## 版本與安裝

| | 模組版 | 資料包版 |
| --- | --- | --- |
| 安裝位置 | Fabric 獨立伺服器；26.3 需要 Fabric API 和 Java 25 | 將對應版本放入存檔的 `datapacks` 資料夾 |
| 自訂設定 | OP 可使用遊戲內設定 | 固定規則，不提供設定選單 |
| 物品外觀 | 透過可選的伺服器資源包顯示自訂 16×16 材質 | 帶附魔光效的原版鑲金西瓜片 |
| 用戶端需求 | 不需要安裝用戶端模組 | 不需要用戶端模組或資源包 |

在 [Modrinth](https://modrinth.com/datapack/apple-enchant/versions) 下載相符的版本。同一存檔只使用其中一種版本。模組 JAR 放入伺服器的 `mods` 資料夾後重新啟動即可。舊版由 Modrinth 自動產生的模組包只是資料包封裝，不包含新版 Fabric 模組的設定和資源包系統。

模組已包含資源包支援。接受伺服器資源包時顯示自訂蘋果；拒絕時顯示帶附魔光效的鑲金西瓜片，物品功能相同。

<a id="enchanting"></a>
## 金蘋果附魔

1. 在背包中放入金蘋果。
2. 站在附魔台上，持續潛行。
3. 預設持續 **3 秒**後完成附魔，消耗 **1,395 點經驗**和一顆金蘋果。

獲得的產物是一顆附魔金蘋果。中途停止會重設本次進度；繼續保持動作且經驗充足時，會繼續處理下一顆。

1,395 點經驗相當於從 0 級升至 30 級所需的經驗。預設扣除的是**經驗點數**，並非固定扣除 30 個等級，也不額外收取等級費用。過程帶有粒子與音效。

<div align="center">
  <img src="https://cdn.modrinth.com/data/cached_images/cb49ed8c48e3f7be089ad9151ed6678e87cd07f0.jpeg" alt="Enchanting Golden Apple" width="48%">
  <img src="https://cdn.modrinth.com/data/cached_images/c318b2bce838eb8d403943caad4f51cf51ebb43b.jpeg" alt="aste doing the thing" width="48%">
</div>

<a id="recovery"></a>
## 經驗回收

將附魔金蘋果放入以下加工設備，完成後取出產物，獲得對應經驗。

| 設備 | 預設產物 | 時長 | 返還經驗點 |
| --- | --- | --- | --- |
| 熔爐 | 金粒 | 30 秒 / 600 刻 | 1,395 |
| 煙燻爐 | 蘋果 | 30 秒 / 600 刻 | 1,395 |
| 高爐 | 破碎金蘋果 | 10 秒 / 200 刻 | 395 |

秒數按每秒 20 遊戲刻計算。三種設備可以分別設定。營火不是本模組的經驗回收設備。

<a id="item"></a>
## 破碎金蘋果

模組中的物品 ID 為 **`aste:shattered_golden_apple`**，預設由高爐產出。下圖展示的是將產物設定為破碎金蘋果後的熔爐介面。

<div align="center">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/shattered-golden-apple-furnace.png" alt="Shattered Golden Apple">
</div>

| 屬性 | 行為 |
| --- | --- |
| 食物 | 恢復 4 點飢餓值、9.6 點飽和度；吃飽時也可食用 |
| 抗性 | 從抗性 V 開始，依次衰減為 IV、III、II、I，每階段 5 秒 |
| 其他效果 | 發光與隱形，各持續 5 秒 |
| 治療 | 不直接恢復生命值，不提供回復或吸收效果 |
| 釀造 | 不能代替普通鑲金西瓜片參與釀造 |
| 外觀 | 斜體名稱與附魔光效；接受伺服器資源包後顯示自訂材質 |

純資料包不能註冊新的物品 ID，因此使用原版物品承載特殊蘋果。承載物品和元件格式隨資料包版本變化，並不是真正註冊的 `aste:` 物品。

<a id="settings"></a>
## 設定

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

<a id="advancements"></a>
## 進度

在共用的**金胡蘿蔔進度樹**中查看：

**Apple Enchant → 為蘋果附魔 → 取回經驗**

專案入口介紹模組。成功完成一次附魔後解鎖「為蘋果附魔」；從 Apple Enchant 回收配方中取出產物並領取經驗後解鎖「取回經驗」，產物不必是破碎金蘋果。

<a id="migration"></a>
## 遷移資料包物品

切換至模組版後，在設定末尾點選 **Migrate datapack item（遷移資料包物品）**。這會為整個存檔持續啟用遷移，不限於點選者的背包。

- 識別到的舊版 Apple Enchant 物品會轉換為 `aste:shattered_golden_apple`。
- 涵蓋玩家背包、容器、掉落物和巢狀儲物。離線玩家物品與未載入區域內的物品在載入或存取時轉換，不會一次強制載入整個世界。
- 保留數量、玩家改名和無關的自訂資料，不轉換普通物品。
- 已驗證資料包 **1.0.0、1.0.1、1.0.2 和 1.1** 的物品經原版存檔升級後的遷移。

此功能遷移物品身分，不代表 26.3 的模組 JAR 可以執行於舊版 Minecraft。

<a id="author"></a>
## 作者的話

我希望附魔金蘋果能重新成為可再生資源，同時讓取得它需要付出生存中的積累。經驗為附魔過程提供了代價，而附魔台讓這個過程仍然貼近熟悉的原版機制。

取回經驗則給玩家另一種使用附魔金蘋果的選擇。破碎金蘋果是魔力消耗後的產物：它提供短暫、逐漸衰減的保護，而不保留原本的治療效果。

我希望資料包版保持簡單，把更多自訂選項留給模組版。如果想擴充食物玩法，也可以搭配我的 [Food Balance](https://modrinth.com/datapack/food-balance) 和 [Mooshroom Energy](https://modrinth.com/datapack/energy)。

—— aste

<a id="license"></a>
## 授權與連結

**All Rights Reserved（保留所有權利）。** 可以自由加入任何整合包，也可以分享官方下載頁面。允許個人使用的修改；其他形式的再散布，或在公開專案中重用程式碼、素材，需取得許可。

[官網](https://www.aste2d.com) · [Modrinth](https://modrinth.com/datapack/apple-enchant) · [原始碼與問題回報](https://github.com/aste2d/apple-enchant) · [支持開發](https://afdian.com/a/aste2d/plan)
