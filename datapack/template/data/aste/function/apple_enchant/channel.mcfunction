scoreboard players set @s ae_dp_valid 1
scoreboard players add @s ae_dp_ticks 1
scoreboard players operation @s ae_dp_pulse = @s ae_dp_ticks
scoreboard players operation @s ae_dp_pulse %= #ten ae_dp_const
execute if score @s ae_dp_pulse matches 0 run particle minecraft:enchant ~ ~0.8 ~ 0.35 0.4 0.35 0.1 8
execute if score @s ae_dp_ticks matches 60.. run function aste:apple_enchant/enchant
