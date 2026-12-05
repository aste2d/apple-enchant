// Exercises native-only compatibility beyond the common ritual / cooking checks.
module.exports=async({bot,cmd,check,wait,chats})=>{
  const legacy=bot.registry.version['<']('1.20.5');
  const fs=require('node:fs');
  const path=require('node:path');
  const config=()=>Object.fromEntries(fs.readFileSync('world/aste-apple.properties','utf8').split('\n').filter(x=>x&&!x.startsWith('#')).map(x=>x.replace(/\\([:=])/g,'$1').split('=')));
  const assert=(ok,label)=>{if(!ok)throw new Error(label);console.log('APPLE_ASSERT_'+label)};
  let stats=false;
  bot._client.once('statistics',()=>{stats=true});
  bot._client.write('client_command',{actionId:'request_stats'});
  for(let i=0;i<30&&!stats;i++)await wait(100);
  assert(stats,'vanilla_statistics_after_eating');
  if(legacy) {
    for(const [locale,expected] of [['zh_cn','金苹果附魔'],['zh_tw','金蘋果附魔'],['ja_jp','金のリンゴのエンチャント'],['en_us','Golden Apple Enchanting']]) {
      const start=chats.length;bot.setSettings({locale});await wait(250);await cmd('aste settings');
      assert(chats.slice(start).some(s=>s.includes(expected)),'menu_language_'+locale);
    }
  }
  await cmd('aste settings');assert(chats.some(s=>s.includes('XP cost')),'settings_page_one');
  await cmd('aste settings project aste:loaded/apple_enchant 2');
  assert(chats.some(s=>s.includes('Migrate datapack item')),'settings_page_two');
  for(const [key,value] of [['xp','25'],['levels','2'],['speed','fast'],['ritual','false']]){
    await cmd(`aste apple_set ${key} ${value}`);assert(config()[key]===value,'setting_'+key);
  }
  await cmd('aste apple_set xp -1');assert(config().xp==='25','negative_xp_rejected');
  await cmd('aste apple_set speed impossible');assert(config().speed==='fast','invalid_speed_rejected');
  for(const [key,value] of [['xp','1395'],['levels','0'],['speed','normal'],['ritual','true']])await cmd(`aste apple_set ${key} ${value}`);
  async function cookingSetting(key,value) {
    const start=chats.length;await cmd(`aste apple_set ${key} ${value}`);
    for(let i=0;i<100&&!chats.slice(start).some(s=>s.includes('[Directory]'));i++)await wait(100);
    assert(chats.slice(start).some(s=>s.includes('[Directory]')),'recipe_reload_finished_'+key);
  }
  for(const station of ['furnace','smoker','blast_furnace']){
    for(const [suffix,value] of [['_output','minecraft:diamond'],['_time','40'],['_xp','17'],['','false'],['','true']]){
      await cookingSetting(station+suffix,value);
      assert(config()[station+suffix]===value,'setting_'+station+suffix+'_'+value);
    }
    const recipe=JSON.parse(fs.readFileSync(path.join('world/datapacks/aste-apple-recipes/data/aste/'+(bot.registry.version['<']('1.21')?'recipes':'recipe'),`apple_${station}.json`)));
    assert((legacy?recipe.result:recipe.result.id)==='minecraft:diamond'&&recipe.experience===17,'custom_recipe_'+station);
    for(const [suffix,value] of [['_output',station==='furnace'?'gold_nugget':station==='smoker'?'apple':'shattered'],['_time',station==='blast_furnace'?'200':'600'],['_xp',station==='blast_furnace'?'395':'1395']]){
      await cookingSetting(station+suffix,value);
    }
  }
  await cmd('clear @s');
  await cmd(legacy?'give @s glistering_melon_slice{aste_shattered_apple:1b,qa_keep:42} 3':'give @s glistering_melon_slice[minecraft:custom_data={aste_shattered_apple:1b,qa_keep:42}] 3');
  await cmd('setblock 3 100 0 chest');
  await cmd(legacy?'item replace block 3 100 0 container.0 with glistering_melon_slice{aste_shattered_apple:1b,qa_keep:42} 5':'item replace block 3 100 0 container.0 with glistering_melon_slice[minecraft:custom_data={aste_shattered_apple:1b,qa_keep:42}] 5');
  await cmd('aste apple_migrate');
  assert(config().migration==='true','migration_persisted');
  await check(legacy?'execute if data entity @s Inventory[{id:"aste:shattered_golden_apple",tag:{qa_keep:42}}]':'execute if items entity @s hotbar.* aste:shattered_golden_apple[minecraft:custom_data~{qa_keep:42}]','inventory_migrated');
  await check(legacy?'execute if data block 3 100 0 Items[{id:"aste:shattered_golden_apple",tag:{qa_keep:42}}]':'execute if items block 3 100 0 container.0 aste:shattered_golden_apple[minecraft:custom_data~{qa_keep:42}]','container_migrated');
  await check(legacy?'execute if data block 3 100 0 Items[{id:"aste:shattered_golden_apple",Count:5b}]':'execute if data block 3 100 0 Items[{id:"aste:shattered_golden_apple",count:5}]','migration_count');
  await cmd('give @s glistering_melon_slice');
  await check(legacy?'execute if data entity @s Inventory[{id:"minecraft:glistering_melon_slice"}]':'execute if items entity @s hotbar.* minecraft:glistering_melon_slice','ordinary_melon_unchanged');
  await cmd('give @s aste:shattered_golden_apple'); // Chat hover must remain vanilla-compatible.
  const item=bot.inventory.items().find(i=>i.name===(bot.registry.version['<']('1.21.2')?'glistering_melon_slice':'poisonous_potato'));
  assert(item,'migrated_wire_identity');
  await bot.equip(item,'hand');await wait(300);
  await check(legacy?'execute if data entity @s SelectedItem{id:"aste:shattered_golden_apple"}':'execute if items entity @s weapon.mainhand aste:shattered_golden_apple','inventory_click_preserves_native_identity');
  // All settings are server-operator-only, even though read-only page entry is public.
  const mineflayer=require(process.env.APPLE_MINEFLAYER || '/tmp/kqc-tools/bot/node_modules/mineflayer');
  const visitor=mineflayer.createBot({username:'AppleVisitor',host:'127.0.0.1',port:bot._client.socket.remotePort,version:bot.version,auth:'offline'});
  visitor._client.on('packet',(data,meta)=>{if(meta.name==='resource_pack_send'||meta.name==='add_resource_pack')visitor._client.write('resource_pack_receive',{uuid:data.uuid,result:1})});
  let rejected=false;visitor.on('messagestr',s=>{console.log('VISITOR_MESSAGE',s);if(/Unknown|incomplete|permission|Incorrect argument/i.test(s))rejected=true});
  await new Promise((resolve,reject)=>{visitor.once('spawn',resolve);visitor.once('error',reject);visitor.once('kicked',reject)});
  if(visitor.registry.version['>=']('1.21.4'))visitor._client.write('player_loaded',{});await wait(300);
  visitor.chat('/aste apple_set xp 1');
  for(let i=0;i<20&&!rejected;i++)await wait(100);
  assert(rejected&&config().xp==='1395','non_op_edit_rejected');
  visitor.quit();console.log('APPLE_NATIVE_EXTENDED_PASS');
};
