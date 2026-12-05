# aste edition policy

User-approved policy, 2026-12-05. Apply this separation to future aste projects.

- Datapack editions use fixed gameplay defaults, have no configuration UI, and
  use vanilla assets. Register their names in the shared directory and their
  progress in the golden-carrot advancement tree; no fake toggle registration.
- Mod editions retain complete settings and may embed custom 2D resources with
  server-side generation/hosting for vanilla clients. No separate public resource
  pack project or client mod installation is required.
- Apple Enchant's progression stays `Apple Enchant → Apple Enchanting → Take XP Back`.
  The latter two unlock from successful actions, never just joining or inventory receipt.
- The datapack directory name stays `Apple Enchant`. Its hover text is:
  `This is the datapack version. For additional customization, install the mod version instead.`
  Clicking the directory entry opens the mod's Modrinth page. Hover tooltips themselves
  cannot contain independently clickable links in vanilla Minecraft.
- All shared IDs use `aste:`. Keep multilingual metadata for the shared hub.
- The special apple must not work as vanilla glistering melon in brewing. The
  datapack uses a poisonous-potato carrier with a melon item model and a completely
  replaced consumable; the mod registers `aste:shattered_golden_apple` through Polymer.
  The carrier's poison effect must never survive. Normal glistering melon is unaffected.
- Keep the custom item name italic. Do not add technical item IDs to visible lore.
  F3+H is a vanilla client debug view; do not hide all tooltips to remove its ID line.
- Treat mod and datapack as alternative installations, not simultaneous ones.
- Preserve existing README layout and primary images. Make documentation/image
  proposals locally before changing the published README.

## Apple Enchant 26.3 fixed datapack defaults

Enchanting: 1395 XP points, no extra level cost, 60 ticks while sneaking on an
enchanting table with a golden apple. Interrupted channeling resets progress.

| Station | Output | Actual processing time | XP returned |
| --- | --- | --- | --- |
| Furnace | Gold nugget | 600 ticks | 1395 |
| Smoker | Apple | 600 ticks | 1395 |
| Blast furnace | Shattered Golden Apple | 200 ticks | 395 |

Fast furnace recipe JSON times account for vanilla's double cook speed. The
special apple retains the previous nutrition, saturation and status effects.

## Resource pack setup

New mod installations enable Polymer AutoHost (optional pack) by default. An
existing `config/polymer/auto-host.json` is preserved; set `enabled: true` there
when upgrading a server that previously disabled hosting. AutoHost normally
reuses the game port. Proxied deployments may need its `forced_address` setting.
Declining the pack retains the enchanted vanilla melon appearance and gameplay.
No change to the public release or main test server is implied by a local preview build.
