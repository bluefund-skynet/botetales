# Builds the botetales.com static site into /home/claude/site (index.html, sitemap.xml, robots.txt)
import html, json
SITE = 'https://botetales.com'
YT_CHANNEL = 'https://www.youtube.com/@Botetales'
IG = 'https://www.instagram.com/botetales/'
TT = 'https://www.tiktok.com/@botentales'
FB = 'https://www.facebook.com/profile.php?id=61585699161609'
KNU_LIVE = False   # flip to True after the Knũ story has finished posting (Thu Dec 17, 6 pm), then rebuild and push
XMAS = True        # Christmas dressing: lights, snow, Santa hat. Set False in January and rebuild.
TODAY = '2026-12-16'
E = html.escape
# (number, name, picture, line, live)
CHAPTERS = [(1, 'Knũ', 'img/crew-knu.jpg', 'Born from a Mother Tree. Small, brave and learning to float.', True),
            (2, 'Bõte', 'img/crew-bote.jpg', 'All grown up and a bit lonely, until wise old Dõc lends a rope.', False),
            (3, 'Yãt', 'img/crew-yat.jpg', 'Fast, shiny and full of frens. Still Bõte underneath.', False),
            (4, 'Tũg', 'img/crew-tug.jpg', 'The wise helper of the bay, who shows that everyone wins.', False)]
FULL = [('chapter-1-knu', 'chapter-1-knu', 'Knũ · Chapter 1', 'PT3M0S', 'Knũ, Chapter 1 of Bõte Tales (Bote Tales): a little canoe born from a Mother Tree learns to float and dreams of becoming a boat. Full-length sing-along cartoon for kids.'),
        ('doc-full', 'doc-full', 'Dõc · the full song', 'PT2M23S', 'Dõc, a Bõte Tales (Bote Tales) sing-along: steady old Dõc the dock keeps little Bõte the boat safe through the storm. Full-length kids song video.')]
KNU = [('knu-00', 'knu-00-once-upon-a-bote', 'Once upon a Bõte'), ('knu-01', 'knu-01-the-tree', '1 · The Tree'), ('knu-02', 'knu-02-learning-to-float', '2 · Learning to Float'),
       ('knu-03', 'knu-03-night-river', '3 · Night River'), ('knu-04', 'knu-04-golden-paddle', '4 · Golden Paddle'), ('knu-05', 'knu-05-the-waterfall', '5 · The Waterfall'),
       ('knu-06', 'knu-06-remembering-the-tree', '6 · Remembering the Tree'), ('knu-07', 'knu-07-dolphins', '7 · Dolphins'), ('knu-08', 'knu-08-the-storm', '8 · The Storm'),
       ('knu-09', 'knu-09-the-ocean', '9 · The Ocean'), ('knu-10', 'knu-10-good-night-knu', 'Good night, Knũ')]
DOC = [('doc-1', 'doc-1-meet-doc', '1 · Meet Dõc'), ('doc-2', 'doc-2-the-storm', '2 · The Storm'), ('doc-3', 'doc-3-the-rescue', '3 · The Rescue'), ('doc-4', 'doc-4-always-there', '4 · Always There')]
BOTE = [('bote-1', 'bote-1-set-the-pace', 'Set the Pace'), ('bote-2', 'bote-2-chase', 'Chase'), ('bote-3', 'bote-3-bote-and-frens', 'Bõte and Frens'), ('bote-4', 'bote-4-it-was-me', 'It Was Me')]
YT_VIDEOS = [('r8E10Z-EWT8', 'Bote Tales - Rainbow Reef Rush'), ('T2n_2byWlMM', 'Lune'), ('XtsG_0CjsTU', 'Sun Shining, Ropes untied'), ('je7-y0DqvCA', 'Earth Day - Bote Tales'), ('kgi-xiHr1HI', 'Para Bolympics 2026'),
  ('5KHn52Biqak', 'Para Bolympics'), ('9IdwlNSNpOM', 'U-K-2'), ('5CiFZjNgNdI', 'BoLympic Hockey'), ('du9VSV86adI', 'Bolympics'), ('eLX1tAWdybo', 'B-Olympic Tales'), ('aMLRnd9g8Yw', 'Sneak Peak - Bote The Movie'),
  ('sR1sSVQjBWI', 'Bote Tales - The Movie (sneak)'), ('x85UjsYZgCY', 'Toronto Bote Show Jan 17 - 25'), ('deC9D9dizSI', 'Bote Amigos'), ('zLEfjZpQLPI', "Bote 'N Friends"), ('05mYupBZf5U', 'Bote Tales')]
YT_SHORTS = [('SyLvLlkfw8c', 'Bote Tales - Switch Got Us'), ('4A-pYAjTyEE', 'Bote Tales - Glitch Got Us'), ('-zf9NggSZao', 'Mother Tree'), ('uTdDVxgI_2g', 'Happy Mothers Day'), ('qDm16rJ6WBI', 'Canada 3'),
  ('J0hiSkzH9Bg', 'Bolympic Village'), ('1phpxAAS2uY', 'BoLympics'), ('z_U632Sx8aQ', 'Super Bote'), ('ZqjQFN3OGvM', 'Beach Tales'), ('N1Ak8hjPJo4', 'Bubs Bote'), ('ZdC-Xkpo-HA', 'Bote & Frens'), ('VjzZZqUSwLA', 'Botes Best Mate')]

