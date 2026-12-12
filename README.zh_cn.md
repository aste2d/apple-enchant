# Apple Enchant

[![Download on Modrinth](https://img.shields.io/badge/Download_on-Modrinth-00AF5C?style=for-the-badge&logo=modrinth&logoColor=white)](https://modrinth.com/datapack/apple-enchant) [![Join Discord](https://img.shields.io/badge/Join-Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/EDyrpjbCv4) [![Star on GitHub](https://img.shields.io/badge/Star_on-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/aste2d/apple-enchant) [![Support on Ko-fi](https://img.shields.io/badge/Support_on-Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/aste2d)

![附魔金苹果，取回经验](https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/apple-enchant-banner.png)

用经验为金苹果附魔，也可以加工附魔金苹果，把经验取回来。下面介绍默认玩法。

Read in other languages: [English](https://github.com/aste2d/apple-enchant/blob/main/README.md) · [繁體中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_tw.md) · [日本語](https://github.com/aste2d/apple-enchant/blob/main/README.ja_jp.md)

## 为金苹果附魔

1. 在背包里放一颗金苹果。
2. 站在附魔台上，按住潜行 **3 秒**。
3. 消耗 **1,395 点经验**，获得一颗附魔金苹果。

这些经验相当于从 0 级升到 30 级。中途停止需要重新开始；经验足够时，继续潜行就能接着附魔下一颗。

<div align="left">
  <img src="https://cdn.modrinth.com/data/cached_images/cb49ed8c48e3f7be089ad9151ed6678e87cd07f0.jpeg" alt="Enchanting Golden Apple" width="48%">
  <img src="https://cdn.modrinth.com/data/cached_images/c318b2bce838eb8d403943caad4f51cf51ebb43b.jpeg" alt="Golden apple enchanting on an enchanting table" width="48%">
</div>

---

## 取回经验

把附魔金苹果放进去加工，完成后**取出产物**，就能领回经验。

| 使用设备 | 获得物品 | 等待时间 | 取回经验 |
| --- | --- | --- | --- |
| 熔炉 | 金粒 | 600 秒 | 1,395 点 |
| 烟熏炉 | 苹果 | 600 秒 | 1,395 点 |
| 高炉 | 破碎金苹果 | 200 秒 | 395 点 |

<div align="left">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-furnace.png" alt="熔炉" width="620">
</div>

<div align="left">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-smoker.png" alt="烟熏炉" width="620">
</div>

<div align="left">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-blast-furnace.png" alt="高炉" width="620">
</div>

### 破碎金苹果

高炉产出的破碎金苹果提供短暂的防御效果。

- 吃下后获得**逐渐减弱的抗性提升，持续 25 秒**。
- 同时获得 **5 秒发光和隐身**。
- 恢复 **2 格饥饿值**，吃饱时也能食用，但不会恢复生命值。

## 进度

在金萝卜进度页面里找到 Apple Enchant。

**Apple Enchant → 为苹果附魔 → 取回经验**

成功为一颗金苹果附魔，解锁“为苹果附魔”。加工附魔金苹果后取出产物并领回经验，解锁“取回经验”，不要求产物一定是破碎金苹果。

---

## 设计初衷

我希望附魔金苹果能重新成为可再生资源，同时让获取它需要付出生存中的积累。经验为附魔过程提供了代价，而附魔台让这个过程仍然贴近熟悉的原版机制。

取回经验则给玩家另一种使用附魔金苹果的选择。破碎金苹果是魔力消耗后的产物：它提供短暂、逐渐衰减的保护，而不保留原本的治疗效果。

---

<details>
<summary>安装、设置与技术说明</summary>

以下技术说明介绍 1.3.x 的玩法。**1.3.3** 新增 **Minecraft 1.20.1** 的完整 Fabric / Quilt 和 Forge 模组；**1.3.2** 为 **1.20.5–1.21.3** 提供完整模组和固定玩法数据包。上方介绍的是当前默认玩法，服务器管理员可以在模组版中调整。

### Minecraft 兼容范围

| 版本类型 | 支持的正式版 |
| --- | --- |
| 完整 Fabric / Quilt 模组 | 1.20.1, 1.20.5–1.21.11、26.1 / 26.1.1 / 26.1.2、26.2、26.3 |
| 完整 NeoForge 模组 | 1.20.5–1.21.11、26.1 / 26.1.1 / 26.1.2、26.2、26.3 |
| Fabric 模组和独立数据包 | 26.4 |
| 完整 Forge 模组 | 同 Fabric / Quilt，但不含 1.20.5 和 1.21.2（Forge 官方未发布对应版本） |
| 独立数据包 | 1.20.5–1.21.11、26.1 / 26.1.1 / 26.1.2、26.2、26.3 |

请选择标注了对应 Minecraft 版本的文件。仅 **1.20.5–1.21.1 数据包版**的破碎金苹果保留附魔闪烁西瓜片外观，且仍可用于酿造；完整模组版在这些旧版本上也会禁止此用途。[兼容测试记录](https://github.com/aste2d/apple-enchant/blob/main/docs/COMPATIBILITY.md)。

### 版本与安装

| | 模组版 | 数据包版 |
| --- | --- | --- |
| 安装位置 | Fabric、Quilt、Forge 或 NeoForge 独立服务器；Fabric / Quilt 需 Fabric API。1.20.1 使用 Java 17，1.20.5–1.21.x 使用 Java 21，26.x 使用 Java 25 | 将对应版本放入存档的 `datapacks` 文件夹 |
| 自定义设置 | OP 可使用游戏内设置 | 固定规则，不提供设置菜单 |
| 物品外观 | 通过可选的服务器资源包显示自定义 16×16 材质 | 带附魔光效的原版闪烁西瓜片 |
| 客户端要求 | 不需要安装客户端模组 | 不需要客户端模组或资源包 |

从 [Modrinth](https://modrinth.com/datapack/apple-enchant/versions) 或 [GitHub Releases](https://github.com/aste2d/apple-enchant/releases) 下载。同一存档只使用其中一种版本。模组 JAR 放入服务器的 `mods` 文件夹后重启即可。Forge / NeoForge 1.3.1 及后续版本是包含完整设置、自定义材质和物品迁移的原生模组；旧的 1.3.0 文件是固定玩法的数据包封装。Minecraft 1.20.1 仅提供完整模组，不提供数据包。

模组已包含资源包支持。接受服务器资源包时显示自定义苹果；拒绝时显示带附魔光效的闪烁西瓜片，物品功能相同。

### 设置

OP 输入 **`/aste settings`**，点击 **Apple Enchant**。单独安装本模组时，该命令直接打开它的设置菜单。

| 页面 | 设置 | 默认值 / 说明 |
| --- | --- | --- |
| 第一页 | 金苹果附魔 | 启用 |
| 第一页 | 消耗经验点 | 1,395 |
| 第一页 | 额外消耗等级 | 0 |
| 第一页 | 附魔速度 | 标准：3 秒；快速：1 秒；慢速：6 秒 |
| 第二页 | 经验回收 | 三种设备均启用；默认配方见上表 |
| 第二页 | 各设备产物 | 可选破碎金苹果、金苹果、金粒、苹果或自定义物品 ID |
| 第二页 | 加工时长与返还经验 | 各设备单独输入数值；时长单位为游戏刻 |
| 第二页末尾 | 迁移数据包物品 | 手动操作，默认尚未启用迁移 |

菜单支持英文、简体中文、繁体中文和日文，跟随玩家的语言设置。

上方时间按每秒 20 游戏刻计算：熔炉与烟熏炉为 12,000 刻，高炉为 4,000 刻。营火不提供本模组的经验回收。

### 物品详细数据

模组中的物品 ID 为 **`aste:shattered_golden_apple`**，默认由高炉产出。

| 属性 | 行为 |
| --- | --- |
| 食物 | 恢复 4 点饥饿值、9.6 点饱和度；吃饱时也可食用 |
| 抗性提升 | 从抗性提升 V 开始，依次衰减为 IV、III、II、I，每阶段 5 秒 |
| 其他效果 | 发光与隐身，各持续 5 秒 |
| 治疗 | 不直接恢复生命值，不提供生命恢复或伤害吸收效果 |
| 酿造 | 不能代替普通闪烁西瓜片参与酿造 |
| 外观 | 斜体名称与附魔光效；接受服务器资源包后显示自定义材质 |

纯数据包不能注册新的物品 ID，因此使用原版物品承载特殊苹果。承载物品和组件格式随数据包版本变化，并不是真正注册的 `aste:` 物品。

### 迁移数据包物品

切换至模组版后，在设置末尾点击 **Migrate datapack item（迁移数据包物品）**。这会为整个存档持续启用迁移，不限于点击者的背包。

- 识别到的旧版 Apple Enchant 物品会转换为 `aste:shattered_golden_apple`。
- 覆盖玩家背包、容器、掉落物和嵌套储物。离线玩家物品与未加载区域内的物品在载入或访问时转换，不会一次性强制加载整个世界。
- 保留数量、玩家改名和无关的自定义数据，不转换普通物品。
- 已验证数据包 **1.0.0、1.0.1、1.0.2 和 1.1** 的物品经原版存档升级后的迁移。

此功能迁移物品身份，不代表 26.3 的模组 JAR 可以运行于旧版 Minecraft。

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
