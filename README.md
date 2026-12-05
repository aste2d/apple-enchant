<div align="center">

# Apple Enchant

*Reintroduces Enchanted Golden Apples through a balanced, survival-friendly mechanic.*

[English](https://github.com/aste2d/apple-enchant/blob/main/README.md) · [简体中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_cn.md) · [繁體中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_tw.md) · [日本語](https://github.com/aste2d/apple-enchant/blob/main/README.ja_jp.md)

<a href="https://modrinth.com/datapack/apple-enchant"><img src="https://img.shields.io/badge/Download_on-Modrinth-00AF5C?style=for-the-badge&logo=modrinth&logoColor=white" alt="Download on Modrinth"></a>

</div>

## Contents

[Editions and installation](#editions) · [Enchanting](#enchanting) · [Experience recovery](#recovery) · [Shattered Golden Apple](#item) · [Settings](#settings) · [Advancements](#advancements) · [Migration](#migration) · [Author’s note](#author) · [License and links](#license)

Apple Enchant lets you turn experience into enchanted golden apples, then recover experience by processing them. The gameplay values below describe **Fabric mod 1.3.0 for Minecraft 26.3**. Earlier datapack releases have different recipes; consult the release for your Minecraft version.

<a id="editions"></a>
## Editions and installation

| | Mod edition | Datapack edition |
| --- | --- | --- |
| Installation | Dedicated Fabric server; requires Fabric API and Java 25 for 26.3 | Install the matching release in the world's `datapacks` folder |
| Configuration | In-game settings for OPs | Fixed rules; no settings menu |
| Item appearance | Custom 16×16 texture through an optional server resource pack | Enchanted vanilla glistering melon appearance |
| Client requirements | No client mod required | No client mod or resource pack required |

Download from [Modrinth](https://modrinth.com/datapack/apple-enchant/versions). Use one edition at a time. Put the mod JAR in the server's `mods` folder and restart. Older Modrinth-generated mod packages wrap the datapack; they do not contain the newer Fabric settings or resource-pack system.

The mod includes resource-pack support. Players who accept the pack see the custom apple; players who decline it see an enchanted glistering melon slice. Its gameplay remains the same.

<a id="enchanting"></a>
## Enchanting

1. Keep a golden apple in your inventory.
2. Stand on an enchanting table and sneak continuously.
3. With the default settings, the ritual completes after **3 seconds** and consumes **1,395 XP points** and one golden apple.

The result is one enchanted golden apple. Interrupting the ritual resets its progress. Staying in place can enchant further apples if you still have enough experience.

1,395 XP is the amount needed to reach level 30 from level 0. The default cost is **XP points**, not a flat deduction of 30 levels. There is no additional level cost by default. Particles and sound indicate the ritual.

<div align="center">
  <img src="https://cdn.modrinth.com/data/cached_images/cb49ed8c48e3f7be089ad9151ed6678e87cd07f0.jpeg" alt="Enchanting Golden Apple" width="48%">
  <img src="https://cdn.modrinth.com/data/cached_images/c318b2bce838eb8d403943caad4f51cf51ebb43b.jpeg" alt="aste doing the thing" width="48%">
</div>

<a id="recovery"></a>
## Experience recovery

Process an enchanted golden apple in one of these stations, then collect the result to receive the experience.

| Station | Default output | Time | XP returned |
| --- | --- | --- | --- |
| Furnace | Gold nugget | 30 seconds / 600 ticks | 1,395 |
| Smoker | Apple | 30 seconds / 600 ticks | 1,395 |
| Blast furnace | Shattered Golden Apple | 10 seconds / 200 ticks | 395 |

Times assume the normal rate of 20 game ticks per second. Each station can be configured separately. A campfire is not an experience-recovery station in this mod.

<a id="item"></a>
## Shattered Golden Apple

The mod registers this item as **`aste:shattered_golden_apple`**. By default it comes from the blast furnace. The screenshot below shows the item in a furnace configured to produce it.

<div align="center">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/shattered-golden-apple-furnace.png" alt="Shattered Golden Apple">
</div>

| Property | Behavior |
| --- | --- |
| Food | Restores 4 hunger points and 9.6 saturation; can be eaten when full |
| Resistance | Starts at Resistance V and steps down through IV, III, II and I, with 5 seconds per stage |
| Other effects | Glowing and Invisibility for 5 seconds |
| Healing | No direct healing, Regeneration or Absorption effect |
| Brewing | Cannot replace an ordinary glistering melon slice in a brewing recipe |
| Appearance | Italic name and enchantment glint; custom texture when the server pack is accepted |

A datapack cannot register a new item ID. Its special apple uses a vanilla carrier instead. The carrier and component format depend on the datapack release; it is not a separate registered `aste:` item.

<a id="settings"></a>
## Settings

OPs can open **`/aste settings`** and select **Apple Enchant**. When installed on its own, the command opens Apple Enchant's menu directly.

| Page | Setting | Default / details |
| --- | --- | --- |
| 1 | Golden Apple Enchanting | Enabled |
| 1 | XP cost (points) | 1,395 |
| 1 | Additional level cost | 0 |
| 1 | Enchanting speed | Normal: 3 seconds; Fast: 1 second; Slow: 6 seconds |
| 2 | Experience recovery | All three stations enabled; defaults listed above |
| 2 | Output per station | Shattered Golden Apple, golden apple, gold nugget, apple or a custom item ID |
| 2 | Cook time and XP returned | Enter a value for each station; cook time uses ticks |
| 2, last | Migrate datapack item | Manual action; migration is off until enabled |

Menus support English, Simplified Chinese, Traditional Chinese and Japanese, following the player's language.

<a id="advancements"></a>
## Advancements

Find Apple Enchant in the shared **golden-carrot advancement tree**:

**Apple Enchant → Apple Enchanting → Take XP Back**

The project entry introduces the mod. **Apple Enchanting** unlocks after a successful ritual. **Take XP Back** unlocks when the player collects the result and experience from an Apple Enchant recovery recipe. It does not require the output to be a Shattered Golden Apple.

<a id="migration"></a>
## Migrating datapack items

After switching to the mod edition, select **Migrate datapack item** at the end of the settings menu. This enables persistent migration for the world; it is not limited to the activating player's inventory.

- Recognized old Apple Enchant items become `aste:shattered_golden_apple`.
- Player inventories, containers, dropped items and nested storage are covered. Offline inventories and unloaded storage convert when loaded or accessed, rather than forcing the whole world to load at once.
- Item counts, player-given names and unrelated custom data are preserved. Normal items are not converted.
- Migration has been tested with the item formats from datapack **1.0.0, 1.0.1, 1.0.2 and 1.1**, after vanilla world upgrades.

This transfers item identity; it does not make a 26.3 mod JAR compatible with older Minecraft versions.

<a id="author"></a>
## Author’s note

I wanted enchanted golden apples to be renewable through something you earn during survival. Experience gives the enchanting ritual a cost, and using the enchanting table keeps the process connected to familiar vanilla mechanics.

Recovering experience gives players another choice about how to use an enchanted apple. The Shattered Golden Apple is the depleted result: it offers temporary, fading protection instead of the original apple's healing effects.

I keep the datapack edition simple and use the mod edition for customization. For a broader food-focused setup, I also recommend my [Food Balance](https://modrinth.com/datapack/food-balance) and [Mooshroom Energy](https://modrinth.com/datapack/energy) projects.

— aste

<a id="license"></a>
## License and links

**All Rights Reserved.** You may freely include this project in any modpack and share the official download page. Personal modifications are allowed. Other redistribution or public reuse of the code or assets requires permission.

[Website](https://www.aste2d.com) · [Modrinth](https://modrinth.com/datapack/apple-enchant) · [Source and issues](https://github.com/aste2d/apple-enchant) · [Support development](https://afdian.com/a/aste2d/plan)
