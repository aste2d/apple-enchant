# Called only after 60 uninterrupted ticks, with at least 1395 XP and an apple.
clear @s minecraft:golden_apple 1
experience add @s -1395 points
give @s minecraft:enchanted_golden_apple 1
advancement grant @s only aste:apple_enchant/ritual
playsound minecraft:block.enchantment_table.use block @a[distance=..16] ~ ~ ~ 1 1
scoreboard players set @s ae_dp_ticks 0
