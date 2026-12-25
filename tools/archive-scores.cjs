/* Copies live Captain's Cup scores from the message service into leaderboard.json so they outlive its 12-hour cache.
   Run by .github/workflows/scoreboard.yml. Only well-formed Captain Codes are kept; everything else is ignored. */
const fs=require('fs'),path=require('path');
require('../board.js');
const BT=globalThis.BT, file=path.join(__dirname,'..','leaderboard.json');
async function selftest(){
  const url=BT.NT+'-selftest', code=BT.makeCode(4242,1234);
  const p=await fetch(url,{method:'POST',body:code,headers:{Origin:'https://botetales.com'}});
  console.log('publish',p.status,'acao=',p.headers.get('access-control-allow-origin'));
  await new Promise(r=>setTimeout(r,1500));
  const g=await fetch(url+'/json?poll=1&since=10m',{headers:{Origin:'https://botetales.com'}});
  const txt=await g.text();
  console.log('poll',g.status,'acao=',g.headers.get('access-control-allow-origin'),'type=',g.headers.get('content-type'));
  const rows=txt.split('\n').filter(Boolean).map(l=>{try{return JSON.parse(l)}catch(_){return {}}});
  const hit=rows.find(m=>m.event==='message'&&m.message===code);
  console.log('lines',rows.length,'roundtrip',hit?'OK time='+hit.time:'MISSING');
  if(!hit||g.headers.get('access-control-allow-origin')!=='*')process.exit(1);
}
async function main(){
  const cur=JSON.parse(fs.readFileSync(file,'utf8'));
  BT.block(cur.blocked);
  (cur.entries||[]).forEach(e=>BT.add(e.code,e.t));
  const before=JSON.stringify((cur.entries||[]).map(e=>[e.code,e.t]));
  const res=await fetch(BT.NT+'/json?poll=1&since=12h');
  if(!res.ok)throw new Error('poll failed '+res.status);
  const txt=await res.text();
  if(txt.length>4e6)throw new Error('poll too large');
  BT.lines(txt);
  /* keep each captain's best practice score and best Cup score */
  const best=new Map();
  for(const e of BT.entries()){
    const r=BT.readCode(e.code), k=r.id+(e.t<BT.OPEN?'p':e.t<=BT.CLOSE?'c':'x');
    if(k.endsWith('x'))continue;
    const b=best.get(k);
    if(!b||r.score>b.score||(r.score===b.score&&e.t<b.t))best.set(k,{code:r.code,t:Math.floor(e.t),name:r.name,score:r.score});
  }
  const rows=[...best.values()].sort((a,b)=>b.score-a.score||a.t-b.t);
  const cup=rows.filter(e=>e.t>=BT.OPEN).slice(0,200), practice=rows.filter(e=>e.t<BT.OPEN).slice(0,30);
  const entries=cup.concat(practice);
  if(JSON.stringify(entries.map(e=>[e.code,e.t]))===before){console.log('no change',entries.length);return}
  const out={updated:new Date().toISOString(),blocked:cur.blocked||[],entries};
  fs.writeFileSync(file,JSON.stringify(out,null,1)+'\n');
  console.log('wrote',entries.length,'entries');
}
(process.argv.includes('--selftest')?selftest():main()).catch(e=>{console.error(e);process.exit(1)});
