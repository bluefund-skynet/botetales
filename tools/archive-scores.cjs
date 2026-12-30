/* Copies live Captain's Cup times from the message relays into leaderboard.json, so they are kept for good.
   Run by .github/workflows/scoreboard.yml. Only well-formed Captain Codes are kept; everything else is ignored. */
const fs=require('fs'),path=require('path');
require('../board.js');
const BT=globalThis.BT, file=path.join(__dirname,'..','leaderboard.json');
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function main(){
  const cur=JSON.parse(fs.readFileSync(file,'utf8')), now=Date.now()/1000;
  BT.block(cur.blocked);
  const known=new Set((cur.entries||[]).map(e=>e.code));
  (cur.entries||[]).forEach(e=>BT.add(e.code,e.t));
  const before=JSON.stringify((cur.entries||[]).map(e=>[e.code,e.t]));
  if(BT.phase(now-1200)!=='closed'){          /* one last collection after closing time, then the board is final */
    BT.connect();await BT.whenUp(15000);await sleep(9000);BT.close();
  }
  /* anonymous play counts per day (UTC): devices that started a race, races started, races finished */
  try{
    const sf=path.join(__dirname,'..','stats.json');let st={};try{st=JSON.parse(fs.readFileSync(sf,'utf8'))}catch(_){}
    let ch=false;
    for(const d of Object.keys(BT.plays)){
      const v=Object.values(BT.plays[d]),row={devices:v.length,starts:v.reduce((x,y)=>x+y[0],0),finishes:v.reduce((x,y)=>x+y[1],0)};
      if(JSON.stringify(st[d])!==JSON.stringify(row)&&row.devices>=((st[d]||{}).devices||0)){st[d]=row;ch=true}
    }
    if(ch){fs.writeFileSync(sf,JSON.stringify(st,null,1)+'\n');console.log('stats',JSON.stringify(st))}
  }catch(e){console.log('stats skipped',e.message)}
  /* keep each captain's best practice time and best Cup time */
  const best=new Map();
  for(const e of BT.entries()){
    const r=BT.readCode(e.code), k=r.id+(e.t<BT.OPEN?'p':e.t<=BT.CLOSE?'c':'x');
    if(k.endsWith('x'))continue;
    if(!known.has(r.code)&&now>BT.CLOSE+1200)continue;
    const b=best.get(k);
    if(!b||r.cs<b.cs||(r.cs===b.cs&&e.t<b.t))best.set(k,{code:r.code,t:Math.floor(e.t),name:r.name,cs:r.cs});
  }
  const rows=[...best.values()].sort((a,b)=>a.cs-b.cs||a.t-b.t);
  const cup=rows.filter(e=>e.t>=BT.OPEN).slice(0,200), practice=now<BT.OPEN?rows.filter(e=>e.t<BT.OPEN).slice(0,30):[];
  const entries=cup.concat(practice);
  if(JSON.stringify(entries.map(e=>[e.code,e.t]))===before){console.log('no change',entries.length);return}
  const out={updated:new Date().toISOString(),blocked:cur.blocked||[],entries};
  fs.writeFileSync(file,JSON.stringify(out,null,1)+'\n');
  console.log('wrote',entries.length,'entries');
}
main().then(()=>process.exit(0)).catch(e=>{console.error(e);process.exit(1)});
