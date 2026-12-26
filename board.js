/* Bõte Tales live scoreboard.
   A score travels as a Captain Code: boat-name number + score + check letters. Nothing personal is sent.
   Live scores are carried by the public message service ntfy.sh and archived into leaderboard.json. */
(function(root){
'use strict';
var TOPIC='botetales-cup2-5d93e808', NT='https://ntfy.sh/'+TOPIC, MIN=100, MAX=6500; /* times in hundredths of a second */
var OPEN=Date.parse('2026-12-26T10:00:00-05:00')/1000, CLOSE=Date.parse('2027-01-01T00:00:00-05:00')/1000;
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
var all={}, blocked={};
function add(code,t){
  var r=readCode(code);t=+t||0;
  if(!r||r.cs<MIN||r.cs>MAX||!t)return false;
  if(all[r.code]&&all[r.code]<=t)return false;
  all[r.code]=t;return true;
}
function phase(now){now=now||Date.now()/1000;return now<OPEN?'practice':now<=CLOSE?'open':'closed'}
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
function lines(txt){String(txt).split('\n').forEach(function(l){if(!l)return;try{var m=JSON.parse(l);if(m.event==='message')add(m.message,m.time)}catch(_){}})}
var ROOT='';
try{ROOT=document.currentScript.src.replace(/board\.js.*$/,'')}catch(_){}
function load(){
  var nop=function(){};
  var a=fetch(ROOT+'leaderboard.json?'+Math.floor(Date.now()/6e4),{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){block(j.blocked);(j.entries||[]).forEach(function(e){add(e.code,e.t)})}).catch(nop);
  var b=fetch(NT+'/json?poll=1&since=12h').then(function(r){return r.text()}).then(lines).catch(nop);
  return Promise.all([a,b]).then(function(){return top(5)});
}
function post(code){
  var now=Date.now()/1000;
  if(phase(now)==='closed'||!add(code,now))return Promise.resolve(false);
  return fetch(NT,{method:'POST',body:readCode(code).code,keepalive:true}).then(function(r){return r.ok}).catch(function(){return false});
}
var es=null;
function live(cb){
  if(es||typeof EventSource==='undefined')return;
  try{es=new EventSource(NT+'/sse');es.onmessage=function(e){try{var m=JSON.parse(e.data);if(m.event==='message'&&add(m.message,m.time)&&cb)cb()}catch(_){}}}catch(_){}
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
function fmt(cs){return (cs/100).toFixed(2)+' s'}
function label(){var p=phase();return p==='practice'?'Practice board':p==='open'?'Live':'Final board'}
root.BT={TOPIC:TOPIC,NT:NT,MIN:MIN,MAX:MAX,fmt:fmt,OPEN:OPEN,CLOSE:CLOSE,NAMES:NAMES,capName:capName,makeCode:makeCode,readCode:readCode,add:add,top:top,entries:entries,block:block,lines:lines,phase:phase,load:load,post:post,live:live,render:render,label:label};
})(typeof window!=='undefined'?window:globalThis);
