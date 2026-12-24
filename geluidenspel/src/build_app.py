import json, os, re
import photos, loudness, look

sounds = {
  "dieren": json.load(open("sounds_dieren.json")),
  "erf": json.load(open("sounds_erf.json")),
  "wild": json.load(open("sounds_wild.json")),
  "voertuigen": json.load(open("sounds_voertuigen.json")),
  "huis": json.load(open("sounds_huis.json")),
  "klus": json.load(open("sounds_klus.json")),
  "mensen": json.load(open("sounds_mensen.json")),
  "muziek": json.load(open("sounds_muziek.json")),
  "werf": json.load(open("sounds_werf.json")),
  "hulp": json.load(open("sounds_hulp.json")),
  "keuken": json.load(open("sounds_keuken.json")),
}
sounds = loudness.normalize_all(sounds)
SOUNDS_JS = json.dumps(sounds, separators=(",",":"))
SCENE_DIEREN = open("scene_dieren.svg").read()
SCENE_ERF    = open("scene_erf.svg").read()
SCENE_WILD   = open("scene_wild.svg").read()
SCENE_HUIS   = open("scene_huis.svg").read()
SCENE_MENSEN = open("scene_mensen.svg").read()
SCENE_KLUS   = open("scene_klus.svg").read()
SCENE_VOERT  = open("scene_voertuigen.svg").read()

