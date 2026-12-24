  /* ---- look: kerst t/m 2 januari 2027 (lokale datum van het toestel), daarna de tijdloze look ----
     Voorproefje: zet #kerst of #fris achter het adres. */
  var KERST_TOT=new Date(2027,0,3), root=document.documentElement;
  var themeColors={dieren:"#8FCB62",erf:"#FFD54A",wild:"#F5A84B",voertuigen:"#62B8E8",hulp:"#F47C6C",werf:"#FFBF3C",
    klus:"#55C0AC",huis:"#F6A3BE",keuken:"#A5DCC6",mensen:"#BBA5EA",muziek:"#F99A78"};
  var kerstColors={dieren:"#C4212F",erf:"#1F7A4D",wild:"#F2B63D",voertuigen:"#FFF4DF",hulp:"#1F7A4D",werf:"#C4212F",
    klus:"#FFF4DF",huis:"#F2B63D",keuken:"#1F7A4D",mensen:"#C4212F",muziek:"#F2B63D"};
  var themePhoto={dieren:"koe",erf:"haan",wild:"leeuw",voertuigen:"auto",hulp:"brandweer",werf:"graafmachine",
    klus:"accuboor",huis:"wekker",keuken:"broodrooster",mensen:"lachen",muziek:"gitaar"};
  var extraPhotos={muziek:["piano","trompet"],mensen:["klappen","baby"]};            /* op een dubbel brede kaart */
  var kerst=null,ccFris=["#F47C6C","#FFD54A","#8FCB62","#62B8E8","#BBA5EA","#F5A84B"],ccKerst=["#C4212F","#F2B63D","#2E9A63","#FFFFFF","#CFE6F5"],cc=ccFris;
  function isKerst(){var h=location.hash;return h==="#kerst"?true:h==="#fris"?false:new Date()<KERST_TOT;}
  function setLook(){
    var k=isKerst();if(k===kerst)return;kerst=k;
    root.classList.toggle("kerst",k);cc=k?ccKerst:ccFris;
    document.getElementById("homeTitle").textContent=(k?"🎄 ":"🔊 ")+"Geluidenspel";
    var d=new Date(),nieuw=d.getMonth()===0||(d.getMonth()===11&&d.getDate()>=31);
    document.getElementById("homeSub").textContent=(k?(nieuw?"Gelukkig nieuwjaar! ":"Vrolijk kerstfeest! "):"")+"Kies een thema";
    document.querySelectorAll(".theme-card").forEach(function(c){var t=c.dataset.t;
      c.style.background=(k?kerstColors:themeColors)[t];
      c.classList.toggle("licht",k&&/^#(C4|1F)/.test(kerstColors[t]));});
    if(k&&!document.querySelector("#slinger svg"))slinger();
    if(k)sneeuw();
  }
  function slinger(){var kl=["#FF5A4E","#FFD24A","#5BD08A","#6CC6FF"],h="";
    for(var i=0;i<24;i++){h+='<svg viewBox="0 0 120 34"><path d="M0 2Q60 24 120 2" fill="none" stroke="#0A2233" stroke-width="2.5"/>'+
      [[20,8.5],[60,13],[100,8.5]].map(function(p,j){return '<g class="l"><path d="M'+(p[0]-5)+' '+(p[1]+4)+'q-2 12 5 15q7 -3 5 -15z" fill="'+kl[(i*3+j)%4]+'"/></g><rect x="'+(p[0]-4)+'" y="'+p[1]+'" width="8" height="5" rx="1.5" fill="#0A2233"/>';}).join("")+'</svg>';}
    document.getElementById("slinger").innerHTML=h;}
  function sneeuw(){
    var c=document.getElementById("sneeuw"),x=c.getContext("2d"),v=[],W=0,H=0,vorige=0;
    function maat(){W=c.width=innerWidth;H=c.height=innerHeight;}
    addEventListener("resize",maat);maat();
    for(var i=0;i<70;i++)v.push({x:Math.random(),y:Math.random(),r:1.5+Math.random()*3,f:Math.random()*6});
    function teken(t){
      x.clearRect(0,0,W,H);x.fillStyle="#fff";
      v.forEach(function(p){x.globalAlpha=.35+p.r/8;x.beginPath();x.arc(p.x*W+Math.sin(t/1800+p.f)*14,p.y*H,p.r,0,6.3);x.fill();});}
    if(matchMedia("(prefers-reduced-motion: reduce)").matches){teken(0);return;}
    (function stap(t){if(!kerst){removeEventListener("resize",maat);return;}requestAnimationFrame(stap);
      if(t-vorige<33)return;var dt=Math.min(t-vorige,80);vorige=t;       /* 30 beelden/s volstaat */
      v.forEach(function(p){p.y+=p.r*dt*.0000135;if(p.y>1.02){p.y=-.02;p.x=Math.random();}});teken(t);})(performance.now());
  }