INDEXNOW_KEY = '1c671962fcc248f3ce1c49bbf53c1aae'
_S1 = ["Dõc isn't going nowhere"]
_S2 = ["A pier that ain't shiftin", "armour from storms we fear", "Dõc holdin steady,", "so we won't disappear."]
_S3 = ["Ribcage of the harbour", "armour for the bay", "Dõc ensures we all", "live another day"]
_S4 = ["A friend in need,", "Dõc always near", "ropes keep us tight", "Dõc won't disappear."]
_S5 = ["A finger in the water", "journeys start here", "a friend to what floats", "with a name Dõc", "medicine, not a man", "wood set in the water", "a crib in the sand,", "connecting liquid to land"]
_S6 = ["From hell or high water,", "soon to see suns glare", "that's because forever", "Dõc is always there"]
DOC_LYRICS = [_S1, _S2, _S3, _S4, _S5, _S1, _S2, _S3, _S4, _S6, _S5, _S1, _S2, _S3, _S4, _S6, ["A finger in the water", "journeys start here", "a friend to what floats", "with a name Dõc", "medicine..."]]
def reel(rid, items, label, playall=True):
    first = items[0]
    lis = ''.join(f'<li><button type="button" class="part" data-src="media/{v}.mp4" data-poster="img/{t}.jpg"{" aria-current=\"true\"" if i == 0 else ""}><img src="img/{t}.jpg" alt="" width="90" height="160" loading="lazy"><span>{E(n)}</span></button></li>' for i, (t, v, n) in enumerate(items))
    pa = '<button type="button" class="btn btn-sun playall">Play all in order</button>' if playall else ''
    return f'''<div class="reel" id="{rid}">
  <div class="screen"><video controls playsinline preload="none" poster="img/{first[0]}.jpg" src="media/{first[1]}.mp4" aria-label="{E(label)}"></video></div>
  <div class="reel-side">
    <p class="now"><span class="now-k">Now showing</span> <strong class="now-t">{E(first[2])}</strong></p>
    <ol class="parts">{lis}</ol>
    {pa}
  </div>
</div>'''
def yt_row(items, cls):
    return '<ul class="yt-row ' + cls + '">' + ''.join(f'<li><button type="button" class="yt" data-id="{i}" aria-label="Play {E(t)}"><img src="https://i.ytimg.com/vi/{i}/hqdefault.jpg" alt="" loading="lazy"><span class="yt-play" aria-hidden="true"></span></button><p>{E(t)}</p></li>' for i, t in items) + '</ul>'
def chapter(c):
    n, name, img, line, live = c
    btn = (f'<button type="button" class="btn btn-red playch" data-ch="0">Watch Chapter {n}</button>' if live
           else f'<p class="soon-tag">Coming soon</p><a class="btn btn-foam" href="{IG}">Follow to catch it first</a>')
    return f'''<li class="stop{'' if live else ' later'}">
  <div class="stop-pic"><img src="{img}" alt="{E(name)}, chapter {n} of Bõte Tales" width="320" height="400" loading="lazy"><span class="buoy">{n}</span></div>
  <div class="stop-txt"><p class="stop-k">Chapter {n}</p><h3>{E(name)}</h3><p>{E(line)}</p>{btn}</div>
</li>'''
WAVE = '<svg class="wave" viewBox="0 0 1200 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30q75-30 150 0t150 0 150 0 150 0 150 0 150 0 150 0 150 0v30H0z"/></svg>'
KNU_SOON = f'<div class="soon"><img src="img/knu-00.jpg" alt="Grandma opening the big storybook by the fire" width="360" height="640" loading="lazy"><div><p class="soon-k">Docking Thursday evening</p><p class="soon-t">The storybook opens here once all eleven pieces have sailed out on Instagram Stories.</p><p><a class="btn btn-sun" href="{IG}">Watch tonight on Instagram</a></p></div></div>'
# ---- Christmas dressing
BULBS = ''.join(f'<circle cx="{40 + k*80}" cy="{26 + (10 if k % 2 else 0)}" r="9" class="b{k % 4}"/>' for k in range(15))
LIGHTS = f'<svg class="lights" viewBox="0 0 1200 52" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><path d="M0 12q40 16 80 0t80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0" fill="none" stroke="#0d2a52" stroke-width="3"/>{BULBS}</svg>' if XMAS else ''
HAT = '<svg class="hat" viewBox="0 0 120 100" aria-hidden="true"><path d="M14 76C20 34 52 8 86 16c16 4 26 18 28 34l-14-6c-8-10-18-8-22 0l12 34z" fill="#e8432e" stroke="#0d2a52" stroke-width="6" stroke-linejoin="round"/><rect x="4" y="68" width="92" height="24" rx="12" fill="#fff" stroke="#0d2a52" stroke-width="6"/><circle cx="108" cy="54" r="11" fill="#fff" stroke="#0d2a52" stroke-width="6"/></svg>' if XMAS else ''
HOLLY = '<svg class="holly" viewBox="0 0 120 70" aria-hidden="true"><path d="M58 40C40 44 22 38 8 22c14-6 30-6 44 4 2-8 2-8 6 14z" fill="#1f7a4d" stroke="#0d2a52" stroke-width="5" stroke-linejoin="round"/><path d="M62 40c18 4 36-2 50-18-14-6-30-6-44 4-2-8-2-8-6 14z" fill="#1f7a4d" stroke="#0d2a52" stroke-width="5" stroke-linejoin="round"/><circle cx="52" cy="48" r="9" fill="#e8432e" stroke="#0d2a52" stroke-width="4"/><circle cx="68" cy="48" r="9" fill="#e8432e" stroke="#0d2a52" stroke-width="4"/><circle cx="60" cy="58" r="9" fill="#e8432e" stroke="#0d2a52" stroke-width="4"/></svg>' if XMAS else ''
XMAS_CSS = '''
.hero{{background:linear-gradient(#123a6b 0,#1d5a94 62%,var(--water) 62%)}}
.hero .say{{color:var(--foam)}}
.hero::before{{content:"";position:absolute;inset:0 0 38% 0;pointer-events:none;background-image:radial-gradient(circle,#fff 0 2.5px,transparent 3px),radial-gradient(circle,rgba(255,255,255,.8) 0 1.8px,transparent 2.4px),radial-gradient(circle,rgba(255,255,255,.6) 0 3.2px,transparent 3.8px);background-size:130px 130px,90px 90px,210px 210px;background-position:0 0,40px 60px,90px 20px;animation:snow 14s linear infinite}}
@keyframes snow{{to{{background-position:0 390px,40px 330px,90px 440px}}}}
.lights{{position:absolute;left:0;top:0;width:100%;height:52px}}
.lights circle{{stroke:#0d2a52;stroke-width:3;animation:twinkle 2.4s ease-in-out infinite}}
.lights .b0{{fill:#e8432e}}.lights .b1{{fill:#ffd23f;animation-delay:-.6s}}.lights .b2{{fill:#35b36b;animation-delay:-1.2s}}.lights .b3{{fill:#3fb6d8;animation-delay:-1.8s}}
@keyframes twinkle{{50%{{opacity:.45}}}}
.hero h1{{position:relative;display:inline-block}}
.hat{{position:absolute;left:-.16em;top:-.36em;width:.86em;rotate:-16deg}}
.merry{{display:inline-flex;align-items:center;gap:10px;background:var(--buoy);color:#fff;font:900 1rem/1.1 var(--body);padding:9px 16px 9px 10px;border-radius:999px;border:4px solid var(--navy);box-shadow:0 5px 0 var(--pine);margin-top:26px;rotate:-2deg}}
.holly{{width:54px;height:auto;flex:none}}
.screen{{box-shadow:0 10px 0 var(--buoy)}}
.stop:nth-child(odd){{box-shadow:0 8px 0 var(--pine)}}.stop:nth-child(even){{box-shadow:0 8px 0 var(--buoy)}}
.lives a{{border-color:var(--pine)}}
.fren{{background-image:radial-gradient(circle,rgba(255,255,255,.55) 0 2px,transparent 2.6px),radial-gradient(circle,rgba(255,255,255,.35) 0 3px,transparent 3.6px);background-size:120px 120px,190px 190px;background-position:10px 20px,70px 90px}}
@media (max-width:760px){{.hero{{background:linear-gradient(#123a6b 0,#1d5a94 78%,var(--water) 78%)}}.hero::before{{inset:0 0 22% 0}}}}
'''.replace('{{', '{').replace('}}', '}') if XMAS else ''
desc = "Bõte Tales (Bote Tales) is a sing-along cartoon for kids about Knũ, a little canoe who grows into Bõte the boat, Yãt the yacht and Tũg the tug. Watch Chapter 1 and the Dõc story free."
ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Bõte Tales", "alternateName": ["Bote Tales", "Boat Tales"], "url": SITE + "/", "description": desc, "inLanguage": "en"},
      {"@context": "https://schema.org", "@type": "Organization", "name": "Bõte Tales", "alternateName": "Bote Tales", "url": SITE + "/", "logo": SITE + "/img/icon-512.png", "sameAs": [YT_CHANNEL, IG, TT, FB]},
      {"@context": "https://schema.org", "@type": "CreativeWorkSeries", "name": "Bõte Tales", "alternateName": "Bote Tales", "url": SITE + "/", "genre": ["Children's animation", "Kids songs"], "audience": {"@type": "PeopleAudience", "suggestedMinAge": 2, "suggestedMaxAge": 8}, "description": desc, "image": SITE + "/img/og.jpg"}]
