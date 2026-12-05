<div align="center">

# Apple Enchant

*Reintroduces Enchanted Golden Apples through a balanced, survival-friendly mechanic.*

[English](https://github.com/aste2d/apple-enchant/blob/main/README.md) · [简体中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_cn.md) · [繁體中文](https://github.com/aste2d/apple-enchant/blob/main/README.zh_tw.md) · [日本語](https://github.com/aste2d/apple-enchant/blob/main/README.ja_jp.md)

<a href="https://modrinth.com/datapack/apple-enchant"><img src="https://img.shields.io/badge/Download_on-Modrinth-00AF5C?style=for-the-badge&logo=modrinth&logoColor=white" alt="Download on Modrinth"></a>

</div>

![Enchant golden apples and take XP back](https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/apple-enchant-banner.png)

Turn your experience into enchanted golden apples—or process an enchanted apple to get experience back. Here is how it works with the default settings.

## Enchant a golden apple

1. Put a golden apple in your inventory.
2. Stand on an enchanting table and hold sneak for **3 seconds**.
3. Spend **1,395 XP** to turn it into an enchanted golden apple.

That is the experience needed to go from level 0 to level 30. Stopping early resets the ritual; keep sneaking to enchant more apples if you have enough XP.

<div align="center">
  <img src="https://cdn.modrinth.com/data/cached_images/cb49ed8c48e3f7be089ad9151ed6678e87cd07f0.jpeg" alt="Enchanting Golden Apple" width="48%">
  <img src="https://cdn.modrinth.com/data/cached_images/c318b2bce838eb8d403943caad4f51cf51ebb43b.jpeg" alt="aste doing the thing" width="48%">
</div>

---

## Take XP back

Cook an enchanted golden apple, then **take the result out** to collect the experience.

| Use | You get | Time | XP returned |
| --- | --- | --- | --- |
| Furnace | Gold nugget | 30 seconds | 1,395 |
| Smoker | Apple | 30 seconds | 1,395 |
| Blast furnace | Shattered Golden Apple | 10 seconds | 395 |

<div align="center">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-furnace.png" alt="Furnace" width="620">
</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-smoker.png" alt="Smoker" width="620">
</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/aste2d/apple-enchant/main/docs/images/xp-recovery-blast-furnace.png" alt="Blast furnace" width="620">
</div>

### Shattered Golden Apple

An apple with its magic spent, but a little protection left.

- Eat it for **Resistance that gradually fades over 25 seconds**.
- It also gives **Glowing and Invisibility for 5 seconds**.
- It restores **2 hunger icons**, even when you are full, but does not heal you.

## Advancements

Look for Apple Enchant in the golden-carrot advancement tab.

**Apple Enchant → Apple Enchanting → Take XP Back**

Enchant a golden apple to earn **Apple Enchanting**. Collect a cooked apple's result and experience to earn **Take XP Back**, whichever item it produces.

---

## Author’s note

I wanted enchanted golden apples to be renewable through something you earn during survival. Experience gives the enchanting ritual a cost, and using the enchanting table keeps the process connected to familiar vanilla mechanics.

Recovering experience gives players another choice about how to use an enchanted apple. The Shattered Golden Apple is the depleted result: it offers temporary, fading protection instead of the original apple's healing effects.

For a broader food-focused setup, I also recommend my [Food Balance](https://modrinth.com/datapack/food-balance) and [Mooshroom Energy](https://modrinth.com/datapack/energy) projects.

---

<details>
<summary>Installation, settings and technical details</summary>

These details describe **Apple Enchant 1.3.0**, with native Forge / NeoForge support in **1.3.1**. Older datapack releases can use different recipes; check the release for your Minecraft version. The gameplay above uses the current default settings, which server operators can change.

### Minecraft compatibility

| Edition | Supported releases |
| --- | --- |
| Full Fabric / Quilt mod | 1.21.4–1.21.11, 26.1 / 26.1.1 / 26.1.2, 26.2, 26.3 |
| Full Forge / NeoForge mod (1.3.1) | Same releases as above |
| Standalone datapack | 1.21.2–1.21.11, 26.1 / 26.1.1 / 26.1.2, 26.2, 26.3 |

Choose the file tagged for your Minecraft version. Full feature parity is not provided on 1.20.5–1.21.1: those releases lack the independent item-model component needed by this datapack design. The full mod has not been ported to 1.21.2–1.21.3. Older downloads remain available, but are not labeled 1.3.0. See the [compatibility test record](https://github.com/aste2d/apple-enchant/blob/main/docs/COMPATIBILITY.md).

### Editions and installation

| | Mod edition | Datapack edition |
| --- | --- | --- |
| Installation | Dedicated Fabric, Quilt, Forge or NeoForge server; Fabric API is required for Fabric / Quilt. Java 21 for 1.21.x, Java 25 for 26.x | Install the matching release in the world's `datapacks` folder |
| Configuration | In-game settings for OPs | Fixed rules; no settings menu |
| Item appearance | Custom 16×16 texture through an optional server resource pack | Enchanted vanilla glistering melon appearance |
| Client requirements | No client mod required | No client mod or resource pack required |

Download from [Modrinth](https://modrinth.com/datapack/apple-enchant/versions). Use one edition at a time. Put the mod JAR in the server's `mods` folder and restart. For Forge / NeoForge, use the [native 1.3.1 release](https://github.com/aste2d/apple-enchant/releases/tag/v1.3.1-native) for full settings, custom textures and item migration. Older 1.3.0 Forge / NeoForge packages are fixed-rule datapack wrappers.

The mod includes resource-pack support. Players who accept the pack see the custom apple; players who decline it see an enchanted glistering melon slice. Its gameplay remains the same.

### Settings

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

Cooking times above assume 20 game ticks per second: 600 ticks for the furnace and smoker, 200 for the blast furnace. A campfire does not return XP in this mod.

### Item details

The mod registers this item as **`aste:shattered_golden_apple`**. By default it comes from the blast furnace.

| Property | Behavior |
| --- | --- |
| Food | Restores 4 hunger points and 9.6 saturation; can be eaten when full |
| Resistance | Starts at Resistance V and steps down through IV, III, II and I, with 5 seconds per stage |
| Other effects | Glowing and Invisibility for 5 seconds |
| Healing | No direct healing, Regeneration or Absorption effect |
| Brewing | Cannot replace an ordinary glistering melon slice in a brewing recipe |
| Appearance | Italic name and enchantment glint; custom texture when the server pack is accepted |

A datapack cannot register a new item ID. Its special apple uses a vanilla carrier instead. The carrier and component format depend on the datapack release; it is not a separate registered `aste:` item.

### Migrating datapack items

After switching to the mod edition, select **Migrate datapack item** at the end of the settings menu. This enables persistent migration for the world; it is not limited to the activating player's inventory.

- Recognized old Apple Enchant items become `aste:shattered_golden_apple`.
- Player inventories, containers, dropped items and nested storage are covered. Offline inventories and unloaded storage convert when loaded or accessed, rather than forcing the whole world to load at once.
- Item counts, player-given names and unrelated custom data are preserved. Normal items are not converted.
- Migration has been tested with the item formats from datapack **1.0.0, 1.0.1, 1.0.2 and 1.1**, after vanilla world upgrades.

This transfers item identity; it does not make a 26.3 mod JAR compatible with older Minecraft versions.

</details>

---

## License

**All Rights Reserved**

**You are free to:**

- Include Apple Enchant in **any modpack**.
- Share the official [Modrinth page](https://modrinth.com/datapack/apple-enchant).
- Modify the code for **personal use**.

**Without permission, you may not:**

- Redistribute the project or its files separately from a modpack.
- Reuse the code or assets in another public project.

See [LICENSE](LICENSE) for the full terms.

---

Enjoy Apple Enchant? [Support its development](https://afdian.com/a/aste2d).

[Website](https://www.aste2d.com) · [Modrinth](https://modrinth.com/datapack/apple-enchant) · [Source and issues](https://github.com/aste2d/apple-enchant)