HTML = r'''<title>Geluidenspel</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&display=swap">
<style>
  :root{
    --sky:#8FD3F4; --grass:#A8E063; --sun:#FFD23F; --pink:#FF6B9D;
    --ink:#3D2C4E; --card:#FFFFFF; --good:#5FCB6B;
    font-family:"Baloo 2","Trebuchet MS",system-ui,sans-serif;
  }
  html,body{height:100%;margin:0;}
  body{min-height:100%;background:linear-gradient(180deg,var(--sky) 0%,#B6E3F7 42%,var(--grass) 100%);
    color:var(--ink);-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent;
    touch-action:manipulation;overflow-x:hidden;}
  .wrap{position:relative;z-index:2;box-sizing:border-box;padding:14px;
    padding-block:calc(env(safe-area-inset-top,0px) + 12px) calc(env(safe-area-inset-bottom,0px) + 16px);
    max-width:1000px;margin:0 auto;}
  h1{text-align:center;font-weight:800;font-size:clamp(1.5rem,6vw,2.3rem);margin:0 0 4px;color:#fff;
    text-shadow:0 3px 0 rgba(61,44,78,.25);text-wrap:balance;}
  .subtitle{text-align:center;margin:2px 0 14px;font-weight:600;font-size:clamp(1rem,3.8vw,1.25rem);
    color:#fff;opacity:.98;text-shadow:0 2px 0 rgba(61,44,78,.2);}

  /* ---- HOME ---- */
  .theme-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;max-width:560px;margin:18px auto 0;}
  @media (max-width:460px){ .theme-grid{gap:12px;} }
  .theme-card{appearance:none;border:none;cursor:pointer;font-family:inherit;color:var(--ink);
    border-radius:28px;padding:26px 12px 20px;display:flex;flex-direction:column;align-items:center;gap:6px;
    box-shadow:0 10px 0 rgba(61,44,78,.16),0 14px 26px rgba(61,44,78,.16);transition:transform .09s ease;}
  .theme-card:active{transform:translateY(5px);box-shadow:0 5px 0 rgba(61,44,78,.16);}
  .theme-card .tEmoji{font-size:clamp(3.4rem,16vw,5rem);line-height:1;filter:drop-shadow(0 4px 3px rgba(61,44,78,.18));}
  .theme-card .tName{font-weight:800;font-size:clamp(1.1rem,4.6vw,1.5rem);}

  /* ---- topbar in theme ---- */
  .topbar{display:flex;align-items:center;gap:10px;justify-content:center;margin:0 0 8px;}
  .homebtn{appearance:none;border:none;cursor:pointer;font-family:inherit;font-weight:800;
    background:rgba(255,255,255,.65);border-radius:999px;padding:8px 16px;color:var(--ink);
    font-size:clamp(1rem,3.6vw,1.15rem);box-shadow:0 4px 0 rgba(61,44,78,.14);transition:transform .08s ease;}
  .homebtn:active{transform:translateY(3px);}

  .tabs{display:flex;gap:8px;justify-content:center;margin:0 0 8px;flex-wrap:wrap;}
  .tabs.small{margin-bottom:14px;}
  .tab{appearance:none;border:none;cursor:pointer;font-family:inherit;font-weight:800;
    font-size:clamp(.95rem,3.4vw,1.1rem);color:var(--ink);background:rgba(255,255,255,.55);
    border-radius:999px;padding:9px 18px;box-shadow:0 4px 0 rgba(61,44,78,.14);transition:transform .08s ease;}
  .tabs.small .tab{font-size:clamp(.85rem,3vw,1rem);padding:7px 15px;}
  .tab.active{background:#fff;box-shadow:0 6px 0 var(--pink);}
  .tab:active{transform:translateY(3px);}

  .grid{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;}
  @media (max-width:820px){ .grid{grid-template-columns:repeat(4,1fr);} }
  @media (max-width:620px){ .grid{grid-template-columns:repeat(2,1fr);gap:12px;} }
  .animal{appearance:none;border:none;cursor:pointer;font-family:inherit;background:var(--card);
    border-radius:26px;padding:14px 6px 12px;display:flex;flex-direction:column;align-items:center;gap:2px;
    box-shadow:0 8px 0 rgba(61,44,78,.16),0 12px 22px rgba(61,44,78,.14);transition:transform .08s ease;outline:none;}
  .animal:focus-visible{box-shadow:0 0 0 4px var(--pink),0 8px 0 rgba(61,44,78,.16);}
  .animal:active{transform:translateY(4px);box-shadow:0 4px 0 rgba(61,44,78,.16);}
  .emoji{font-size:clamp(3rem,14vw,4.4rem);line-height:1;filter:drop-shadow(0 4px 3px rgba(61,44,78,.18));}
  .name{font-weight:800;font-size:clamp(1rem,4vw,1.3rem);color:var(--ink);}
  .emoji svg{height:1.1em;width:1.1em;display:block;}
  .emoji img{height:1.35em;width:1.75em;object-fit:contain;display:block;}
  .pop{animation:pop .6s ease;}
  @keyframes pop{0%{transform:scale(1) rotate(0)}25%{transform:scale(1.18) rotate(-7deg)}
    50%{transform:scale(1.12) rotate(7deg)}75%{transform:scale(1.14) rotate(-4deg)}100%{transform:scale(1) rotate(0)}}
  .shake{animation:shake .5s ease;}
  @keyframes shake{0%,100%{transform:translateX(0)}20%{transform:translateX(-9px) rotate(-4deg)}
    40%{transform:translateX(9px) rotate(4deg)}60%{transform:translateX(-7px) rotate(-3deg)}80%{transform:translateX(7px) rotate(3deg)}}
  .right{box-shadow:0 0 0 5px var(--good),0 8px 0 rgba(61,44,78,.16) !important;}
  .choices{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;width:100%;}
  .choices .animal{flex:1 1 0;min-width:120px;max-width:210px;}

  .replay{appearance:none;border:none;cursor:pointer;font-family:inherit;display:none;
    width:clamp(96px,24vw,120px);height:clamp(96px,24vw,120px);border-radius:50%;
    background:radial-gradient(circle at 35% 32%,#fff,#FFE9F0);
    box-shadow:0 9px 0 var(--pink),0 14px 22px rgba(61,44,78,.22);
    font-size:clamp(2.8rem,11vw,3.6rem);line-height:1;color:var(--pink);
    align-items:center;justify-content:center;margin:0 auto 14px;transition:transform .08s ease;}
  .replay.show{display:flex;}
  .replay:active{transform:translateY(6px);box-shadow:0 3px 0 var(--pink);}
  .replay.playing{animation:pulse 1s ease infinite;}
  @keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
  .stars{min-height:1.9rem;text-align:center;font-size:1.5rem;margin:12px 0 0;letter-spacing:2px;}

  #sceneWrap{width:100%;margin:0 auto;}
  #sceneWrap svg{width:100%;height:auto;display:block;border-radius:22px;box-shadow:0 10px 26px rgba(61,44,78,.22);}
  .animal-node{cursor:pointer;transform-box:fill-box;transform-origin:center;}
  .animal-node .hit{fill:transparent;}
  .animal-node:focus{outline:none;}
  .a-bounce{animation:abounce .6s ease;}
  @keyframes abounce{0%{transform:scale(1)}30%{transform:scale(1.17)}60%{transform:scale(.97)}100%{transform:scale(1)}}
  .a-shake{animation:ashake .5s ease;}
  @keyframes ashake{0%,100%{transform:translateX(0)}25%{transform:translateX(-6px) rotate(-4deg)}75%{transform:translateX(6px) rotate(4deg)}}
  .flap{transform-box:fill-box;transform-origin:50% 100%;animation:flap .55s ease-in-out infinite alternate;}
  .flap2{transform-origin:50% 0%;}
  @keyframes flap{from{transform:scaleY(1)}to{transform:scaleY(.25)}}
  .rotor{transform-box:fill-box;transform-origin:center;animation:rotor .18s linear infinite;}
  @keyframes rotor{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.12)}}
  .a-glow{filter:drop-shadow(0 0 10px #FFD23F) drop-shadow(0 0 18px #FFD23F);}

  /* ---- iPad: alles in een scherm ---- */
  .bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:0 18px;}
  .fitted .emoji{font-size:var(--em);}
  .fitted .animal{justify-content:center;}
  @media (min-width:700px){
    .choices .animal{max-width:300px;}
    .choices .emoji{font-size:8rem;}
  }
  @media (orientation:landscape){
    .wrap{max-width:1240px;}
    .theme-grid{margin-top:8px;}
    .bar .topbar,.bar .tabs,.bar .tabs.small{margin:0 0 10px;}
    .bar .tab,.bar .tabs.small .tab{font-size:1rem;padding:8px 13px;}
    .subtitle{margin:0 0 10px;}
    .v-scene .subtitle{display:none;}
    .v-scene .replay.show{position:fixed;z-index:4;left:calc(env(safe-area-inset-left,0px) + 18px);top:50%;margin-top:-50px;width:100px;height:100px;}
    .v-scene .stars{margin-top:4px;}
  }
  .theme-grid.fitted{max-width:none;}
  .fitted .theme-card{height:var(--h);padding:8px;justify-content:center;}
  .fitted .theme-card .tEmoji{font-size:var(--em);}

  /* ---- memory ---- */
  #memory{display:grid;gap:clamp(8px,2vw,14px);max-width:900px;margin:0 auto;}
  .mcard{appearance:none;border:none;padding:0;margin:0;background:none;cursor:pointer;aspect-ratio:1;
    perspective:900px;font-family:inherit;outline:none;transform:rotate(var(--rot,0deg));}
  .mcard.deal{animation:deal .42s cubic-bezier(.2,.9,.3,1.25) both;}
  @keyframes deal{from{opacity:0;transform:translate(var(--dx,0),-70px) scale(.5) rotate(var(--r0,0deg));}
    to{opacity:1;transform:rotate(var(--rot,0deg));}}
  #memSize{margin:-4px 0 14px;}
  #memSize .tab{min-width:3.2em;}
  @media (max-width:460px){ #memSize{gap:6px;} #memSize .tab{min-width:0;padding:6px 10px;} }
  .mcard .in{position:relative;display:block;width:100%;height:100%;transition:transform .45s ease;transform-style:preserve-3d;}
  .mcard.open .in{transform:rotateY(180deg);}
  .mcard .b,.mcard .f{position:absolute;inset:0;border-radius:clamp(14px,3vw,22px);display:flex;align-items:center;
    justify-content:center;box-sizing:border-box;-webkit-backface-visibility:hidden;backface-visibility:hidden;
    box-shadow:0 6px 0 rgba(61,44,78,.16),0 10px 18px rgba(61,44,78,.14);}
  .mcard .b{background:repeating-linear-gradient(45deg,#FF8FB5 0 12px,#FF6B9D 12px 24px);border:5px solid #fff;
    font-size:clamp(1.6rem,7vw,2.8rem);}
  .mcard .b span{filter:drop-shadow(0 3px 2px rgba(61,44,78,.25));}
  .mcard .f{background:#fff;transform:rotateY(180deg);padding:7%;}
  .mcard .f img{width:100%;height:100%;object-fit:contain;display:block;}
  .mcard .f .e{font-size:clamp(2rem,9vw,3.6rem);line-height:1;}
  .mcard .f .e svg{height:1.1em;width:1.1em;display:block;}
  .mcard:active .b{transform:translateY(3px);}
  .mcard.done{cursor:pointer;}
  .mcard.done .f{box-shadow:0 0 0 5px var(--good),0 6px 0 rgba(61,44,78,.16);}
  .mcard.done .f>*{animation:pop .6s ease;}
  .mcard:focus-visible .b{box-shadow:0 0 0 4px var(--ink);}
  .again{display:block;margin:18px auto 0;}

  #fx{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:5;}
  .flash{position:fixed;z-index:6;pointer-events:none;transform:translate(-50%,-50%);font-weight:800;
    font-size:clamp(1.8rem,9vw,3.4rem);color:#fff;text-shadow:0 3px 0 var(--pink),0 6px 12px rgba(61,44,78,.35);
    animation:rise 1.2s ease-out forwards;white-space:nowrap;text-align:center;}
  @keyframes rise{0%{opacity:0;transform:translate(-50%,-50%) scale(.6)}
    18%{opacity:1;transform:translate(-50%,-62%) scale(1.12)}100%{opacity:0;transform:translate(-50%,-155%) scale(1)}}
  .credit{margin:18px auto 0;text-align:center;font-size:.72rem;color:rgba(61,44,78,.55);font-weight:600;}
  [hidden]{display:none !important;}
  @media (prefers-reduced-motion:reduce){
    .pop,.shake,.a-bounce,.a-shake,.replay.playing,.flap,.rotor,.mcard.done .f>*{animation:none}
    .mcard .in{transition:none} .mcard.deal{animation:none}.flash{animation-duration:.9s}
  }
__LOOK_CSS__
</style>

<div id="kerst" aria-hidden="true">__KERST_SVG__</div>
<canvas id="sneeuw" aria-hidden="true"></canvas>
<div id="slinger" aria-hidden="true"></div>
<canvas id="fx" aria-hidden="true"></canvas>

<main class="wrap">
  <!-- HOME -->
  <section id="home">
    <h1 id="homeTitle">🔊 Geluidenspel</h1>
    <p class="subtitle" id="homeSub">Kies een thema</p>
    <div class="theme-grid" id="themeGrid"></div>
    <p class="credit">Echte opnames · ESC-50 &amp; UrbanSound8K (CC BY-NC), Pixabay · instrumenten: tonejs-instruments &amp; Berklee (CC BY 3.0) · foto’s: AI-beelden (FLUX.1 via Hugging Face, Nano Banana) · tekeningen: illustratie</p>
  </section>

  <!-- THEME -->
  <section id="themeView" hidden>
    <div class="bar">
    <div class="topbar">
      <button id="homeBtn" class="homebtn" type="button">🏠 Terug</button>
      <h1 id="themeTitle" style="margin:0;font-size:clamp(1.2rem,4.6vw,1.7rem)">Thema</h1>
    </div>
    <div class="tabs" id="modeTabs">
      <button id="tabPlay" class="tab active" type="button">🎨 Vrij spelen</button>
      <button id="tabQuiz" class="tab" type="button">❓ Quiz</button>
    </div>
    <div class="tabs small" id="viewTabs">
      <button id="tabTiles" class="tab active" type="button">🔲 Tegels</button>
      <button id="tabScene" class="tab" type="button">🌳 Tekening</button>
      <button id="tabMemory" class="tab" type="button">🃏 Memory</button>
    </div>
    </div>
    <p class="subtitle" id="subtitle">Tik op een plaatje!</p>
    <button id="replay" class="replay" type="button" aria-label="Nog eens luisteren">🔊</button>
    <section id="board">
      <div id="tilesFree" class="grid"></div>
      <div id="tilesQuiz" class="choices" hidden></div>
      <div id="sceneWrap" hidden></div>
      <div id="memSize" class="tabs small" role="group" aria-label="Aantal kaarten" hidden></div>
      <div id="memory" hidden></div>
      <button id="again" class="homebtn again" type="button" hidden>🔄 Nog eens</button>
    </section>
    <p class="stars" id="stars" aria-live="polite"></p>
  </section>

</main>

<!-- scenes (hidden templates) -->
<template id="scene-dieren">__SCENE_DIEREN__</template>
<template id="scene-erf">__SCENE_ERF__</template>
<template id="scene-wild">__SCENE_WILD__</template>
<template id="scene-huis">__SCENE_HUIS__</template>
<template id="scene-mensen">__SCENE_MENSEN__</template>
<template id="scene-klus">__SCENE_KLUS__</template>
<template id="scene-voertuigen">__SCENE_VOERTUIGEN__</template>
__SCENE_EXTRA__

<script>
var SOUNDS = __SOUNDS__;
var IMGS = __IMGS__;
(function(){
  "use strict";
  var THEMES = {
    dieren: { title:"Boerderij", emoji:"🐮", sceneTab:"🌳 Boerderij", sceneName:"boerderij",
      items:[
        {emoji:"🐄",name:"Koe",key:"koe"},{emoji:"🐴",name:"Paard",key:"paard"},
        {emoji:"🫏",name:"Ezel",key:"ezel"},{emoji:"🐷",name:"Varken",key:"varken"},
        {emoji:"🐑",name:"Schaap",key:"schaap"},{emoji:"🐐",name:"Geit",key:"geit"},
        {emoji:"🐶",name:"Hond",key:"hond"},{emoji:"🐱",name:"Poes",key:"poes"}
      ]},
    erf: { title:"Het erf", emoji:"🐔", sceneTab:"🌾 Het erf", sceneName:"erf",
      items:[
        {emoji:"🐔",name:"Kip",key:"kip"},{emoji:"🐓",name:"Haan",key:"haan"},
        {emoji:"🦆",name:"Eend",key:"eend"},{emoji:"🦢",name:"Gans",key:"gans"},
        {emoji:"🦃",name:"Kalkoen",key:"kalkoen"},{emoji:"🕊️",name:"Duif",key:"duif"},
        {emoji:"🐦‍⬛",name:"Kraai",key:"kraai"},{emoji:"🐸",name:"Kikker",key:"kikker"},
        {emoji:"🐝",name:"Bij",key:"bij"},{emoji:"🐭",name:"Muis",key:"muis"}
      ]},
    wild: { title:"Wilde dieren", emoji:"🦁", sceneTab:"🌳 Jungle", sceneName:"jungle",
      items:[
        {emoji:"🦁",name:"Leeuw",key:"leeuw"},{emoji:"🐵",name:"Aap",key:"aap"},
        {emoji:"🐘",name:"Olifant",key:"olifant"},{emoji:"🐯",name:"Tijger",key:"tijger"},
        {emoji:"🦉",name:"Uil",key:"uil"},{emoji:"🐺",name:"Wolf",key:"wolf"},
        {emoji:"🦊",name:"Vos",key:"vos"},{emoji:"🦛",name:"Nijlpaard",key:"nijlpaard"},
        {emoji:"🦏",name:"Neushoorn",key:"neushoorn"},{emoji:"🦍",name:"Gorilla",key:"gorilla"},
        {emoji:"🦜",name:"Papegaai",key:"papegaai"},{emoji:"🦅",name:"Adelaar",key:"adelaar"}
      ]},
    huis: { title:"In huis", emoji:"🏠", sceneTab:"🏠 Het huis", sceneName:"huis",
      items:[
        {emoji:"🚪",name:"Kloppen",key:"kloppen"},{emoji:"⏰",name:"Wekker",key:"wekker"},
        {emoji:"🕰️",name:"Klok",key:"klok"},{emoji:"🧹",svg:'<svg viewBox="0 0 100 100"><path d="M54 14 q18 -3 22 -9" fill="none" stroke="#2f343a" stroke-width="9" stroke-linecap="round"/> <path d="M60 21 q13 -3 16 -8" fill="none" stroke="#525a63" stroke-width="5" stroke-linecap="round"/> <rect x="38" y="10" width="24" height="20" rx="9" fill="#e4553a"/> <rect x="38" y="10" width="24" height="7" rx="3.5" fill="#f2805f"/> <circle cx="50" cy="23" r="4.5" fill="#ffd9d0"/> <path d="M41 30 h18 a4 4 0 0 1 4 4 v8 a6 6 0 0 1 -6 6 H43 a6 6 0 0 1 -6 -6 V34 a4 4 0 0 1 4 -4z" fill="#d6eefa" stroke="#8fc4dd" stroke-width="2.4"/> <circle cx="50" cy="39" r="4" fill="#b3ddf0"/> <rect x="45" y="48" width="10" height="36" rx="3" fill="#aab3bc"/> <rect x="45" y="48" width="10" height="5" rx="2" fill="#8d97a1"/> <rect x="45" y="66" width="10" height="4" rx="2" fill="#8d97a1"/> <path d="M16 83 h68 a9 9 0 0 1 9 9 v1 a4 4 0 0 1 -4 4 H11 a4 4 0 0 1 -4 -4 v-1 a9 9 0 0 1 9 -9z" fill="#2f343a"/> <rect x="10" y="92" width="80" height="5" rx="2.4" fill="#5d646c"/></svg>',name:"Stofzuiger",key:"stofzuiger"},
        {emoji:"🧺",svg:'<svg viewBox="0 0 100 100"><rect x="18" y="10" width="64" height="82" rx="11" fill="#eef3f6"/> <rect x="18" y="10" width="64" height="17" rx="9" fill="#dbe4ea"/> <circle cx="30" cy="18.5" r="3.4" fill="#8a939b"/><circle cx="41" cy="18.5" r="3.4" fill="#8a939b"/> <circle cx="70" cy="18.5" r="4.8" fill="#4fae56"/> <circle cx="50" cy="57" r="23" fill="#b9c2cc"/> <circle cx="50" cy="57" r="17" fill="#7cc7e8"/> <path d="M38 57 q6 -7.5 12 0 q6 7.5 12 0" stroke="#fdf6e6" stroke-width="3.6" fill="none" stroke-linecap="round"/> <rect x="23" y="92" width="11" height="6" rx="2.4" fill="#aab3bc"/> <rect x="66" y="92" width="11" height="6" rx="2.4" fill="#aab3bc"/></svg>',name:"Wasmachine",key:"wasmachine"},{emoji:"🪥",name:"Tandenborstel",key:"tandenborstel"},
        {emoji:"🚽",name:"Wc",key:"wc"},{emoji:"🚰",svg:'<svg viewBox="0 0 100 100"><rect x="41" y="12" width="10" height="26" rx="4" fill="#aab3bc"/> <path d="M46 15 q28 0 28 21" fill="none" stroke="#aab3bc" stroke-width="10" stroke-linecap="round"/> <rect x="36" y="8" width="20" height="7" rx="3.5" fill="#8d97a1"/> <path d="M74 38 v26" stroke="#7cc7e8" stroke-width="8" stroke-linecap="round"/> <path d="M12 60 h76 l-10 30 h-56z" fill="#eef3f6"/> <ellipse cx="50" cy="60" rx="38" ry="9" fill="#dde6ec"/> <ellipse cx="50" cy="60" rx="30" ry="6" fill="#c9d6de"/> <ellipse cx="74" cy="64" rx="11" ry="5" fill="#9fd8ee"/></svg>',name:"Water",key:"water"},
        {emoji:"🥫",name:"Blikje",key:"blikje"}
      ]},
    klus: { title:"Klussen & tuin", emoji:"🔧", sceneTab:"🔧 Werkplaats", sceneName:"werkplaats",
      items:[
        {emoji:"🔨",svg:'<svg viewBox="0 0 100 100"><rect x="44" y="30" width="13" height="50" rx="4" fill="#b5834a"/> <rect x="44" y="66" width="13" height="26" rx="5" fill="#2f343a"/> <rect x="44" y="70" width="13" height="4" fill="#e4553a"/> <path d="M30 16 h30 a7 7 0 0 1 7 7 v12 a5 5 0 0 1 -5 5 H36 a5 5 0 0 1 -5 -5 v-3 l-9 -7 l9 -6 z" fill="#79818a"/> <rect x="46" y="16" width="20" height="24" rx="4" fill="#949ca4"/></svg>',name:"Hamer",key:"hamer"},
        {emoji:"🪚",svg:'<svg viewBox="0 0 100 100"><path d="M16 58 L74 26 L80 38 L22 70 z" fill="#ccd5dd"/> <path d="M16 58 L74 26 L77 32 L19 64 z" fill="#e2e9ef"/> <path d="M22 70 l6 -3 l1 5 l6 -3 l1 5 l6 -3 l1 5 l6 -3 l1 5 l6 -3 l1 5 l6 -3 l1 5 l6 -3 l1 5 l6 -3" fill="none" stroke="#8f979f" stroke-width="3.4" stroke-linejoin="round"/> <path d="M74 24 q16 -6 19 7 q3 14 -11 16 l-8 -11 z" fill="#a9682f"/> <path d="M79 30 q8 -2 9 5 q1 7 -6 8" fill="none" stroke="#7d4d22" stroke-width="3"/></svg>',name:"Handzaag",key:"handzaag"},
        {emoji:"🛠️",svg:'<svg viewBox="0 0 100 100"><rect x="22" y="30" width="44" height="26" rx="11" fill="#e4553a"/> <rect x="22" y="30" width="44" height="9" rx="4.5" fill="#f2805f"/> <path d="M32 54 l-6 26 a5 5 0 0 0 5 6 h16 a5 5 0 0 0 5 -6 l-5 -26z" fill="#2f343a"/> <rect x="22" y="80" width="30" height="12" rx="5" fill="#4a525a"/> <path d="M39 58 l-4 9" stroke="#9aa1a8" stroke-width="5" stroke-linecap="round"/> <rect x="64" y="36" width="13" height="14" rx="3" fill="#9aa1a8"/> <rect x="76" y="41" width="18" height="4.5" rx="2" fill="#6b7078"/> <path d="M78 41 l14 0 M80 45.5 l12 0" stroke="#4a525a" stroke-width="1.6"/></svg>',name:"Boor",key:"boor"},
        {emoji:"🪛",name:"Accuboor",key:"accuboor"},{emoji:"🔩",name:"Klopboor",key:"klopboor"},{emoji:"⛏️",name:"Drilboor",key:"drilboor"},{emoji:"🪵",name:"Schuurmachine",key:"schuurmachine"},
        {emoji:"🪓",svg:'<svg viewBox="0 0 100 100"><path d="M44 46 h40 a8 8 0 0 1 0 16 H44 z" fill="#b9c2cc"/> <path d="M44 44 h40 a10 10 0 0 1 0 20 H44 z" fill="none" stroke="#6b7078" stroke-width="3" stroke-dasharray="4 3.5"/> <rect x="10" y="40" width="38" height="28" rx="9" fill="#e4553a"/> <rect x="10" y="40" width="38" height="10" rx="5" fill="#f2805f"/> <path d="M16 38 q14 -12 28 -2" fill="none" stroke="#2f343a" stroke-width="6" stroke-linecap="round"/> <path d="M8 46 q-5 8 0 16" fill="none" stroke="#2f343a" stroke-width="6" stroke-linecap="round"/> <circle cx="29" cy="58" r="5" fill="#8a3a22"/></svg>',name:"Kettingzaag",key:"kettingzaag"},
        {emoji:"✂️",svg:'<svg viewBox="0 0 100 100"><path d="M34 66 L76 20" stroke="#c9d2da" stroke-width="8" stroke-linecap="round"/> <path d="M58 66 L16 20" stroke="#e2e9ef" stroke-width="8" stroke-linecap="round"/> <circle cx="28" cy="76" r="11" fill="none" stroke="#e4553a" stroke-width="7"/> <circle cx="64" cy="76" r="11" fill="none" stroke="#e4553a" stroke-width="7"/> <circle cx="46" cy="52" r="5" fill="#6b7078"/></svg>',name:"Schaar",key:"schaar"},
        {emoji:"🌿",svg:'<svg viewBox="0 0 100 100"><path d="M62 18 q-8 28 -26 36" fill="none" stroke="#2f343a" stroke-width="7" stroke-linecap="round"/> <rect x="52" y="12" width="28" height="8" rx="4" fill="#2f343a"/> <rect x="58" y="42" width="30" height="20" rx="7" fill="#6b7078"/> <path d="M14 54 h54 a11 11 0 0 1 11 11 v9 H14 a9 9 0 0 1 -9 -9 v-2 a9 9 0 0 1 9 -9z" fill="#4fae56"/> <path d="M14 54 h54 a11 11 0 0 1 11 11 H14 z" fill="#62c264"/> <circle cx="24" cy="78" r="12" fill="#2f343a"/><circle cx="24" cy="78" r="5.5" fill="#8a939b"/> <circle cx="68" cy="78" r="12" fill="#2f343a"/><circle cx="68" cy="78" r="5.5" fill="#8a939b"/></svg>',name:"Grasmaaier",key:"grasmaaier"}
      ]},
    mensen: { title:"Mensen", emoji:"👶", sceneTab:"🧸 Speelkamer", sceneName:"speelkamer",
      items:[
        {emoji:"😄",name:"Lachen",key:"lachen"},{emoji:"🤧",name:"Niezen",key:"niezen"},
        {emoji:"😷",name:"Hoesten",key:"hoesten"},{emoji:"👏",name:"Klappen",key:"klappen"},
        {emoji:"👶",name:"Baby",key:"baby"},{emoji:"👣",name:"Voetstappen",key:"voetstappen"},
        {emoji:"😴",name:"Snurken",key:"snurken"},{emoji:"🥤",name:"Drinken",key:"drinken"}
      ]},
    voertuigen: { title:"Voertuigen", emoji:"🚗", sceneTab:"🌳 Straat", sceneName:"straat",
      items:[
        {emoji:"🚗",name:"Auto",key:"auto"},{emoji:"🏍️",name:"Motor",key:"motor"},
        {emoji:"🚲",name:"Fiets",key:"fiets"},{emoji:"🚂",name:"Trein",key:"trein"},
        {emoji:"🚒",name:"Brandweer",key:"brandweer"},{emoji:"🚜",name:"Traktor",key:"traktor"},
        {emoji:"🚤",name:"Boot",key:"boot"},{emoji:"✈️",name:"Vliegtuig",key:"vliegtuig"},
        {emoji:"🚁",name:"Helikopter",key:"helikopter"}
      ]},
    werf: { title:"Bouwwerf", emoji:"🏗️", sceneTab:"🏗️ De werf", sceneName:"werf",
      items:[
        {emoji:"🏗️",name:"Hijskraan",key:"hijskraan"},{emoji:"🚜",name:"Graafmachine",key:"graafmachine"},
        {emoji:"🚚",name:"Kiepwagen",key:"kiepwagen"},{emoji:"🚛",name:"Betonmolen",key:"betonmolen"},
        {emoji:"🛞",name:"Wals",key:"wals"},{emoji:"⛏️",name:"Drilboor",key:"drilboor"},
        {emoji:"🪚",name:"Cirkelzaag",key:"cirkelzaag"},{emoji:"⚙️",name:"Slijpmachine",key:"slijpmachine"}
      ]},
    hulp: { title:"Hulpdiensten", emoji:"🚨", sceneTab:"🚨 De kade", sceneName:"kade",
      items:[
        {emoji:"🚓",name:"Politie",key:"politie"},{emoji:"🚑",name:"Ziekenwagen",key:"ziekenwagen"},
        {emoji:"🚒",name:"Brandweer",key:"brandweer"},{emoji:"🛻",name:"Takelwagen",key:"takelwagen"},
        {emoji:"🚁",name:"Helikopter",key:"helikopter"},{emoji:"🚤",name:"Reddingsboot",key:"reddingsboot"},
        {emoji:"🐕‍🦺",name:"Politiehond",key:"politiehond"},{emoji:"📻",name:"Walkietalkie",key:"walkietalkie"},
        {emoji:"🔔",name:"Rookmelder",key:"rookmelder"}
      ]},
    keuken: { title:"Keuken", emoji:"🍳", sceneTab:"🍳 De keuken", sceneName:"keuken",
      items:[
        {emoji:"🥣",name:"Mixer",key:"mixer"},{emoji:"🍓",name:"Blender",key:"blender"},
        {emoji:"🫖",name:"Fluitketel",key:"fluitketel"},{emoji:"🍿",name:"Popcorn",key:"popcorn"},
        {emoji:"♨️",name:"Microgolf",key:"microgolf"},{emoji:"🍳",name:"Pan",key:"pan"},
        {emoji:"☕",name:"Koffie",key:"koffie"},{emoji:"🍞",name:"Broodrooster",key:"broodrooster"},
        {emoji:"🥛",name:"Glas breekt",key:"glas"}
      ]},
    muziek: { title:"Muziek", emoji:"🎵", sceneTab:"🎪 Podium", sceneName:"podium",
      items:[
        {emoji:"🎹",name:"Piano",key:"piano"},{emoji:"🎸",name:"Gitaar",key:"gitaar"},
        {emoji:"🎻",name:"Viool",key:"viool"},{emoji:"🎺",name:"Trompet",key:"trompet"},
        {emoji:"🪈",name:"Fluit",key:"fluit"},{emoji:"🎷",name:"Saxofoon",key:"saxofoon"},
        {emoji:"🎼",svg:'<svg viewBox="0 0 100 100"><path d="M22 60 L30 92 M78 60 L70 92 M30 92 L70 64" stroke="#7b5430" stroke-width="4" stroke-linecap="round"/><rect x="12" y="40" width="8" height="26" rx="2" fill="#e4553a"/><rect x="22" y="39" width="8" height="24" rx="2" fill="#f2994a"/><rect x="32" y="38" width="8" height="22" rx="2" fill="#f2c94c"/><rect x="42" y="37" width="8" height="20" rx="2" fill="#6fcf97"/><rect x="52" y="36" width="8" height="18" rx="2" fill="#56ccf2"/><rect x="62" y="35" width="8" height="16" rx="2" fill="#2f80ed"/><rect x="72" y="34" width="8" height="14" rx="2" fill="#9b51e0"/><rect x="82" y="33" width="8" height="12" rx="2" fill="#eb5f9b"/><path d="M30 20 L44 34" stroke="#b5834a" stroke-width="3"/><circle cx="29" cy="19" r="5" fill="#f2c94c"/></svg>',name:"Xylofoon",key:"xylofoon"},
        {emoji:"🎼",svg:'<svg viewBox="0 0 100 100"><path d="M28 92 L28 14 Q30 8 38 10 Q60 18 72 34 Q80 46 78 92 Z" fill="none" stroke="#c99a2e" stroke-width="7" stroke-linejoin="round"/><line x1="34" y1="14" x2="34" y2="88" stroke="#f5e6b8" stroke-width="1.6"/><line x1="39" y1="17" x2="39" y2="88" stroke="#f5e6b8" stroke-width="1.6"/><line x1="44" y1="20" x2="44" y2="88" stroke="#f5e6b8" stroke-width="1.6"/><line x1="49" y1="24" x2="49" y2="88" stroke="#f5e6b8" stroke-width="1.6"/><line x1="54" y1="27" x2="54" y2="88" stroke="#f5e6b8" stroke-width="1.6"/><line x1="59" y1="31" x2="59" y2="88" stroke="#f5e6b8" stroke-width="1.6"/><line x1="64" y1="34" x2="64" y2="88" stroke="#f5e6b8" stroke-width="1.6"/><line x1="69" y1="37" x2="69" y2="88" stroke="#f5e6b8" stroke-width="1.6"/><line x1="74" y1="41" x2="74" y2="88" stroke="#f5e6b8" stroke-width="1.6"/><rect x="22" y="88" width="62" height="7" rx="3" fill="#8a5a1e"/></svg>',name:"Harp",key:"harp"},
        {emoji:"📯",svg:'<svg viewBox="0 0 100 100"><ellipse cx="58" cy="16" rx="26" ry="9" fill="#f2c94c" stroke="#c99a2e" stroke-width="3"/><path d="M40 18 Q36 40 44 56 Q52 74 46 86 Q42 94 54 94 Q70 94 70 76 Q72 50 76 18 Z" fill="#e8b33a" stroke="#c99a2e" stroke-width="3"/><rect x="26" y="50" width="22" height="20" rx="5" fill="none" stroke="#c99a2e" stroke-width="5"/><circle cx="32" cy="46" r="3.5" fill="#c99a2e"/><circle cx="40" cy="46" r="3.5" fill="#c99a2e"/></svg>',name:"Tuba",key:"tuba"},{emoji:"🥁",name:"Trommel",key:"trommel"}
      ]}
  };
  var THEME_ORDER=["dieren","erf","wild","voertuigen","hulp","werf","klus","huis","keuken","mensen","muziek"];

  /* ---- audio ---- */
  var actx=null, master=null, buffers={};
  function b64buf(b64){var bin=atob(b64),n=bin.length,u=new Uint8Array(n);for(var i=0;i<n;i++)u[i]=bin.charCodeAt(i);return u.buffer;}
  function initAudio(){
    if(actx) return;
    try{
      actx=new (window.AudioContext||window.webkitAudioContext)();
      master=actx.createGain(); master.gain.value=1.0; master.connect(actx.destination);
      Object.keys(SOUNDS).forEach(function(tid){
        var set=SOUNDS[tid];
        Object.keys(set).forEach(function(k){
          var raw=set[k],b64=raw.indexOf(",")>=0?raw.split(",")[1]:raw;
          try{ actx.decodeAudioData(b64buf(b64),function(buf){buffers[tid+"|"+k]=buf;},function(){}); }catch(e){}
        });
      });
    }catch(e){ actx=null; }
  }
  function resume(){ if(actx&&actx.state==="suspended") actx.resume(); }
  /* Een geluid tegelijk: een nieuw geluid laat het vorige kort uitfaden (en laat de naam
     die daarna zou komen vallen). De naam volgt via cb, na het geluid. */
  var playing=null,talking=false;
  function stopSound(){
    if(talking){talking=false;try{window.speechSynthesis.cancel();}catch(e){}}
    if(!playing)return;
    var q=playing;playing=null;q.s.onended=null;
    try{var t=actx.currentTime;q.g.gain.setValueAtTime(1,t);q.g.gain.linearRampToValueAtTime(0,t+0.04);q.s.stop(t+0.05);}catch(e){}
  }
  function playSample(key,cb){
    stopSound();
    var b=buffers[theme+"|"+key];
    if(!actx||!b){ if(cb)cb(); return false; }
    var s=actx.createBufferSource(),g=actx.createGain(),me={s:s,g:g};
    s.buffer=b; s.connect(g); g.connect(master); s.start(0); playing=me;
    s.onended=function(){ if(playing===me)playing=null; if(cb)cb(); };
    return true;
  }
  /* Hele hand op het scherm = een tik: vingers die vlak na elkaar landen tellen niet mee. */
  var lastTap=-1e9;
  function slap(){var n=performance.now();if(n-lastTap<180)return true;lastTap=n;return false;}
  function sparkle(){ if(!actx) return;
    var t=actx.currentTime,o=actx.createOscillator(),g=actx.createGain();
    o.type="sine";o.frequency.setValueAtTime(900,t);o.frequency.exponentialRampToValueAtTime(1700,t+0.12);
    g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(0.12,t+0.02);g.gain.exponentialRampToValueAtTime(0.0001,t+0.2);
    o.connect(g).connect(master||actx.destination);o.start(t);o.stop(t+0.22);}
  initAudio();

  /* ---- speech ---- */
  var nlVoice=null,spUnlocked=false;
  function pickVoice(){if(!("speechSynthesis" in window))return;var vs=window.speechSynthesis.getVoices();nlVoice=vs.filter(function(v){return /^nl/i.test(v.lang);})[0]||null;}
  if("speechSynthesis" in window){pickVoice();window.speechSynthesis.onvoiceschanged=pickVoice;}
  function unlockSpeech(){if(spUnlocked||!("speechSynthesis" in window))return;try{var u=new SpeechSynthesisUtterance(" ");u.volume=0;u.lang="nl-NL";window.speechSynthesis.speak(u);spUnlocked=true;}catch(e){}}
  function speak(t){if(!("speechSynthesis" in window))return;try{var s=window.speechSynthesis;s.resume();if(s.speaking||s.pending)s.cancel();var u=new SpeechSynthesisUtterance(t);u.lang="nl-NL";if(nlVoice)u.voice=nlVoice;u.rate=0.95;u.pitch=1.1;talking=true;u.onend=function(){talking=false;};s.speak(u);}catch(e){}}

__LOOK_JS__
  /* ---- confetti ---- */
  var canvas=document.getElementById("fx"),ctx=canvas.getContext("2d"),parts=[];
  var reduce=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function resize(){var d=Math.min(window.devicePixelRatio||1,2);canvas.width=innerWidth*d;canvas.height=innerHeight*d;ctx.setTransform(d,0,0,d,0,0);}
  addEventListener("resize",resize);resize();
  function burst(x,y,n){if(reduce)n=Math.min(n,8);for(var i=0;i<n;i++){var a=Math.random()*6.283,sp=3+Math.random()*7;
    parts.push({x:x,y:y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp-3,g:0.22+Math.random()*0.12,size:6+Math.random()*8,
      rot:Math.random()*6.28,vr:(Math.random()-.5)*0.4,life:1,color:cc[(Math.random()*cc.length)|0]});}}
  function tick(){ctx.clearRect(0,0,canvas.width,canvas.height);
    for(var i=parts.length-1;i>=0;i--){var p=parts[i];p.vy+=p.g;p.x+=p.vx;p.y+=p.vy;p.rot+=p.vr;p.life-=0.012;
      if(p.life<=0||p.y>innerHeight+40){parts.splice(i,1);continue;}
      ctx.save();ctx.globalAlpha=Math.max(p.life,0);ctx.translate(p.x,p.y);ctx.rotate(p.rot);
      ctx.fillStyle=p.color;ctx.fillRect(-p.size/2,-p.size/2,p.size,p.size*0.6);ctx.restore();}
    requestAnimationFrame(tick);}
  requestAnimationFrame(tick);
  function bigBurst(){var y=innerHeight*0.4;burst(innerWidth*0.5,y,50);burst(innerWidth*0.28,y,22);burst(innerWidth*0.72,y,22);}
  function flashText(txt,x,y,color){var el=document.createElement("div");el.className="flash";el.textContent=txt;el.style.left=x+"px";el.style.top=y+"px";if(color)el.style.color=color;document.body.appendChild(el);setTimeout(function(){el.remove();},1300);}
  function centerOf(node){var r=node.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2,top:r.top};}

  /* ---- state ---- */
  var theme="dieren", mode="free", view="tiles";
  var items=[], byKey={}, idxOf={};
  var current=null, locked=false, stars=0, qTimer=null, CHOICES=3;
  function shuffle(a){for(var i=a.length-1;i>0;i--){var j=(Math.random()*(i+1))|0,t=a[i];a[i]=a[j];a[j]=t;}return a;}

  var homeSec=document.getElementById("home");
  var themeSec=document.getElementById("themeView");
  var themeGrid=document.getElementById("themeGrid");
  var themeTitle=document.getElementById("themeTitle");
  var tilesFree=document.getElementById("tilesFree");
  var tilesQuiz=document.getElementById("tilesQuiz");
  var sceneWrap=document.getElementById("sceneWrap");
  var replayBtn=document.getElementById("replay");
  var starsEl=document.getElementById("stars");
  var subtitle=document.getElementById("subtitle");
  var tabScene=document.getElementById("tabScene");
  var viewTabs=document.getElementById("viewTabs");
  var hasScene=true;
  function renderStars(){var n=Math.min(stars,10);starsEl.textContent=stars>0?(Array(n+1).join("⭐")+(stars>10?" +"+(stars-10):"")):"";}

  /* ---- HOME grid ---- */
  THEME_ORDER.forEach(function(tid){
    var t=THEMES[tid];
    var c=document.createElement("button"); c.className="theme-card"; c.type="button";
    c.dataset.t=tid;
    c.innerHTML='<span class="tEmoji"><img src="'+IMGS[tid][themePhoto[tid]]+'" alt="">'+(extraPhotos[tid]||[]).map(function(k){return '<img class="extra" src="'+IMGS[tid][k]+'" alt="">';}).join("")+'</span><span class="tName">'+t.title+'</span>';
    c.addEventListener("pointerdown",function(){ openTheme(tid); });
    themeGrid.appendChild(c);
  });
  setLook();
  document.addEventListener("visibilitychange",function(){if(!document.hidden){setLook();fitHome();}});
  addEventListener("hashchange",function(){setLook();fitHome();});

  /* ---- free tiles (per theme) ---- */
  function tileArt(a){var im=IMGS[theme]&&IMGS[theme][a.key];return im?'<img src="'+im+'" alt="">':(a.svg||a.emoji);}
  function buildTiles(){
    tilesFree.innerHTML="";
    items.forEach(function(a,i){
      var btn=document.createElement("button");
      btn.className="animal";btn.type="button";btn.setAttribute("aria-label",a.name);
      btn.innerHTML='<span class="emoji" aria-hidden="true">'+tileArt(a)+'</span><span class="name">'+a.name+'</span>';
      btn.addEventListener("pointerdown",function(){
        initAudio();resume();unlockSpeech();if(slap())return;
        var em=btn.querySelector(".emoji");em.classList.remove("pop");void em.offsetWidth;em.classList.add("pop");
        playSample(a.key,function(){speak(a.name);});
        var r=btn.getBoundingClientRect();burst(r.left+r.width/2,r.top+r.height/2,26);flashText(a.name,r.left+r.width/2,r.top);
      });
      tilesFree.appendChild(btn);
    });
  }
  tilesFree.addEventListener("pointerdown",function(e){
    if(e.target.closest(".animal"))return;initAudio();resume();unlockSpeech();sparkle();burst(e.clientX,e.clientY,10);
  });

  /* ---- scene handlers ---- */
  function clearSceneFx(){sceneWrap.querySelectorAll(".animal-node").forEach(function(n){n.classList.remove("a-bounce","a-shake","a-glow");});}
  sceneWrap.addEventListener("pointerdown",function(e){
    var node=e.target.closest(".animal-node"); if(!node) return;
    var key=node.getAttribute("data-key"); initAudio();resume();unlockSpeech();
    if(slap())return;
    animHold(node,2600);
    if(mode==="free"){
      node.classList.remove("a-bounce");void node.getBBox();node.classList.add("a-bounce");
      playSample(key,function(){speak(byKey[key].name);});
      var c=centerOf(node);burst(c.x,c.y,24);flashText(byKey[key].name,c.x,c.top);
    }else{
      if(locked)return;
      if(key===current.key){
        locked=true;node.classList.add("a-bounce","a-glow");bigBurst();
        flashText("Goed zo! 🎉",innerWidth/2,innerHeight*0.30,"#fff");stars++;renderStars();
        praise(byKey[key],function(){clearSceneFx();newQuestion();});
      }else{ node.classList.remove("a-shake");void node.getBBox();node.classList.add("a-shake");playQuestion(); }
    }
  });

  /* ---- beweging in de tekening ----
     Elke <g data-anim="..."> krijgt per frame een nieuwe transform. Eigen klok per
     item; getikte items (of hun hele rijstrook) staan even stil. Zie animate_scenes.py. */
  var AN={els:[],raf:0,last:0,W:1000,hold:{}};
  function anum(el,a,d){var v=el.getAttribute("data-"+a);return v==null?d:parseFloat(v);}
  function animSetup(){
    animStop();AN.els=[];AN.hold={};
    var svg=sceneWrap.querySelector("svg");if(!svg||reduce)return;
    AN.W=svg.viewBox.baseVal.width||1000;
    svg.querySelectorAll("[data-anim]").forEach(function(el){
      var m=/translate\(\s*([-\d.]+)[ ,]+([-\d.]+)\s*\)(?:\s*scale\(\s*([-\d.]+)\s*\))?/.exec(el.getAttribute("transform")||"");
      AN.els.push({el:el,t:el.getAttribute("data-anim"),x:m?+m[1]:0,y:m?+m[2]:0,s:m&&m[3]?+m[3]:1,
        v:anum(el,"v",20),face:anum(el,"face",1),dir:anum(el,"dir",1),r:anum(el,"r",40),a:anum(el,"a",NaN),p:anum(el,"p",3),
        py:anum(el,"py",0),peck:el.hasAttribute("data-peck"),lane:el.getAttribute("data-lane")||"",
        node:el.querySelector(".animal-node"),clock:el.hasAttribute("data-lane")?0:Math.random()*20,bb:null});
    });
  }
  function animStart(){if(!AN.els.length||AN.raf)return;AN.last=0;AN.raf=requestAnimationFrame(animStep);}
  function animStop(){if(AN.raf)cancelAnimationFrame(AN.raf);AN.raf=0;}
  function animHold(node,ms){
    var until=performance.now()+ms;
    AN.els.forEach(function(e){if(e.node===node){if(e.lane)AN.hold["L"+e.lane]=until;else e.holdUntil=until;}});
  }
  function bbOf(e){if(!e.bb){var b=e.el.getBBox();e.bb={cx:b.x+b.width/2,hw:Math.abs(b.width/2*e.s)};}return e.bb;}
  function laneM(e){
    if(e.M==null){var m=bbOf(e).hw;
      if(e.lane)AN.els.forEach(function(o){if(o.lane===e.lane)m=Math.max(m,bbOf(o).hw);});
      e.M=m+10;}
    return e.M;
  }
  function wrapX(e,t,dir,sx){
    /* zelfde lus-lengte voor de hele rijstrook -> onderlinge afstand blijft gelijk */
    var bb=bbOf(e),M=laneM(e),span=AN.W+2*M;
    var c=e.x+bb.cx*e.s+M+dir*e.v*t;
    c=((c%span)+span)%span-M;
    return c-bb.cx*sx;
  }
  function animStep(ts){
    AN.raf=requestAnimationFrame(animStep);
    var dt=AN.last?Math.min((ts-AN.last)/1000,0.1):0;AN.last=ts;
    var now=performance.now(),TAU=6.2832;
    for(var i=0;i<AN.els.length;i++){
      var e=AN.els[i],held=now<(e.lane?(AN.hold["L"+e.lane]||0):(e.holdUntil||0));
      if(!held)e.clock+=dt;
      var t=e.clock,x=e.x,y=e.y,rot=0,sign=1,sy=1,w=TAU/e.p;
      switch(e.t){
        case "drive":sign=e.face*e.dir;x=wrapX(e,t,e.dir,e.s*sign);if(!held)y-=0.8*Math.abs(Math.sin(t*7));break;
        case "fly":sign=e.face;x=wrapX(e,t,1,e.s*sign);y+=(isNaN(e.a)?10:e.a)*Math.sin(w*t);break;
        case "drift":x=wrapX(e,t,1,e.s);break;
        case "patrol":case "swim":{
          var leg=2*e.r/e.v,cyc=2*(leg+e.p),u=t%cyc,pos,dir,walking=true;
          if(u<leg){pos=-e.r+e.v*u;dir=1;}
          else if(u<leg+e.p){pos=e.r;dir=1;walking=false;}
          else if(u<2*leg+e.p){pos=e.r-e.v*(u-leg-e.p);dir=-1;}
          else{pos=-e.r;dir=-1;walking=false;}
          if(held)walking=false;
          x+=pos;sign=dir*e.face;
          if(e.t==="swim"){y+=1.6*Math.sin(t*1.8);rot=1.5*Math.sin(t*1.8+1);}
          else if(walking)y-=1.6*Math.abs(Math.sin(t*6));
          if(!isNaN(e.a))y+=e.a*Math.sin(t*1.6);
          if(e.peck&&!walking&&!held){var q=(u%e.p)/e.p;rot=sign*10*Math.max(0,Math.sin(q*TAU*2));}
          break;}
        case "hover":{var ph=w*t;x+=e.r*Math.sin(ph);y+=0.45*e.r*Math.sin(2*ph)+1.4*Math.sin(t*31);
          sign=(Math.cos(ph)>=0?1:-1)*e.face;break;}
        case "bob":y+=(isNaN(e.a)?3:e.a)*Math.sin(w*t);rot=2*Math.sin(w*t+1);break;
        case "hop":{var hu=t%e.p;if(hu<0.5)y-=(isNaN(e.a)?12:e.a)*Math.sin(Math.PI*hu/0.5);break;}
        case "breathe":sy=1+(isNaN(e.a)?1.6:e.a)/100*Math.sin(w*t);break;
        case "sway":rot=(isNaN(e.a)?4:e.a)*Math.sin(w*t);break;
        case "wiggle":{var wu=t%e.p;if(wu<0.9)rot=(isNaN(e.a)?5:e.a)*Math.sin(wu*45)*(1-wu/0.9);break;}
      }
      e.el.setAttribute("transform","translate("+x.toFixed(1)+","+y.toFixed(1)+")"+
        (rot?" rotate("+rot.toFixed(2)+",0,"+(e.py*e.s).toFixed(1)+")":"")+
        " scale("+(e.s*sign).toFixed(3)+","+(e.s*sy).toFixed(3)+")");
    }
  }

  /* ---- quiz ---- */
  /* juist: geluid, dan de naam, dan pas de volgende vraag (6 s als vangnet) */
  function praise(a,next){
    clearTimeout(qTimer);qTimer=setTimeout(next,6000);
    playSample(a.key,function(){speak(a.name);clearTimeout(qTimer);qTimer=setTimeout(next,1300);});
  }
  function playQuestion(){if(!current)return;replayBtn.classList.add("playing");
    playSample(current.key,function(){replayBtn.classList.remove("playing");});
    setTimeout(function(){replayBtn.classList.remove("playing");},2200);}
  function renderChoiceTiles(){
    var pool=shuffle(items.slice()),opts=[current];
    for(var i=0;i<pool.length&&opts.length<Math.min(CHOICES,items.length);i++){if(pool[i].key!==current.key)opts.push(pool[i]);}
    shuffle(opts);tilesQuiz.innerHTML="";
    opts.forEach(function(a){
      var btn=document.createElement("button");btn.className="animal";btn.type="button";
      btn.setAttribute("aria-label",a.name);
      btn.innerHTML='<span class="emoji" aria-hidden="true">'+tileArt(a)+'</span><span class="name">'+a.name+'</span>';
      btn.addEventListener("pointerdown",function(){chooseTile(a,btn);});
      tilesQuiz.appendChild(btn);
    });
  }
  function chooseTile(a,btn){
    initAudio();resume();unlockSpeech();if(locked||slap())return;
    if(a.key===current.key){
      locked=true;btn.classList.add("right");
      var em=btn.querySelector(".emoji");em.classList.remove("pop");void em.offsetWidth;em.classList.add("pop");
      bigBurst();flashText("Goed zo! 🎉",innerWidth/2,innerHeight*0.30,"#fff");stars++;renderStars();
      praise(current,newQuestion);
    }else{ btn.classList.remove("shake");void btn.offsetWidth;btn.classList.add("shake");playQuestion(); }
  }
  function sceneKeySet(){
    var o={}; sceneWrap.querySelectorAll(".animal-node").forEach(function(n){o[n.getAttribute("data-key")]=1;});
    return o;
  }
  function newQuestion(){
    locked=false;
    var pool=items;
    if(view==="scene"){
      var ks=sceneKeySet(), f=items.filter(function(a){return ks[a.key];});
      if(f.length) pool=f;
    }
    current=pool[(Math.random()*pool.length)|0];
    if(view==="tiles")renderChoiceTiles();
    clearTimeout(qTimer);qTimer=setTimeout(playQuestion,430);
  }
  replayBtn.addEventListener("pointerdown",function(){initAudio();resume();unlockSpeech();if(!locked)playQuestion();});

  /* ---- memory ----
     Elk plaatje twee keer, omgekeerd. Per beurt twee kaarten; een paar blijft open liggen
     (en pas dan klinkt het geluid), anders gaan ze na even terug dicht. */
  var memEl=document.getElementById("memory"),againBtn=document.getElementById("again"),memSizeEl=document.getElementById("memSize");
  var mem={gen:0,open:[],busy:false,found:0,total:0},memLast={};
  var memPairs=6;try{memPairs=parseInt(localStorage.getItem("geluidenspel.memPairs"),10)||6;}catch(e){}
  /* toeval: crypto als het kan, zodat elk spel echt anders ligt */
  function rnd(){try{return crypto.getRandomValues(new Uint32Array(1))[0]/4294967296;}catch(e){return Math.random();}}
  function mshuffle(a){for(var i=a.length-1;i>0;i--){var j=(rnd()*(i+1))|0,t=a[i];a[i]=a[j];a[j]=t;}return a;}
  function memOptions(n){var o=[3,4,6,8,10].filter(function(k){return k<n;});o.push(n);return o;}
  function memPairsNow(){var o=memOptions(items.length),best=o[0];o.forEach(function(k){if(k<=memPairs)best=k;});return best;}
  function buildMemSize(){
    memSizeEl.innerHTML="";var cur=memPairsNow(),opts=memOptions(items.length);
    opts.forEach(function(k){
      var b=document.createElement("button");b.type="button";b.className="tab"+(k===cur?" active":"");
      b.textContent=(k===items.length&&opts.length>1?"Alle ":"")+(2*k);b.setAttribute("aria-label",(2*k)+" kaarten");
      b.addEventListener("pointerdown",function(){initAudio();resume();unlockSpeech();memPairs=k;
        try{localStorage.setItem("geluidenspel.memPairs",String(k));}catch(e){}
        buildMemSize();newMemory();});
      memSizeEl.appendChild(b);
    });
  }
  function wrongSound(){ if(!actx) return; stopSound();
    /* zacht "oei-oei": twee dalende tonen, niet eng */
    var t=actx.currentTime;
    [[520,390,0],[390,290,0.2]].forEach(function(f){
      var o=actx.createOscillator(),g=actx.createGain(),s=t+f[2];
      o.type="triangle";o.frequency.setValueAtTime(f[0],s);o.frequency.exponentialRampToValueAtTime(f[1],s+0.17);
      g.gain.setValueAtTime(0.0001,s);g.gain.exponentialRampToValueAtTime(0.22,s+0.02);g.gain.exponentialRampToValueAtTime(0.0001,s+0.19);
      o.connect(g).connect(master||actx.destination);o.start(s);o.stop(s+0.21);
    });
  }
  function memArt(a){var im=IMGS[theme]&&IMGS[theme][a.key];return im?'<img src="'+im+'" alt="">':'<span class="e">'+(a.svg||a.emoji)+'</span>';}
  function memCols(n){
    if(innerWidth<620)return n<=6?3:n<=8?4:n<=12?3:4;
    return n<=6?3:n<=16?4:n<=20?5:6;
  }
  function memLayout(){
    /* zoveel kolommen dat alle kaarten zonder scrollen in beeld passen (waar dat kan) */
    var n=memEl.children.length,cols=memCols(n),rows=Math.ceil(n/cols),gap=12;
    memEl.style.gridTemplateColumns="repeat("+cols+",minmax(0,1fr))";
    var avail=innerHeight-memEl.getBoundingClientRect().top-24,card=(avail-gap*(rows-1))/rows;
    if(innerWidth<620){memEl.style.maxWidth="";return;}
    memEl.style.maxWidth=Math.round(Math.max(300,Math.min(900,card*cols+gap*(cols-1))))+"px";
  }
  function newMemory(){
    var pairs=memPairsNow(),pick=mshuffle(items.slice()).slice(0,pairs);
    mem={gen:mem.gen+1,open:[],busy:false,found:0,total:pairs};
    memEl.innerHTML="";againBtn.hidden=true;
    /* elke keer anders: opnieuw schudden zolang de legging te veel op de vorige lijkt */
    var id=theme+"|"+pairs,prev=memLast[id],deck,same,tries=0;
    do{deck=mshuffle(pick.concat(pick));same=0;
      if(prev&&prev.length===deck.length)deck.forEach(function(a,i){if(prev[i]===a.key)same++;});
    }while(prev&&same>deck.length/6&&++tries<40);
    memLast[id]=deck.map(function(a){return a.key;});
    var order=mshuffle(deck.map(function(_,i){return i;}));
    deck.forEach(function(a,i){
      var c=document.createElement("button");c.type="button";c.className="mcard deal";c.setAttribute("aria-label","Kaart");c._a=a;
      c.style.setProperty("--rot",(rnd()*5-2.5).toFixed(1)+"deg");
      c.style.setProperty("--r0",(rnd()*40-20).toFixed(0)+"deg");
      c.style.setProperty("--dx",(rnd()*60-30).toFixed(0)+"px");
      c.style.animationDelay=(order.indexOf(i)*45)+"ms";
      c.addEventListener("animationend",function(){c.classList.remove("deal");});
      c.innerHTML='<span class="in"><span class="b" aria-hidden="true"><span>'+THEMES[theme].emoji+'</span></span>'+
        '<span class="f" aria-hidden="true">'+memArt(a)+'</span></span>';
      c.addEventListener("pointerdown",function(){flipCard(c);});
      memEl.appendChild(c);
    });
    memLayout();
  }
  function flipCard(c){
    initAudio();resume();unlockSpeech();
    if(c.classList.contains("done")){
      if(slap())return;
      /* gevonden paar: tikken laat het geluid opnieuw horen */
      var im=c.querySelector(".f>*");im.style.animation="none";void im.offsetWidth;im.style.animation="";
      playSample(c._a.key);var r=c.getBoundingClientRect();burst(r.left+r.width/2,r.top+r.height/2,14);flashText(c._a.name,r.left+r.width/2,r.top);
      return;
    }
    if(mem.busy||c.classList.contains("open")||slap())return;
    c.classList.add("open");c.setAttribute("aria-label",c._a.name);mem.open.push(c);
    if(mem.open.length<2)return;
    var a=mem.open[0],b=mem.open[1],g=mem.gen;mem.open=[];mem.busy=true;
    if(a._a.key===b._a.key){
      setTimeout(function(){
        if(g!==mem.gen)return;
        a.classList.add("done");b.classList.add("done");
        playSample(a._a.key);
        var r=b.getBoundingClientRect();burst(r.left+r.width/2,r.top+r.height/2,26);flashText(a._a.name,r.left+r.width/2,r.top);
        mem.found++;mem.busy=false;
        if(mem.found===mem.total)setTimeout(function(){
          if(g!==mem.gen)return;
          bigBurst();flashText("Knap gedaan! 🎉",innerWidth/2,innerHeight*0.30,"#fff");againBtn.hidden=false;
        },1500);
      },450);
    }else{
      setTimeout(function(){if(g===mem.gen){wrongSound();[a,b].forEach(function(x){x.classList.remove("shake");void x.offsetWidth;x.classList.add("shake");});}},550);
      setTimeout(function(){
        if(g!==mem.gen)return;
        [a,b].forEach(function(x){x.classList.remove("open","shake");x.setAttribute("aria-label","Kaart");});
        mem.busy=false;
      },1600);
    }
  }
  againBtn.addEventListener("pointerdown",function(){initAudio();resume();unlockSpeech();newMemory();});
  addEventListener("resize",function(){if(view==="memory")memLayout();});

  /* ---- render + navigation ---- */
  var tabPlay=document.getElementById("tabPlay"),tabQuiz=document.getElementById("tabQuiz");
  var tabTiles=document.getElementById("tabTiles"),tabMemory=document.getElementById("tabMemory");
  var modeTabs=document.getElementById("modeTabs");
  /* tekening zo groot als past tussen de knoppen en de onderrand */
  function fitScene(){
    var svg=sceneWrap.querySelector("svg");if(!svg||sceneWrap.hidden)return;
    var vb=svg.viewBox.baseVal,full=sceneWrap.parentNode.clientWidth;
    var avail=innerHeight-(sceneWrap.getBoundingClientRect().top+scrollY)-20-(starsEl.hidden?0:starsEl.offsetHeight+4);
    sceneWrap.style.width=Math.round(Math.min(full,Math.max(200,avail)*vb.width/vb.height))+"px";
  }
  /* tegels: het aantal kolommen kiezen waarbij de plaatjes het grootst zijn en alles past */
  function fitTiles(){
    if(tilesFree.hidden)return;
    var n=items.length,W=tilesFree.clientWidth,gap=14,best=0,cols=0;
    var avail=innerHeight-(tilesFree.getBoundingClientRect().top+scrollY)-26;
    for(var c=2;c<=6;c++){var r=Math.ceil(n/c);
      var em=Math.min(((W-gap*(c-1))/c-16)/1.75,((avail-gap*(r-1))/r-68)/1.35,150);
      if(em>best+1){best=em;cols=c;}}
    var ok=innerWidth>=700&&best>=48;   /* klein scherm: gewone indeling, met scrollen */
    tilesFree.classList.toggle("fitted",ok);
    tilesFree.style.gridTemplateColumns=ok?"repeat("+cols+",1fr)":"";
    tilesFree.style.setProperty("--em",Math.floor(best)+"px");
  }
  /* startscherm: zelfde idee, zodat alle thema's zonder scrollen in beeld staan */
  function fitHome(){
    if(homeSec.hidden)return;
    var n=themeGrid.children.length,gap=16,best=0,cols=2,H=0;
    var avail=innerHeight-(themeGrid.getBoundingClientRect().top+scrollY)-homeSec.querySelector(".credit").offsetHeight-68;
    themeGrid.classList.toggle("fitted",innerWidth>=700);
    if(innerWidth<700)themeGrid.style.gridTemplateColumns="";
    else{
      var W=themeGrid.clientWidth;
      for(var c=2;c<=6;c++){var r=Math.ceil(n/c),h=(avail-gap*(r-1))/r,em=Math.min((W-gap*(c-1))/c-30,h-62);
        if(c*r-n>n-(r-1)*c)continue;                      /* gaten moeten op te vullen zijn met brede kaarten */
        if(em>best+1){best=em;cols=c;H=h;}}
      themeGrid.style.gridTemplateColumns="repeat("+cols+",minmax(0,1fr))";
      themeGrid.style.setProperty("--h",Math.floor(Math.min(H,best*1.25+110))+"px");
    }
    var gat=Math.ceil(n/cols)*cols-n;                     /* geen lege plek: de laatste kaart(en) dubbel breed */
    [].forEach.call(themeGrid.children,function(k,i){k.classList.toggle("breed",i>=n-gat);});
  }
  addEventListener("resize",function(){fitHome();if(!themeSec.hidden){fitScene();fitTiles();}});
  fitHome();

  function render(){
    stopSound();themeSec.classList.toggle("v-scene",view==="scene");
    clearTimeout(qTimer);locked=false;clearSceneFx();
    tabPlay.classList.toggle("active",mode==="free");
    tabQuiz.classList.toggle("active",mode==="quiz");
    tabTiles.classList.toggle("active",view==="tiles");
    tabScene.classList.toggle("active",view==="scene");
    tabMemory.classList.toggle("active",view==="memory");
    var memo=(view==="memory");
    modeTabs.hidden=memo;memEl.hidden=!memo;memSizeEl.hidden=!memo;if(memo)buildMemSize();
    if(!memo){mem.gen++;againBtn.hidden=true;}
    tilesFree.hidden=!(view==="tiles"&&mode==="free");
    tilesQuiz.hidden=!(view==="tiles"&&mode==="quiz");
    sceneWrap.hidden=!(view==="scene");
    if(view==="scene")animStart();else animStop();
    replayBtn.classList.toggle("show",mode==="quiz"&&!memo);
    starsEl.hidden=(mode!=="quiz"||memo);
    if(mode==="quiz"){stars=0;renderStars();}
    if(mode==="free"){try{window.speechSynthesis&&window.speechSynthesis.cancel();}catch(e){}}
    var sn=THEMES[theme].sceneName||"tekening";
    subtitle.textContent = memo ? "Zoek twee dezelfde kaarten!" : mode==="free"
      ? (view==="scene"?("Tik op "+(/^(erf|huis|podium)$/.test(sn)?"het ":"de ")+sn+"!"):"Tik op een plaatje!")
      : (view==="scene"?"Zoek wat je hoort!":"Wat hoor je?");
    fitScene();fitTiles();
    if(mode==="quiz"&&!memo)newQuestion();
    if(memo)newMemory();   /* pas na het verbergen van de andere weergaven: memLayout meet de vrije hoogte */
  }
  function openTheme(tid){
    initAudio();resume();unlockSpeech();
    theme=tid;var t=THEMES[tid];items=t.items;byKey={};idxOf={};
    items.forEach(function(a,i){byKey[a.key]=a;idxOf[a.key]=i;});
    root.style.setProperty("--th",themeColors[tid]);
    themeTitle.textContent=t.emoji+" "+t.title;
    var sc=document.getElementById("scene-"+tid);
    hasScene=!!sc;
    if(hasScene){ tabScene.textContent=t.sceneTab; sceneWrap.innerHTML=sc.innerHTML;
      sceneWrap.querySelectorAll("image[data-img]").forEach(function(im){im.setAttribute("href",IMGS[tid][im.getAttribute("data-img")]);});
      animSetup(); }
    else { sceneWrap.innerHTML=""; }
    tabScene.hidden=!hasScene;
    buildTiles();
    mode="free";view="tiles";
    homeSec.hidden=true;themeSec.hidden=false;
    render();
  }
  function goHome(){
    mem.gen++;stopSound();
    clearTimeout(qTimer);try{window.speechSynthesis&&window.speechSynthesis.cancel();}catch(e){}
    animStop();themeSec.hidden=true;homeSec.hidden=false;root.style.removeProperty("--th");setLook();fitHome();
  }
  document.getElementById("homeBtn").addEventListener("pointerdown",goHome);
  tabPlay.addEventListener("pointerdown",function(){initAudio();resume();unlockSpeech();mode="free";render();});
  tabQuiz.addEventListener("pointerdown",function(){initAudio();resume();unlockSpeech();mode="quiz";render();});
  tabTiles.addEventListener("pointerdown",function(){initAudio();resume();unlockSpeech();view="tiles";render();});
  tabScene.addEventListener("pointerdown",function(){initAudio();resume();unlockSpeech();view="scene";render();});
  tabMemory.addEventListener("pointerdown",function(){initAudio();resume();unlockSpeech();view="memory";render();});
})();
</script>
'''

