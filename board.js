/* Bõte Tales live scoreboard.
   A time travels as a Captain Code: boat-name number + time + check letters. Nothing personal is sent.
   Codes are passed between players by two public message relays (MQTT) and archived into leaderboard.json. */
(function(root){
'use strict';
var BASE='botetales/cup4-349b90b7', MIN=100, MAX=30000; /* times in hundredths of a second */
var RELAYS=root.BT_RELAYS||['wss://broker.hivemq.com:8884/mqtt','wss://broker.emqx.io:8084/mqtt'];
var OPEN=Date.parse('2027-01-01T06:00:00-05:00')/1000, CLOSE=Date.parse('2027-01-16T00:00:00-05:00')/1000; /* the second Captain's Cup: January 1 to the end of January 15, 2027 */
var ADJ='Brave Salty Speedy Jolly Sunny Splashy Turbo Golden Cosmic Stormy Mighty Happy Lucky Rocket Breezy Sparkly Dizzy Bubbly Frosty Zippy Daring Merry Nimble Swift'.split(' ');
var ANI='Otter Puffin Dolphin Narwhal Pelican Turtle Walrus Seahorse Starfish Lobster Seagull Beaver Whale Crab Octopus Penguin Seal Marlin Heron Loon Duck Frog Orca Moose'.split(' ');
var NAMES=ADJ.length*ANI.length*90;
function capName(id){var n=id%90+10,a=Math.floor(id/90);return 'Captain '+ADJ[a%24]+' '+ANI[Math.floor(a/24)%24]+' '+n}
function b36(n,l){var s=Math.max(0,Math.floor(n)).toString(36).toUpperCase();while(s.length<l)s='0'+s;return s}
function chk(s){var x=2166136261;s='knu>bote>yat>tug>doc|time|'+s;for(var i=0;i<s.length;i++){x^=s.charCodeAt(i);x=Math.imul(x,16777619)>>>0}return b36(x%46656,3)}
function makeCode(id,sc){var a=b36(id,4),b=b36(Math.min(sc,1679615),4);return a+'-'+b+'-'+chk(a+b)}
function readCode(c){
  var m=/^([0-9A-Z]{4})-?([0-9A-Z]{4})-?([0-9A-Z]{3})$/.exec(String(c||'').trim().toUpperCase());
  if(!m||chk(m[1]+m[2])!==m[3])return null;
  var id=parseInt(m[1],36),cs=parseInt(m[2],36);
  return id>0&&id<NAMES?{id:id,name:capName(id),cs:cs,code:m[1]+'-'+m[2]+'-'+m[3]}:null;
}
function nowS(){return Date.now()/1000}
var all={}, blocked={};
/* keeps the earliest time a code was seen, except that a run made once the Cup is open replaces a practice run with the same time */
function add(code,t){
  var r=readCode(code);t=+t||0;
  if(!r||r.cs<MIN||r.cs>MAX||!t)return false;
  var old=all[r.code];
  if(old&&old<=t&&!(old<OPEN&&t>=OPEN))return false;
  all[r.code]=t;return true;
}
function phase(now){now=now||nowS();return now<OPEN?'practice':now<=CLOSE?'open':'closed'}
/* The fastest time wins. Before the Cup opens the board shows practice times; from the opening bell, only times set while the Cup is open. */
function top(n,now){
  var pr=phase(now)==='practice',best={},out=[];
  Object.keys(all).forEach(function(code){
    var t=all[code],r=readCode(code);
    if(!r||blocked[code]||blocked[r.id])return;
    if(pr?t>=OPEN:(t<OPEN||t>CLOSE))return;
    var e=best[r.id];
    if(!e||r.cs<e.cs||(r.cs===e.cs&&t<e.t))best[r.id]={id:r.id,name:r.name,cs:r.cs,code:r.code,t:t};
  });
  Object.keys(best).forEach(function(k){out.push(best[k])});
  out.sort(function(a,b){return a.cs-b.cs||a.t-b.t});
  return n?out.slice(0,n):out;
}
function entries(){return Object.keys(all).map(function(c){return {code:c,t:all[c]}})}
function block(list){(list||[]).forEach(function(b){var r=readCode(b);blocked[r?r.code:b]=1})}
function fmt(cs){return (cs/100).toFixed(2)+' s'}
function label(){var p=phase();return p==='practice'?'Practice board':p==='open'?'Live':'Final board'}

/* this device's own best time. A practice best stops counting the moment the Cup opens, so everyone starts fresh. */
function store(k,v){try{if(v===undefined)return localStorage.getItem(k);if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,String(v))}catch(_){}return null}
function mine(){
  var id=+store('bt_cap')||0,cs=+store('bt_time')||0,t=+store('bt_time_t')||0;
  if(!(id>0&&id<NAMES)||!cs)return null;
  if(phase()!=='practice'&&t<OPEN)return null;
  return {id:id,cs:cs,t:t||1,code:makeCode(id,cs)};
}
function setMine(cs){store('bt_time',cs);store('bt_time_t',Math.floor(nowS()))}

/* ---------- the relays: a very small MQTT client over a web socket ---------- */
var socks=[], cbs=[], loaded=false, hush=0, ME=Math.random().toString(36).slice(2,12), lastSay=0, chT=0, quiet=typeof document==='undefined';
function str(s){var a=[s.length>>8,s.length&255];for(var i=0;i<s.length;i++)a.push(s.charCodeAt(i)&255);return a}
function pkt(h,body){var n=body.length,rl=[];do{var d=n%128;n=Math.floor(n/128);rl.push(n?d|128:d)}while(n);return new Uint8Array([h].concat(rl,body))}
function link(url){
  var S={url:url,ws:null,up:false,buf:[],wait:{},pid:1,tries:0,ping:0,dead:false};
  function retry(){if(S.dead)return;S.tries++;if(S.tries<=30)setTimeout(open,Math.min(60000,2500*S.tries))}
  function open(){
    if(S.dead)return;
    var ws;try{ws=new root.WebSocket(url,'mqtt')}catch(_){return retry()}
    S.ws=ws;S.buf=[];ws.binaryType='arraybuffer';
    ws.onopen=function(){try{ws.send(pkt(0x10,str('MQTT').concat([4,2,0,60],str('bt'+ME+Math.random().toString(36).slice(2,6)))))}catch(_){}};
    ws.onmessage=function(e){var b=new Uint8Array(e.data);for(var i=0;i<b.length;i++)S.buf.push(b[i]);parse()};
    ws.onerror=function(){};
    ws.onclose=function(){if(S.ws!==ws)return;S.up=false;clearInterval(S.ping);retry()};
  }
  function parse(){
    for(;;){
      var b=S.buf;if(b.length<2)return;
      var n=0,m=1,i=1,d;
      do{if(i>=b.length)return;d=b[i++];n+=(d&127)*m;m*=128}while((d&128)&&i<5);
      if(b.length<i+n)return;
      var h=b[0],p=b.slice(i,i+n);S.buf=b.slice(i+n);
      try{handle(h,p)}catch(_){}
    }
  }
  function handle(h,p){
    var t=h>>4,k;
    if(t===2){if(p[1]!==0)return;S.ws.send(pkt(0x82,[0,1].concat(str(BASE+'/#'),[0])));
      clearInterval(S.ping);S.ping=setInterval(function(){try{S.ws.send(new Uint8Array([0xC0,0]))}catch(_){}},25000)}
    else if(t===9){S.up=true;S.tries=0;S.send(BASE+'/hello',ME,false,0);var b=best();if(b)S.send(topicOf(b.r),b.r.code+' '+Math.floor(b.t),true,0)}
    else if(t===4){k=p[0]*256+p[1];if(S.wait[k]){S.wait[k](true);delete S.wait[k]}}
    else if(t===3){var tl=p[0]*256+p[1],q=(h>>1)&3,o=2+tl+(q?2:0),topic='',msg='';
      for(k=2;k<2+tl;k++)topic+=String.fromCharCode(p[k]);
      for(k=o;k<p.length&&k<o+40;k++)msg+=String.fromCharCode(p[k]);
      got(topic,msg)}
  }
  /* qos 1 asks the relay to confirm it has the message */
  S.send=function(topic,msg,retain,qos){
    return new Promise(function(ok){
      if(!S.up)return ok(false);
      var body=str(topic),id=0,i;
      if(qos){id=S.pid=S.pid%65000+1;body.push(id>>8,id&255)}
      for(i=0;i<msg.length;i++)body.push(msg.charCodeAt(i)&255);
      if(qos){S.wait[id]=ok;setTimeout(function(){if(S.wait[id]){delete S.wait[id];ok(false)}},5000)}
      try{S.ws.send(pkt(0x30|(qos?2:0)|(retain?1:0),body));if(!qos)ok(true)}catch(_){if(qos)delete S.wait[id];ok(false)}
    });
  };
  S.close=function(){S.dead=true;clearInterval(S.ping);try{S.ws.close()}catch(_){}};
  open();return S;
}
function connect(){if(!socks.length&&root.WebSocket&&phase()!=='closed')socks=RELAYS.map(link)}
function close(){socks.forEach(function(S){S.close()});socks=[]}
function whenUp(ms){
  return new Promise(function(ok){
    var t0=Date.now();
    (function look(){if(socks.some(function(S){return S.up})||Date.now()-t0>ms)ok();else setTimeout(look,120)})();
  });
}
function topicOf(r){return BASE+'/c/'+r.code.slice(0,4)}
function publish(r,t){
  var msg=r.code+' '+Math.floor(t);
  return Promise.all(socks.map(function(S){return S.send(topicOf(r),msg,true,1)})).then(function(a){return a.some(Boolean)});
}
/* each device repeats its own best time when it joins, and when another device joins, so nobody misses it */
function best(){if(quiet)return null;var m=mine(),r=m&&readCode(m.code);return r?{r:r,t:m.t>1?m.t:nowS()}:null}
function say(){
  var b=best();if(!b||nowS()-lastSay<20)return;
  lastSay=nowS();
  setTimeout(function(){publish(b.r,b.t)},300+Math.random()*2200);
}
/* anonymous play counts: each device keeps one line per day, "starts,finishes", under a random number. Nothing personal. */
var plays={};
function day(){var d=new Date();return d.getUTCFullYear()*10000+(d.getUTCMonth()+1)*100+d.getUTCDate()}
function ping(done){
  if(quiet)return;
  var dev=store('bt_dev');if(!dev){dev=Math.random().toString(36).slice(2,9);store('bt_dev',dev)}
  var k='bt_n_'+day(),v=(store(k)||'0,0').split(','),a=Math.min(999,(+v[0]||0)+(done?0:1)),b=Math.min(999,(+v[1]||0)+(done?1:0));
  store(k,a+','+b);connect();
  whenUp(8000).then(function(){socks.forEach(function(S){S.send(BASE+'/n/'+day()+'/'+dev,a+','+b,true,0)})});
}
function got(topic,msg){
  var k=topic.slice(BASE.length+1),n=/^n\/(\d{8})\/([a-z0-9]{3,8})$/.exec(k);
  if(n){var q=/^(\d{1,3}),(\d{1,3})$/.exec(msg);if(q){(plays[n[1]]=plays[n[1]]||{})[n[2]]=[+q[1],+q[2]]}return}
  if(k==='hello'){if(msg!==ME)say();return}
  if(k.slice(0,2)!=='c/'||phase()==='closed')return;
  var m=/^([0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{3}) (\d{9,11})$/.exec(msg);
  if(!m||m[1].slice(0,4)!==k.slice(2))return;
  if(add(m[1],Math.min(+m[2],nowS())))changed();
}
function changed(){clearTimeout(chT);chT=setTimeout(function(){cbs.forEach(function(cb){try{cb()}catch(_){}});news()},160)}

var ROOT='';
try{ROOT=document.currentScript.src.replace(/board\.js.*$/,'')}catch(_){}
function load(){
  var nop=function(){};
  connect();
  var a=fetch(ROOT+'leaderboard.json?'+Math.floor(Date.now()/6e4),{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){block(j.blocked);(j.entries||[]).forEach(function(e){add(e.code,e.t)})}).catch(nop);
  var b=loaded||!socks.length?Promise.resolve():whenUp(4500).then(function(){return new Promise(function(ok){setTimeout(ok,800)})});
  return Promise.all([a,b]).then(function(){var first=!loaded;loaded=true;news();if(first)hush=Date.now()+5000;return top(5)});
}
/* resolves true once a relay confirms it has the time */
function post(code){
  var now=nowS(),r=readCode(code);
  if(phase(now)==='closed'||!r||!add(code,now))return Promise.resolve(false);
  lastSay=now;connect();
  return whenUp(6000).then(function(){return publish(r,now)});
}
function live(cb){if(cb)cbs.push(cb);connect()}
if(!quiet){var gap=(OPEN-nowS())*1000;if(gap>0&&gap<2e9)setTimeout(changed,gap+600)}

/* ---------- a note to everyone on the site when a new captain reaches the top 5 ---------- */
function note(s){
  if(quiet||/[?&](embed|demo)=/.test(location.search))return;
  var d=document.getElementById('btNote');
  if(!d){d=document.createElement('div');d.id='btNote';d.setAttribute('role','status');
    d.style.cssText='position:fixed;left:50%;top:12px;transform:translate(-50%,-160%);z-index:99999;width:max-content;max-width:min(92vw,430px);padding:10px 16px;border-radius:16px;background:#ffd23f;color:#0d2a52;border:3px solid #0d2a52;box-shadow:0 5px 0 #0d2a52,0 12px 26px rgba(0,0,0,.3);font:400 15px/1.3 "Titan One","Arial Rounded MT Bold",system-ui,sans-serif;text-align:center;transition:transform .4s cubic-bezier(.2,1.3,.4,1);pointer-events:none';
    document.body.appendChild(d)}
  d.textContent=s;void d.offsetWidth;d.style.transform='translate(-50%,0)';
  clearTimeout(note.t);note.t=setTimeout(function(){d.style.transform='translate(-50%,-160%)'},7000);
}
function news(){
  if(quiet||!loaded)return;
  var rows=top(5),p=phase(),me=mine(),ids=rows.map(function(e){return e.id}),old=null,s='';
  try{old=JSON.parse(store('bt_seen')||'null')}catch(_){}
  store('bt_seen',JSON.stringify({p:p,ids:ids}));
  if(!old||old.p!==p||!old.ids||p==='closed')return;
  var fresh=rows.filter(function(e){return old.ids.indexOf(e.id)<0&&!(me&&e.id===me.id)});
  if(fresh.length){var e=fresh[0];s='New captain on the board! '+e.name+', '+fmt(e.cs)+', is #'+(ids.indexOf(e.id)+1)+'.'}
  else if(rows.length&&old.ids.length&&ids[0]!==old.ids[0]&&!(me&&ids[0]===me.id))s='New leader! '+rows[0].name+', '+fmt(rows[0].cs)+'.';
  if(!s||Date.now()<hush)return;
  if(me){var r=ids.indexOf(me.id);s+=r>=0?' You are #'+(r+1)+'.':old.ids.indexOf(me.id)>=0?' You are out of the top 5. Race again!':''}
  note(s);
}
function render(ol,rows,me){
  while(ol.firstChild)ol.removeChild(ol.firstChild);
  if(!rows.length){var li=document.createElement('li');li.className='none';li.textContent='No times yet. Be the first captain on the board!';ol.appendChild(li);return}
  rows.forEach(function(e,i){
    var li=document.createElement('li'),a=document.createElement('i'),b=document.createElement('span'),c=document.createElement('b');
    a.textContent=i+1;b.textContent=e.name+(e.id===me?' (you)':'');c.textContent=fmt(e.cs);
    if(e.id===me)li.className='me';
    li.appendChild(a);li.appendChild(b);li.appendChild(c);ol.appendChild(li);
  });
}
root.BT={BASE:BASE,RELAYS:RELAYS,MIN:MIN,MAX:MAX,fmt:fmt,OPEN:OPEN,CLOSE:CLOSE,NAMES:NAMES,capName:capName,makeCode:makeCode,readCode:readCode,add:add,top:top,entries:entries,block:block,phase:phase,mine:mine,setMine:setMine,ping:ping,plays:plays,load:load,post:post,live:live,connect:connect,close:close,whenUp:whenUp,note:note,render:render,label:label};
})(typeof window!=='undefined'?window:globalThis);