for t, v, n, dur, d in FULL:
    ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": "Bõte Tales: " + n.replace(' · ', ', '), "description": d, "thumbnailUrl": [f"{SITE}/img/{t}.jpg"], "uploadDate": TODAY + "T06:00:00-05:00", "duration": dur, "contentUrl": f"{SITE}/media/{v}.mp4", "embedUrl": SITE + "/#watch", "isFamilyFriendly": True})
LD = '\n'.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
TUNE_SRC = r"""
<button id="tune-btn" class="tune" type="button" aria-pressed="true" aria-label="Background music">&#9835;</button>
<audio id="tune" loop preload="none" src="PREFIXmedia/pauper-c.mp3"></audio>
<style>
.tune{position:fixed;left:14px;bottom:14px;z-index:60;width:50px;height:50px;border-radius:50%;border:4px solid #0d2a52;background:#ffd23f;color:#0d2a52;font:900 1.45rem/1 system-ui,sans-serif;box-shadow:0 4px 0 #0d2a52;cursor:pointer;padding:0}
.tune.off{background:#fff8ea}
.tune.off::after{content:"";position:absolute;left:7px;right:7px;top:calc(50% - 2px);border-top:4px solid #e8432e;transform:rotate(-45deg)}
.tune:active{transform:translateY(3px);box-shadow:0 1px 0 #0d2a52}
</style>
<script>
/* Faint background tune ("Pauper @ C"). It waits for the first tap, steps aside for any video, and the button mutes it. */
(function(){
  var a=document.getElementById('tune'),b=document.getElementById('tune-btn'),want=true,yt=false,fade=0,MAX=.9;
  try{if(localStorage.getItem('bt_tune')==='off')want=false}catch(e){}
  function ui(){b.setAttribute('aria-pressed',want?'true':'false');b.classList.toggle('off',!want);b.title=want?'Music on: tap to mute':'Music off: tap to play'}
  function videoOn(){var v=document.querySelectorAll('video');for(var i=0;i<v.length;i++)if(!v[i].paused&&!v[i].ended)return true;return yt}
  function ramp(t,done){clearInterval(fade);fade=setInterval(function(){var d=t-a.volume;if(Math.abs(d)<.03){try{a.volume=t}catch(e){}clearInterval(fade);if(done)done()}else{try{a.volume=Math.max(0,Math.min(1,a.volume+(d>0?.02:-.06)))}catch(e){clearInterval(fade);if(done)done()}}},40)}
  function sync(){
    var should=want&&!document.hidden&&!videoOn();
    if(should){if(a.paused){try{a.volume=0}catch(e){}var p=a.play();if(p&&p.catch)p.catch(function(){})}ramp(MAX)}
    else if(!a.paused){ramp(0,function(){a.pause()})}
  }
  b.addEventListener('click',function(e){e.stopPropagation();want=!want;if(want)yt=false;try{localStorage.setItem('bt_tune',want?'on':'off')}catch(x){}ui();sync()});
  function first(){['click','touchend','keydown'].forEach(function(n){document.removeEventListener(n,first,true)});sync()}
  ['click','touchend','keydown'].forEach(function(n){document.addEventListener(n,first,true)});
  ['play','playing','pause','ended'].forEach(function(n){document.addEventListener(n,function(e){if(e.target!==a)sync()},true)});
  document.addEventListener('visibilitychange',sync);
  new MutationObserver(function(){if(!yt&&document.querySelector('iframe[src*="youtube"]')){yt=true;sync()}}).observe(document.body,{childList:true,subtree:true});
  ui();
})();
</script>
"""
def TUNE(prefix):
    return TUNE_SRC.replace('PREFIX', prefix)

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bõte Tales | Sing-along boat cartoons for kids (Bote Tales)</title>
<meta name="claude:search" content="Bõte Tales is the home page of an animated children's series about a little canoe called Knũ who grows into a boat, a yacht and a harbour tug. Visitors watch the full Knũ chapter, the Dõc song and short clips, see which chapters are coming soon and share the page with a friend. Bright, playful kids' site with a Christmas look, chunky lettering and video playlists.">
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}/">
<meta name="theme-color" content="#123a6b">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bõte Tales">
<meta property="og:url" content="{SITE}/">
<meta property="og:title" content="Bõte Tales | Sing-along boat cartoons for kids">
<meta property="og:description" content="A little Knũ with a big dream. Watch Chapter 1 and the Dõc story, free.">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Bõte Tales | Sing-along boat cartoons for kids">
<meta name="twitter:description" content="A little Knũ with a big dream. Watch Chapter 1 and the Dõc story, free.">
<meta name="twitter:image" content="{SITE}/img/og.jpg">
<link rel="icon" type="image/png" sizes="192x192" href="img/icon-192.png">
<link rel="apple-touch-icon" href="img/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Titan+One&family=Nunito:wght@500;700;900&display=swap" rel="stylesheet">
{LD}
<style>
/* Plan: one bright harbour world, single theme. Chunky display lettering from the cartoons, a river of four chapter stops, video playlists. Christmas dressing is switchable. */
:root{{--navy:#0d2a52;--water:#3fb6d8;--deep:#2f9fc6;--sun:#ffd23f;--buoy:#e8432e;--foam:#fff8ea;--sky:#bfe6f2;--wood:#a5693a;--pine:#1f7a4d;
--display:"Titan One","Arial Rounded MT Bold","Trebuchet MS",sans-serif;--body:"Nunito","Trebuchet MS",system-ui,sans-serif;color-scheme:light}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--foam);color:var(--navy);font:500 18px/1.55 var(--body)}}
img,video,svg{{max-width:100%;display:block}}h1,h2,h3{{font-family:var(--display);font-weight:400;line-height:1.05;margin:0;text-wrap:balance}}p{{margin:0}}
.wrap{{width:min(1080px,100% - 36px);margin-inline:auto}}
.btn{{display:inline-block;font:900 1rem/1 var(--body);padding:15px 22px;border-radius:999px;border:4px solid var(--navy);color:var(--navy);text-decoration:none;cursor:pointer;box-shadow:0 5px 0 var(--navy);transition:transform .12s,box-shadow .12s}}
.btn:hover{{transform:translateY(-2px);box-shadow:0 7px 0 var(--navy)}}.btn:active{{transform:translateY(4px);box-shadow:0 1px 0 var(--navy)}}
.btn-sun{{background:var(--sun)}}.btn-red{{background:var(--buoy);color:#fff}}.btn-foam{{background:#fff}}
:focus-visible{{outline:4px solid var(--buoy);outline-offset:3px}}
.wave{{width:100%;height:44px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}html{{scroll-behavior:auto}}}}
</style>
</head>
<body>

<style>
.hero{{position:relative;background:linear-gradient(var(--sky) 0 62%,var(--water) 62%);padding:{'64px' if XMAS else '34px'} 0 0;overflow:hidden}}
.hero-in{{position:relative;display:grid;grid-template-columns:1.05fr .95fr;gap:28px;align-items:center}}
.hero h1{{font-size:clamp(3.4rem,13vw,7.4rem);color:var(--sun);-webkit-text-stroke:5px var(--navy);paint-order:stroke fill;text-shadow:0 8px 0 var(--navy);letter-spacing:.01em;transform:rotate(-3deg);margin:6px 0 22px}}
.hero .say{{font-size:clamp(1.15rem,3.6vw,1.5rem);font-weight:700;max-width:26ch}}
.hero .go{{display:flex;flex-wrap:wrap;gap:14px;margin:24px 0 30px}}
.cards{{position:relative;height:clamp(300px,60vw,460px)}}
.cards figure{{position:absolute;margin:0;width:46%;border:6px solid #fff;border-radius:22px;overflow:hidden;box-shadow:0 10px 0 rgba(13,42,82,.25);animation:bob 5s ease-in-out infinite}}
.cards figure:nth-child(1){{left:2%;top:16%;rotate:-7deg;z-index:2}}.cards figure:nth-child(2){{left:30%;top:0;rotate:3deg;animation-delay:-1.6s;z-index:3;width:50%}}.cards figure:nth-child(3){{right:0;top:24%;rotate:8deg;animation-delay:-3.1s;z-index:1}}
.cards img{{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover}}
.cards figcaption{{position:absolute;left:0;right:0;bottom:0;padding:8px 0 6px;text-align:center;font:400 1.25rem var(--display);color:#fff;background:linear-gradient(transparent,rgba(13,42,82,.85))}}
@keyframes bob{{50%{{translate:0 -12px}}}}
.hero .wave{{position:relative;fill:var(--foam);margin-top:-6px}}
@media (max-width:760px){{.hero-in{{grid-template-columns:1fr;gap:6px}}.hero{{background:linear-gradient(var(--sky) 0 78%,var(--water) 78%)}}
.cards{{height:auto;display:flex;justify-content:center;padding:0 6px 30px}}.cards figure,.cards figure:nth-child(2){{position:static;width:36%;margin:0 -2.5%}}.cards figure:nth-child(2){{margin-top:-14px}}}}
{XMAS_CSS}
</style>
<header class="hero">
  {LIGHTS}
  <div class="wrap hero-in">
    <div>
      <h1>{HAT}Bõte Tales</h1>
      <p class="say">A little Knũ with a big dream. Sing along as Knũ grows into a Bõte, a Yãt and a mighty Tũg.</p>
      {'<p class="merry">' + HOLLY + 'Merry Christmas, captains! The Knũ storybook opens this week.</p>' if XMAS else ''}
      <p class="go"><a class="btn btn-sun" href="#watch">Start the story</a> <a class="btn btn-red" href="play/">Play: drive Bõte</a> <button type="button" class="btn btn-foam share">Share with a fren</button></p>
    </div>
    <div class="cards">
      <figure><img src="img/crew-knu.jpg" alt="Knũ, a smiling little canoe holding a golden paddle" width="640" height="800"><figcaption>Knũ</figcaption></figure>
      <figure><img src="img/crew-bote.jpg" alt="Bõte, a blue boat in a flat cap, with Dõc waving behind" width="640" height="800"><figcaption>Bõte</figcaption></figure>
      <figure><img src="img/crew-yat.jpg" alt="Yãt, a sleek speedboat in a neon harbour" width="640" height="800"><figcaption>Yãt</figcaption></figure>
    </div>
  </div>
  {WAVE}
</header>

<style>
section{{padding:54px 0}}
.head{{margin-bottom:26px}}.head h2{{font-size:clamp(2.1rem,7vw,3.4rem);color:var(--navy)}}.head p{{font-weight:700;margin-top:8px;max-width:52ch}}
.lives{{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px;font-weight:900;font-size:.9rem;align-items:center}}
.lives a{{color:var(--navy);background:#fff;border:3px solid var(--navy);border-radius:999px;padding:4px 12px;text-decoration:none}}
.reel{{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:26px;align-items:start}}
.screen{{border:7px solid var(--navy);border-radius:28px;overflow:hidden;background:var(--navy);box-shadow:0 10px 0 var(--sun);aspect-ratio:9/16}}
.screen video{{width:100%;height:100%;object-fit:cover}}
.reel-side{{min-width:0}}
.now{{font-size:1.15rem;margin-bottom:14px}}.now-k{{font-weight:900;color:var(--buoy);text-transform:uppercase;font-size:.85rem;letter-spacing:.06em;display:block}}.now-t{{font:400 1.7rem var(--display)}}
.parts{{list-style:none;margin:0 0 18px;padding:4px 2px 12px;display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:12px}}
.part{{width:100%;background:#fff;border:4px solid var(--navy);border-radius:16px;padding:0;overflow:hidden;cursor:pointer;font:900 .82rem/1.2 var(--body);color:var(--navy);text-align:left}}
.part img{{width:100%;height:auto;aspect-ratio:9/13;object-fit:cover}}.part span{{display:block;padding:7px 8px 9px}}
.part[aria-current="true"]{{background:var(--sun);box-shadow:0 5px 0 var(--buoy);translate:0 -3px}}
.lyr{{margin-top:22px}}
.soon{{display:grid;grid-template-columns:200px minmax(0,1fr);gap:24px;align-items:center;background:#fff;border:5px solid var(--navy);border-radius:26px;padding:18px;box-shadow:0 8px 0 var(--sun);max-width:720px}}.soon img{{border-radius:16px;border:4px solid var(--navy);width:100%;height:auto}}.soon-k{{font:400 1.9rem var(--display);color:var(--buoy)}}.soon-t{{font-weight:700;margin:8px 0 18px}}
@media (max-width:560px){{.soon{{grid-template-columns:110px minmax(0,1fr);gap:14px;padding:12px}}.soon-k{{font-size:1.4rem}}}}
@media (max-width:760px){{.reel{{grid-template-columns:1fr}}.screen{{width:min(100%,330px);margin-inline:auto}}
.parts{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:10px}}.parts li{{flex:0 0 104px;scroll-snap-align:start}}}}
</style>
<section id="watch">
  <div class="wrap">
    <div class="head"><h2>Watch the full stories</h2><p>Two whole sing-alongs, start to finish: Knũ's first chapter and the song of steady old Dõc.</p></div>
    {reel("reel-full", [x[:3] for x in FULL], "Full-length Bõte Tales videos", playall=False)}
    <p class="lyr"><a class="btn btn-foam" href="lyrics/knu/">Sing along: Knũ lyrics</a> <a class="btn btn-foam" href="lyrics/doc/">Sing along: Dõc lyrics</a></p>
  </div>
</section>

<section id="story" style="padding-top:10px">
  <div class="wrap">
    <div class="head"><h2>Story time: Knũ</h2><p>Grandma opens the big book, and Chapter 1 begins. Watch all eleven pieces in order, from the Mother Tree to the open ocean.</p>
    <p class="lives">Lives on <a href="{IG}">Instagram Stories</a></p></div>
    {reel('reel-knu', KNU, 'Knũ, Chapter 1 story') if KNU_LIVE else KNU_SOON}
  </div>
</section>

<style>
.journey{{background:var(--water);color:var(--navy);position:relative}}
.journey .wave.top{{fill:var(--water);position:absolute;left:0;top:-43px}}
.journey .head h2{{color:#fff;-webkit-text-stroke:4px var(--navy);paint-order:stroke fill;text-shadow:0 5px 0 var(--navy)}}
.stops{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px 30px}}
.stop{{display:grid;grid-template-columns:150px minmax(0,1fr);gap:18px;align-items:center;background:var(--foam);border:5px solid var(--navy);border-radius:26px;padding:16px;box-shadow:0 8px 0 var(--navy)}}
.stop:nth-child(even){{rotate:.6deg}}.stop:nth-child(odd){{rotate:-.6deg}}
.stop-pic{{position:relative}}.stop-pic img{{border-radius:18px;border:4px solid var(--navy);width:100%;height:auto;aspect-ratio:4/5;object-fit:cover}}
.later .stop-pic img{{filter:saturate(.55) brightness(.92)}}
.buoy{{position:absolute;left:-14px;top:-14px;width:46px;height:46px;border-radius:50%;background:var(--buoy);color:#fff;border:4px solid var(--navy);display:grid;place-items:center;font:400 1.4rem var(--display)}}
.stop-k{{font-weight:900;color:var(--buoy);text-transform:uppercase;font-size:.82rem;letter-spacing:.06em}}.stop h3{{font-size:2.3rem;margin:2px 0 6px}}.stop-txt .btn{{margin-top:14px;font-size:.9rem;padding:12px 16px}}
.soon-tag{{display:inline-block;margin-top:12px;font:400 1.15rem var(--display);color:var(--navy);background:var(--sun);border:3px solid var(--navy);border-radius:10px;padding:3px 12px;rotate:-2deg}}
.later .stop-txt .btn{{display:block;width:max-content;max-width:100%}}
@media (max-width:860px){{.stops{{grid-template-columns:1fr}}}}@media (max-width:440px){{.stop{{grid-template-columns:104px minmax(0,1fr);padding:12px}}.stop h3{{font-size:1.8rem}}}}
</style>
<section class="journey" id="chapters">
  {WAVE.replace('class="wave"', 'class="wave top"')}
  <div class="wrap">
    <div class="head"><h2>The whole journey</h2><p>Four chapters, four songs, one boat growing up. Chapter 1 is ready to watch, and the next three are on their way.</p></div>
    <ol class="stops">{''.join(chapter(c) for c in CHAPTERS)}</ol>
  </div>
</section>

<section id="doc">
  <div class="wrap">
    <div class="head"><h2>Dõc to the rescue</h2><p>A storm rolls in and Bõte is still out on the bay. Good thing steady old Dõc never goes anywhere.</p>
    <p class="lives">Lives on <a href="{IG}">Instagram</a> <a href="{TT}">TikTok</a> <a href="{YT_CHANNEL}">YouTube Shorts</a></p></div>
    {reel("reel-doc", DOC, "Dõc story in four parts")}
  </div>
</section>

<section id="play" style="padding-top:10px">
  <div class="wrap">
    <div class="head"><h2>Drive Bõte!</h2><p>Start as little Knũ and grab every booster in 15 seconds to grow into Bõte, Yãt and mighty Tũg. Tilt your phone or drag a finger to steer, jump the ramps and hit fire turbo.</p></div>
    <div class="soon"><a href="play/"><img src="img/play-phone.jpg" alt="Bõte the boat racing across the bay with fire turbo, past ramps and boosters" width="360" height="640" loading="lazy"></a><div><p class="soon-k">Beat the clock, grow up!</p><p class="soon-t">Works on phones, tablets and laptops. Free, nothing to install.</p><p><a class="btn btn-red" href="play/">Play now</a></p></div></div>
  </div>
</section>

<section id="clips" style="padding-top:10px">
  <div class="wrap">
    <div class="head"><h2>Quick splashes</h2><p>Four fast sing-along clips from launch week.</p>
    <p class="lives">Lives on <a href="{IG}">Instagram</a> <a href="{TT}">TikTok</a> <a href="{YT_CHANNEL}">YouTube Shorts</a></p></div>
    {reel("reel-bote", BOTE, "Launch week clips")}
  </div>
</section>

<style>
.tube{{padding-top:20px}}.tube h3{{font-size:1.6rem;margin:26px 0 12px}}
.yt-row{{list-style:none;margin:0;padding:6px 2px 16px;display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory}}
.yt-row li{{flex:0 0 250px;scroll-snap-align:start;min-width:0}}.yt-row.tall li{{flex-basis:150px}}
.yt-row p{{font-weight:900;font-size:.9rem;line-height:1.25;margin-top:8px}}
.yt{{position:relative;display:block;width:100%;padding:0;border:4px solid var(--navy);border-radius:18px;overflow:hidden;background:var(--navy);cursor:pointer;aspect-ratio:16/9}}
.tall .yt{{aspect-ratio:9/16}}.yt img,.yt iframe{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border:0}}
.yt-play{{position:absolute;left:50%;top:50%;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;background:var(--buoy);border:4px solid #fff}}
.yt-play::after{{content:"";position:absolute;left:19px;top:12px;border-left:16px solid #fff;border-top:11px solid transparent;border-bottom:11px solid transparent}}
.about{{max-width:70ch;font-weight:700;margin-top:34px}}.about h3{{font-size:1.6rem;margin-bottom:10px}}.about a{{color:var(--navy)}}
</style>
<section class="tube" id="youtube">
  <div class="wrap">
    <div class="head"><h2>More from the channel</h2><p>Songs, sneak peeks and BoLympics from the Bõte Tales YouTube channel.</p>
    <p class="lives">Lives on <a href="{YT_CHANNEL}">YouTube</a></p></div>
    <h3>Videos</h3>
    {yt_row(YT_VIDEOS, "wide")}
    <h3>Shorts</h3>
    {yt_row(YT_SHORTS, "tall")}
    <div class="about"><h3>What is Bõte Tales?</h3>
    <p>Bõte Tales (say it "boat tales", and yes, people also spell it Bote Tales) is a free sing-along cartoon series for kids. It follows one little vessel growing up: Knũ the canoe, Bõte the boat, Yãt the yacht and Tũg the harbour tug, with steady old Dõc the dock always nearby. Every chapter is an original kids song about being brave, making frens and being proud of who you are. New clips sail out on <a href="{IG}">Instagram</a>, <a href="{TT}">TikTok</a> and <a href="{YT_CHANNEL}">YouTube</a>.</p></div>
  </div>
</section>

<style>
.fren{{background-color:var(--navy);color:var(--foam);text-align:left;position:relative;padding-bottom:40px;margin-top:40px}}
.fren .wave.top{{fill:var(--navy);position:absolute;left:0;top:-43px}}
.fren h2{{font-size:clamp(2.2rem,8vw,3.8rem);color:var(--sun)}}.fren p{{font-weight:700;margin:10px 0 22px;max-width:46ch}}
.fren .row{{display:flex;flex-wrap:wrap;gap:14px;align-items:center}}.fren .btn{{border-color:var(--foam);box-shadow:0 5px 0 var(--water)}}.fren .btn-foam{{color:var(--navy)}}
.toast{{min-height:1.6em;margin-top:16px;font-weight:900;color:var(--sun)}}
footer{{background:var(--navy);color:var(--sky);padding:18px 0 34px;font-size:.92rem;font-weight:700;border-top:3px dashed rgba(191,230,242,.35)}}footer a{{color:var(--sun)}}
</style>
<section class="fren" id="share">
  {WAVE.replace('class="wave"', 'class="wave top"')}
  <div class="wrap">
    <h2>Bring a fren aboard</h2>
    <p>Stories are better with a crew. Send Bõte Tales to someone who would sing along, then follow for the next chapter.</p>
    <p class="row"><button type="button" class="btn btn-sun share">Share with a fren</button>
      <a class="btn btn-foam" href="{IG}">Instagram</a>
      <a class="btn btn-foam" href="{YT_CHANNEL}">YouTube</a>
      <a class="btn btn-foam" href="{TT}">TikTok</a>
      <a class="btn btn-foam" href="{FB}">Facebook</a></p>
    <p class="toast" role="status" aria-live="polite"></p>
  </div>
</section>
<footer><div class="wrap">{'Merry Christmas from Knũ, Bõte, Dõc and the whole crew. ' if XMAS else ''}Bõte Tales · <a href="{SITE}">botetales.com</a> · Everyone wins!</div></footer>

<script>
(function(){{
  var SITE='{SITE}';
  document.querySelectorAll('.reel').forEach(function(reel){{
    var video=reel.querySelector('video'),parts=[].slice.call(reel.querySelectorAll('.part')),now=reel.querySelector('.now-t'),i=0;
    function show(k,play){{i=k;var b=parts[k];parts.forEach(function(p){{p.removeAttribute('aria-current')}});b.setAttribute('aria-current','true');
      now.textContent=b.querySelector('span').textContent;video.poster=b.dataset.poster;video.src=b.dataset.src;
      var ol=b.parentNode.parentNode;if(ol.scrollWidth>ol.clientWidth)ol.scrollTo({{left:b.parentNode.offsetLeft-12,behavior:'smooth'}});
      if(play){{var p=video.play();if(p&&p.catch)p.catch(function(){{}})}}}}
    parts.forEach(function(b,k){{b.addEventListener('click',function(){{show(k,true)}})}});
    video.addEventListener('ended',function(){{if(i<parts.length-1)show(i+1,true)}});
    video.addEventListener('play',function(){{document.querySelectorAll('.reel video').forEach(function(v){{if(v!==video)v.pause()}});document.querySelectorAll('.yt iframe').forEach(function(f){{f.remove()}})}});
    var pa=reel.querySelector('.playall');if(pa)pa.addEventListener('click',function(){{show(0,true);reel.scrollIntoView({{behavior:'smooth',block:'start'}})}});
    reel._show=show;
  }});
  document.querySelectorAll('.playch').forEach(function(b){{b.addEventListener('click',function(){{var r=document.getElementById('reel-full');r._show(+b.dataset.ch,true);r.scrollIntoView({{behavior:'smooth',block:'start'}})}})}});
  document.querySelectorAll('.yt').forEach(function(b){{b.addEventListener('click',function(){{if(b.querySelector('iframe'))return;document.querySelectorAll('.reel video').forEach(function(v){{v.pause()}});var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1&rel=0';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=b.getAttribute('aria-label');b.appendChild(f)}})}});
  var toast=document.querySelector('.toast');
  document.querySelectorAll('.share').forEach(function(btn){{btn.addEventListener('click',function(){{
    var d={{title:'Bõte Tales',text:'Come sing along with Knũ and Bõte!',url:SITE}};
    function copy(){{var ok=function(){{toast.textContent='Link copied. Paste it to a fren!'}},no=function(){{toast.textContent='Send your fren to botetales.com'}};
      try{{navigator.clipboard.writeText(SITE).then(ok,no)}}catch(e){{no()}}
      if(!btn.closest('.fren'))document.getElementById('share').scrollIntoView({{behavior:'smooth'}})}}
    if(navigator.share){{navigator.share(d).catch(copy)}}else copy();
  }})}});
}})();
</script>
{TUNE('')}
</body>
</html>
'''
open('/home/claude/site/index.html', 'w', encoding='utf8').write(page)
import os
def lyric_page(slug, name, plain, stanzas, desc, sub, ogd, media):
    ly_html = ''.join('<p>' + '<br>'.join(E(l) for l in stanza) + '</p>' for stanza in stanzas)
    ly_desc = desc
    ly_ld = json.dumps({"@context": "https://schema.org", "@type": "MusicComposition", "name": name, "alternateName": plain + " (Bote Tales song)", "url": SITE + "/lyrics/" + slug + "/", "isPartOf": {"@type": "CreativeWorkSeries", "name": "Bõte Tales", "url": SITE + "/"}, "inLanguage": "en", "lyrics": {"@type": "CreativeWork", "text": "\n\n".join("\n".join(x) for x in stanzas)}}, ensure_ascii=False)
    lyrics_page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} lyrics | Bõte Tales kids song (Bote Tales)</title>
<meta name="description" content="{E(ly_desc)}">
<link rel="canonical" href="{SITE}/lyrics/{slug}/">
<meta property="og:type" content="article"><meta property="og:site_name" content="Bõte Tales">
<meta property="og:url" content="{SITE}/lyrics/{slug}/"><meta property="og:title" content="{name} lyrics | Bõte Tales kids song">
<meta property="og:description" content="{E(ogd)}"><meta property="og:image" content="{SITE}/img/{media}.jpg">
<link rel="icon" type="image/png" sizes="192x192" href="../../img/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Titan+One&family=Nunito:wght@500;700;900&display=swap" rel="stylesheet">
<script type="application/ld+json">{ly_ld}</script>
<style>
:root{{--navy:#0d2a52;--water:#3fb6d8;--sun:#ffd23f;--buoy:#e8432e;--foam:#fff8ea;--display:"Titan One","Arial Rounded MT Bold","Trebuchet MS",sans-serif;--body:"Nunito","Trebuchet MS",system-ui,sans-serif;color-scheme:light}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--foam);color:var(--navy);font:500 19px/1.6 var(--body)}}
.wrap{{width:min(980px,100% - 36px);margin-inline:auto}}
header{{background:var(--navy);padding:18px 0}}header a{{font:400 1.7rem var(--display);color:var(--sun);text-decoration:none}}
h1{{font:400 clamp(2.4rem,9vw,4rem)/1.05 var(--display);margin:34px 0 8px}}.sub{{font-weight:700;max-width:52ch;margin:0 0 26px}}
.cols{{display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr);gap:34px;align-items:start}}
video{{width:100%;aspect-ratio:9/16;object-fit:cover;border:7px solid var(--navy);border-radius:28px;background:var(--navy);box-shadow:0 10px 0 var(--buoy);display:block}}
.words p{{margin:0 0 1.15em;font-weight:700}}
.btn{{display:inline-block;font:900 1rem/1 var(--body);padding:15px 22px;border-radius:999px;border:4px solid var(--navy);color:var(--navy);background:var(--sun);text-decoration:none;box-shadow:0 5px 0 var(--navy);margin:10px 0 44px}}
:focus-visible{{outline:4px solid var(--buoy);outline-offset:3px}}
@media (max-width:720px){{.cols{{grid-template-columns:1fr}}video{{width:min(100%,320px);margin-inline:auto}}}}
</style>
</head>
<body>
<header><div class="wrap"><a href="../../">Bõte Tales</a></div></header>
<main class="wrap">
  <h1>{name} lyrics</h1>
  <p class="sub">{E(sub)}</p>
  <div class="cols">
    <video controls playsinline preload="none" poster="../../img/{media}.jpg" src="../../media/{media}.mp4" aria-label="{name}, the full song video"></video>
    <div class="words">{ly_html}</div>
  </div>
  <p><a class="btn" href="../../">More Bõte Tales stories</a></p>
</main>
{TUNE('../../')}
</body>
</html>
'''
    os.makedirs(f'/home/claude/site/lyrics/{slug}', exist_ok=True)
    open(f'/home/claude/site/lyrics/{slug}/index.html', 'w', encoding='utf8').write(lyrics_page)
KNU_LYRICS = [
 ["Where tree once stood, it no longer remained", "Her caring of forest would never be the same", "Bent, warped and glued, a Knũ was the aim", "Hull to be a knife, yet tame", "She was charming and buoyant, tree as her frame"],
 ["I'm a Knũ in the quiet, learning how to float,", "Dreaming of an ocean, carried by hope.", "While current feels endless, I'll follow it through,", "Someday I'll be a Bõte, but now I'm Knũ"],
 ["Drifting on the river, nothing but the sky,", "Shadows on the shoreline slowly passing by.", "Lonely little vessel, waiting to belong,", "Whispers in the water sing a quiet song."],
 ["Tree now Knũ in the quiet, learning how to float,", "Dreaming of an ocean, propelled by a paddle, full of hope", "Headwinds a be plenty, yet Knũ was destined to thrive", "A little tiny boat, a beacon, a light,", "Knũ was on rise"],
]
lyric_page('doc', 'Dõc', 'Doc', DOC_LYRICS, "Lyrics to Dõc, the Bõte Tales (Bote Tales) kids song about the steady old dock who keeps little Bõte the boat safe through the storm. Watch the video and sing along.", "The words to Dõc, the Bõte Tales song about the steady old dock who never goes anywhere, as sung in the video.", "Sing along with steady old Dõc.", 'doc-full')
lyric_page('knu', 'Knũ', 'Knu', KNU_LYRICS, "Lyrics to Knũ, Chapter 1 of Bõte Tales (Bote Tales): the kids song about a Mother Tree who becomes a little canoe, learns to float and dreams of one day being a Bõte. Watch the video and sing along.", "The words to Knũ, Chapter 1 of Bõte Tales: once a Mother Tree, now a little canoe learning how to float and dreaming of being a Bõte.", "Sing along with little Knũ the canoe.", 'chapter-1-knu')
open(f'/home/claude/site/{INDEXNOW_KEY}.txt', 'w').write(INDEXNOW_KEY)
vids = ''.join(f'<video:video><video:thumbnail_loc>{SITE}/img/{t}.jpg</video:thumbnail_loc><video:title>{E("Bõte Tales: " + n.replace(" · ", ", "))}</video:title><video:description>{E(d)}</video:description><video:content_loc>{SITE}/media/{v}.mp4</video:content_loc><video:family_friendly>yes</video:family_friendly></video:video>' for t, v, n, dur, d in FULL)
open('/home/claude/site/sitemap.xml', 'w', encoding='utf8').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n<url><loc>{SITE}/</loc><lastmod>{TODAY}</lastmod>{vids}</url>\n<url><loc>{SITE}/play/</loc><lastmod>{TODAY}</lastmod></url>\n<url><loc>{SITE}/lyrics/knu/</loc><lastmod>{TODAY}</lastmod></url>\n<url><loc>{SITE}/lyrics/doc/</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>\n')
open('/home/claude/site/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
os.makedirs('/home/claude/site/play', exist_ok=True)
open('/home/claude/site/play/index.html', 'w', encoding='utf8').write(open('/home/claude/site_build/play.html', encoding='utf8').read())
print(len(page), 'bytes')
