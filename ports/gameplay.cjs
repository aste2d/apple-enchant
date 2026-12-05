// Runs against an isolated, offline, localhost-only acceptance server.
const mineflayer = require(process.env.APPLE_MINEFLAYER || '/tmp/kqc-tools/bot/node_modules/mineflayer');
const [game,port] = process.argv.slice(2);
const version=game==='1.21.2'?'1.21.3':game==='1.20.5'?'1.20.6':game==='1.21.7'?'1.21.8':(/^26\.1\./.test(game)?'26.1':game);
// Correct legacy minecraft-data schemas against vanilla's STREAM_CODEC definitions.
const req=require('node:module').createRequire(require.resolve(process.env.APPLE_MINEFLAYER || '/tmp/kqc-tools/bot/node_modules/mineflayer'));
const protocolData=req('minecraft-data')(version);
const fields=protocolData.protocol.types.SlotComponent?.[1][1].type[1].fields;
if (['1.21.2','1.21.3'].includes(game)) fields.custom_model_data='varint';
if (['1.20.5','1.20.6','1.21','1.21.1'].includes(game)) {
 const food=fields.food[1];
 const conversion=food.find(f=>f.name==='usingConvertsTo');
 if(game.startsWith('1.20.'))food.splice(food.indexOf(conversion),1);
 else conversion.type=['option','Slot'];
 food.find(f=>f.name==='effects').type[1].type[1][0].type='ItemPotionEffect';
 // Vanilla removed the banner-pattern recipe serializer; the stale table shifts later IDs.
 const recipeType=protocolData.protocol.play.toClient.types.packet_declare_recipes[1][0].type[1].type[1][1].type[1];
 recipeType.mappings=Object.fromEntries(Object.values(recipeType.mappings).filter(v=>v!=='minecraft:crafting_special_banneraddpattern').map((v,i)=>[i,v]));
}
const bot=mineflayer.createBot({username:'AppleTest',host:'127.0.0.1',port:Number(port),version,auth:'offline'});
const wait=ms=>new Promise(r=>setTimeout(r,ms));
let packResult;
bot._client.on('packet',(data,meta)=>{if(meta.name==='resource_pack_send'||meta.name==='add_resource_pack'){
 if(process.env.APPLE_NATIVE_EXTENDED==='1') packResult=(async()=>{
  try{
   const res=await fetch(data.url,{signal:AbortSignal.timeout(10000)});const bytes=Buffer.from(await res.arrayBuffer());
   const hash=require('node:crypto').createHash('sha1').update(bytes).digest('hex');
   if(!res.ok||hash!==data.hash)throw new Error('pack hash / HTTP status');
   console.log('APPLE_ASSERT_resource_pack_http_sha1',hash);return true;
  }catch(e){console.error('PACK_CHECK_FAILED',e);return false;}
 })();
 bot._client.write('resource_pack_receive',{uuid:data.uuid,result:1});
}});
let chats=[];
bot.on('messagestr',m=>{chats.push(m);console.log(m)});
bot.on('error',e=>{console.error(e);process.exit(1)});
bot.on('kicked',m=>{console.error('kicked',m);process.exit(1)});
setTimeout(()=>{console.error('GAMEPLAY_TIMEOUT');process.exit(1)},process.env.APPLE_NATIVE_EXTENDED==='1'?120000:70000).unref();
async function cmd(c){bot.chat('/'+c);await wait(200)}
async function check(c,label){
 await cmd(c+' run say APPLE_ASSERT_'+label);
 for(let i=0;i<20 && !chats.some(m=>m.includes('APPLE_ASSERT_'+label));i++)await wait(100);
 if(!chats.some(m=>m.includes('APPLE_ASSERT_'+label)))throw new Error(label);
}
bot.once('spawn',async()=>{
 try{
  if(bot.registry.version['>=']('1.21.2'))bot.on('physicsTick',()=>bot._client.write('tick_end',{}));
  if(bot.registry.version['>=']('1.21.4'))bot._client.write('player_loaded',{});
  await wait(500);
  await cmd('gamemode survival');await cmd('clear @s');await cmd('effect clear @s');
  await cmd('advancement revoke @s from aste:loaded/apple_enchant');
  await cmd('fill 0 99 0 5 99 3 stone');
  await cmd('setblock 4 100 0 enchanting_table');
  await cmd('tp @s 4.5 100.75 0.5');
  await cmd('kill @e[type=experience_orb]');await cmd('kill @e[type=item]');
  await cmd('experience set @s 30 levels');await cmd('experience set @s 0 points');
  await cmd('give @s golden_apple');
  bot.setControlState('sneak',true);if(bot.registry.version['>=']('1.21.2'))bot._client.write('player_input',{inputs:{shift:true}});
  if(bot.registry.version['<']('1.21.6'))bot._client.write('entity_action',{entityId:bot.entity.id,actionId:'start_sneaking',jumpBoost:0});
  await wait(4200);
  console.log('BOT_POSITION',bot.entity.position.toString());
  bot.setControlState('sneak',false);if(bot.registry.version['>=']('1.21.2'))bot._client.write('player_input',{inputs:{shift:false}});
  if(bot.registry.version['<']('1.21.6'))bot._client.write('entity_action',{entityId:bot.entity.id,actionId:'stop_sneaking',jumpBoost:0});
  if(!bot.inventory.items().some(i=>i.name==='enchanted_golden_apple'))throw new Error('enchanting ritual');
  await check('execute if entity @s[advancements={aste:apple_enchant/ritual=true}]','ritual');
  console.log('EXPERIENCE_AFTER_RITUAL',bot.experience);await cmd('experience query @s levels');await cmd('experience query @s points');
  await check('execute if entity @s[level=0]','xp_spent');
  await check('execute unless entity @s[advancements={aste:apple_enchant/take_xp_back=true}]','recovery_not_automatic');
  await cmd('tp @s 0.5 100 1.5');await wait(700);
  const furnace=await bot.openFurnace(bot.blockAt(bot.entity.position.floored().offset(0,0,-1)));
  if(furnace.outputItem()?.name!=='gold_nugget')throw new Error('furnace output');
  await furnace.takeOutput();furnace.close();
  for(let i=0;i<80 && bot.experience.points!==1395;i++)await wait(100);
  console.log('EXPERIENCE_RECOVERED',bot.experience);
  await check('execute if entity @s[advancements={aste:apple_enchant/take_xp_back=true}]','recovered_advancement');
  if(bot.experience.points!==1395)throw new Error('recovered XP is not 1395');
  console.log('APPLE_ASSERT_recovered_xp');
  await cmd('tp @s 2.5 100 1.5');await wait(500);
  const blast=await bot.openFurnace(bot.blockAt(bot.entity.position.floored().offset(0,0,-1)));
  const carrier=bot.registry.version['<']('1.21.2')?'glistering_melon_slice':'poisonous_potato';
  if(blast.outputItem()?.name!==carrier)throw new Error('special apple carrier');
  await blast.takeOutput();blast.close();await wait(300);
  const apple=bot.inventory.items().find(i=>i.name===carrier);
  if(game==='1.20.1' && !apple.nbt?.value?.Enchantments?.value?.value?.length)throw new Error('missing enchantment glint');
  await bot.equip(apple,'hand');bot.activateItem();await wait(2100);bot.deactivateItem();await wait(300);
  const poison=bot.registry.effectsByName.Poison||bot.registry.effectsByName.poison;
  if(poison && bot.entity.effects[poison.id])throw new Error('carrier poison survived');
  const resistance=bot.registry.effectsByName.Resistance||bot.registry.effectsByName.resistance;
  if(!resistance || !bot.entity.effects[resistance.id])throw new Error('resistance missing');
  if(process.env.APPLE_NATIVE_EXTENDED==='1') {
   if(!await packResult)throw new Error('optional resource pack missing / invalid');
   await require('./native_gameplay.cjs')({bot,cmd,check,wait,chats});
  }
  console.log('APPLE_GAMEPLAY_PASS');bot.quit();setTimeout(()=>process.exit(0),200);
 }catch(e){console.error('APPLE_GAMEPLAY_FAIL',e);bot.quit();setTimeout(()=>process.exit(1),200)}
});
