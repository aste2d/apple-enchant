<div align="center">

# Apple Enchant

*以适合生存的方式，让附魔金苹果重新成为可再生资源。*

[English](https://github.com/aste2d/apple-enchant/blob/main/README.md) · [简体中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_cn.md) · [繁體中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_tw.md) · [日本語](https://github.com/aste2d/apple-enchant/blob/main/README.ja_jp.md)

<a href="https://modrinth.com/datapack/apple-enchant"><img src="https://img.shields.io/badge/Download_on-Modrinth-00AF5C?style=for-the-badge&logo=modrinth&logoColor=white" alt="Download on Modrinth"></a>

</div>

## 目录

[版本与安装](#editions) · [金苹果附魔](#enchanting) · [经验回收](#recovery) · [破碎金苹果](#item) · [设置](#settings) · [进度](#advancements) · [物品迁移](#migration) · [作者的话](#author) · [许可与链接](#license)

Apple Enchant 让你用经验为金苹果附魔，也能通过加工附魔金苹果取回经验。下文数值以 **Minecraft 26.3 的 Fabric 模组 1.3.0** 为准。早期数据包的配方不同，请查看对应游戏版本的发布说明。

<a id="editions"></a>
## 版本与安装

| | 模组版 | 数据包版 |
| --- | --- | --- |
| 安装位置 | Fabric 独立服务器；26.3 需要 Fabric API 和 Java 25 | 将对应版本放入存档的 `datapacks` 文件夹 |
| 自定义设置 | OP 可使用游戏内设置 | 固定规则，不提供设置菜单 |
| 物品外观 | 通过可选的服务器资源包显示自定义 16×16 材质 | 带附魔光效的原版闪烁西瓜片 |
| 客户端要求 | 不需要安装客户端模组 | 不需要客户端模组或资源包 |

在 [Modrinth](https://modrinth.com/datapack/apple-enchant/versions) 下载匹配的版本。同一存档只使用其中一种版本。模组 JAR 放入服务器的 `mods` 文件夹后重启即可。旧版由 Modrinth 自动生成的模组包只是数据包封装，不包含新版 Fabric 模组的设置和资源包系统。

模组已包含资源包支持。接受服务器资源包时显示自定义苹果；拒绝时显示带附魔光效的闪烁西瓜片，物品功能相同。

<a id="enchanting"></a>
## 金苹果附魔

1. 在背包中放入金苹果。
2. 站在附魔台上，持续潜行。
3. 默认持续 **3 秒**后完成附魔，消耗 **1,395 点经验**和一颗金苹果。

获得的产物是一颗附魔金苹果。中途停止会重置本次进度；继续保持动作且经验充足时，会继续处理下一颗。

1,395 点经验相当于从 0 级升至 30 级所需的经验。默认扣除的是**经验点数**，并非固定扣除 30 个等级，也不额外收取等级费用。过程带有粒子与音效。

<div align="center">
  <img src="https://cdn.modrinth.com/data/cached_images/cb49ed8c48e3f7be089ad9151ed6678e87cd07f0.jpeg" alt="Enchanting Golden Apple" width="48%">
  <img src="https://cdn.modrinth.com/data/cached_images/c318b2bce838eb8d403943caad4f51cf51ebb43b.jpeg" alt="aste doing the thing" width="48%">
</div>

<a id="recovery"></a>
## 经验回收

将附魔金苹果放入以下加工设备，完成后取出产物，获得对应经验。

| 设备 | 默认产物 | 时长 | 返还经验点 |
| --- | --- | --- | --- |
| 熔炉 | 金粒 | 30 秒 / 600 刻 | 1,395 |
| 烟熏炉 | 苹果 | 30 秒 / 600 刻 | 1,395 |
| 高炉 | 破碎金苹果 | 10 秒 / 200 刻 | 395 |

秒数按每秒 20 游戏刻计算。三种设备可以分别设置。营火不是本模组的经验回收设备。

<a id="item"></a>
## 破碎金苹果

模组中的物品 ID 为 **`aste:shattered_golden_apple`**，默认由高炉产出。下图展示的是将产物配置为破碎金苹果后的熔炉界面。

<div align="center">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/shattered-golden-apple-furnace.png" alt="Shattered Golden Apple">
</div>

| 属性 | 行为 |
| --- | --- |
| 食物 | 恢复 4 点饥饿值、9.6 点饱和度；吃饱时也可食用 |
| 抗性提升 | 从抗性提升 V 开始，依次衰减为 IV、III、II、I，每阶段 5 秒 |
| 其他效果 | 发光与隐身，各持续 5 秒 |
| 治疗 | 不直接恢复生命值，不提供生命恢复或伤害吸收效果 |
| 酿造 | 不能代替普通闪烁西瓜片参与酿造 |
| 外观 | 斜体名称与附魔光效；接受服务器资源包后显示自定义材质 |

纯数据包不能注册新的物品 ID，因此使用原版物品承载特殊苹果。承载物品和组件格式随数据包版本变化，并不是真正注册的 `aste:` 物品。

<a id="settings"></a>
## 设置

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

<a id="advancements"></a>
## 进度

在共享的**金萝卜进度树**中查看：

**Apple Enchant → 为苹果附魔 → 取回经验**

项目入口介绍模组。成功完成一次附魔后解锁“为苹果附魔”；从 Apple Enchant 回收配方中取出产物并领取经验后解锁“取回经验”，产物不必是破碎金苹果。

<a id="migration"></a>
## 迁移数据包物品

切换至模组版后，在设置末尾点击 **Migrate datapack item（迁移数据包物品）**。这会为整个存档持续启用迁移，不限于点击者的背包。

- 识别到的旧版 Apple Enchant 物品会转换为 `aste:shattered_golden_apple`。
- 覆盖玩家背包、容器、掉落物和嵌套储物。离线玩家物品与未加载区域内的物品在载入或访问时转换，不会一次性强制加载整个世界。
- 保留数量、玩家改名和无关的自定义数据，不转换普通物品。
- 已验证数据包 **1.0.0、1.0.1、1.0.2 和 1.1** 的物品经原版存档升级后的迁移。

此功能迁移物品身份，不代表 26.3 的模组 JAR 可以运行于旧版 Minecraft。

<a id="author"></a>
## 作者的话

我希望附魔金苹果能重新成为可再生资源，同时让获取它需要付出生存中的积累。经验为附魔过程提供了代价，而附魔台让这个过程仍然贴近熟悉的原版机制。

取回经验则给玩家另一种使用附魔金苹果的选择。破碎金苹果是魔力消耗后的产物：它提供短暂、逐渐衰减的保护，而不保留原本的治疗效果。

我希望数据包版保持简单，把更多自定义选项留给模组版。如果想扩展食物玩法，也可以搭配我的 [Food Balance](https://modrinth.com/datapack/food-balance) 和 [Mooshroom Energy](https://modrinth.com/datapack/energy)。

—— aste

<a id="license"></a>
## 许可与链接

**All Rights Reserved（保留所有权利）。** 可以自由加入任何整合包，也可以分享官方下载页面。允许个人使用的修改；其他形式的再分发，或在公开项目中复用代码、素材，需获得许可。

[官网](https://www.aste2d.com) · [Modrinth](https://modrinth.com/datapack/apple-enchant) · [源码与问题反馈](https://github.com/aste2d/apple-enchant) · [支持开发](https://afdian.com/a/aste2d/plan)