# ---- foto's (realistische beelden) ----
EXTRA = ["muziek","werf","hulp","keuken"]     # thema's zonder getekende scene: enkel een foto-tekening
THEME_KEYS = {}
for tid in ["dieren","erf","wild","huis","klus","mensen","voertuigen"] + EXTRA:
    m = re.search(r"\n    %s: \{ title:(.*?)\]\}" % tid, HTML, re.S)
    THEME_KEYS[tid] = re.findall(r'key:"(\w+)"', m.group(1))
IMGS = {t: photos.theme_photos(t, ks) for t, ks in THEME_KEYS.items()}
IMGS = {t: v for t, v in IMGS.items() if v}
SCENE_SRC = {"dieren": SCENE_DIEREN, "erf": SCENE_ERF, "wild": SCENE_WILD, "huis": SCENE_HUIS,
             "mensen": SCENE_MENSEN, "klus": SCENE_KLUS, "voertuigen": SCENE_VOERT}
for t, spec in photos.SCENES.items():
    if t in IMGS and os.path.exists(os.path.join("real", t, "bg.webp")):
        SCENE_SRC[t] = photos.photo_scene(t, spec, IMGS[t])
print("foto-thema's:", sorted(IMGS), "foto-tekeningen:", [t for t in photos.SCENES if t in IMGS])

out = (HTML
  .replace("__SCENE_DIEREN__", SCENE_SRC["dieren"])
  .replace("__SCENE_ERF__", SCENE_SRC["erf"])
  .replace("__SCENE_WILD__", SCENE_SRC["wild"])
  .replace("__SCENE_HUIS__", SCENE_SRC["huis"])
  .replace("__SCENE_MENSEN__", SCENE_SRC["mensen"])
  .replace("__SCENE_KLUS__", SCENE_SRC["klus"])
  .replace("__SCENE_VOERTUIGEN__", SCENE_SRC["voertuigen"])
  .replace("__SCENE_EXTRA__", "\n".join('<template id="scene-%s">%s</template>' % (t, SCENE_SRC[t]) for t in EXTRA if t in SCENE_SRC))
  .replace("__LOOK_CSS__", open("look.css", encoding="utf-8").read()).replace("__LOOK_JS__", open("look.js", encoding="utf-8").read())
  .replace("__KERST_SVG__", look.kerst_svg())
  .replace("__IMGS__", json.dumps(IMGS, separators=(",",":")))
  .replace("__SOUNDS__", SOUNDS_JS))
open("app.html","w").write(out)
print("Wrote app.html:", os.path.getsize("app.html"), "bytes")
