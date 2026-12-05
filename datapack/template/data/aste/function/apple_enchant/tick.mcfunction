scoreboard players set @a ae_dp_valid 0
execute as @a[level=30..,gamemode=!spectator] at @s if predicate aste:apple_enchant/ritual_candidate run function aste:apple_enchant/check_apple
scoreboard players set @a[scores={ae_dp_valid=0}] ae_dp_ticks 0
