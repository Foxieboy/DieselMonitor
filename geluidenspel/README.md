# Geluidenspel — peuterspel

Een simpel, peuterproof geluidenspel (±2,5 jaar). Op de startpagina kies je
een **thema**; elk thema heeft dezelfde opzet. Volledig zelfstandige
`index.html` (geen server nodig): alle geluiden zitten als data-URI's in de
pagina ingesloten.

Live (via GitHub Pages): `…/DieselMonitor/geluidenspel/`

## Thema's

- 🐮 **Boerderij** (8) — koe, paard, ezel, varken, schaap, geit, hond, poes
- 🐔 **Het erf** (10) — kip, haan, eend, gans, kalkoen, duif, kraai, kikker, bij, muis
- 🦁 **Wilde dieren** (12) — leeuw, tijger, aap, olifant, uil, wolf, vos, nijlpaard, neushoorn,
  gorilla, papegaai, adelaar
- 🚗 **Voertuigen** (9) — auto, motor, fiets, trein, brandweer, traktor, boot, vliegtuig, helikopter
- 🏠 **In huis** (9) — kloppen, wekker, klok, stofzuiger, wasmachine, tandenborstel, wc, water, blikje
- 🏗️ **Bouwwerf** (8) — hijskraan, graafmachine, kiepwagen, betonmolen, wals, drilboor, cirkelzaag, slijpmachine
- 🔧 **Klussen & tuin** (10) — hamer, handzaag, boor, accuboor, klopboor, drilboor, schuurmachine,
  kettingzaag, schaar, grasmaaier
- 👶 **Mensen** (8) — lachen, niezen, hoesten, klappen, baby, voetstappen, snurken, drinken
- 🚨 **Hulpdiensten** (9) — politie, ziekenwagen, brandweer, takelwagen, helikopter, reddingsboot, politiehond, walkietalkie, rookmelder
- 🍳 **Keuken** (9) — mixer, blender, fluitketel, popcorn, microgolf, pan, koffie, broodrooster, glas
- 🎵 **Muziek** (10) — piano, gitaar, viool, trompet, fluit, saxofoon, xylofoon, harp, tuba, trommel
- ➕ ruimte voor meer thema's (zie *Nieuw thema toevoegen*)

## Uiterlijk

- **Kerst** (t/m 2 januari 2027, volgens de datum van het toestel): besneeuwd avondlandschap, lichtslinger,
  sneeuw en kaarten met een sneeuwrand.
- **Fris** (daarna, vanzelf): witte startpagina met grote kleurvlakken en echte foto's; elk thema vult het
  scherm met zijn eigen kleur.
- Voorproefje: `index.html#fris` of `index.html#kerst`. Code: `src/look.css`, `src/look.js` (einddatum in
  `KERST_TOT`) en `src/look.py` (landschap).

## Speelvormen (per thema)

Twee schakelaars combineren tot vier varianten:

- **🎨 Vrij spelen** — tik op een plaatje → geluid, naam in beeld, confetti.
- **❓ Quiz** — je hoort een geluid, de peuter kiest het juiste plaatje.
  Goed → confetti + ⭐ + de naam wordt uitgesproken; fout → het plaatje
  wiebelt en het geluid speelt opnieuw. Geen straf, nooit "game over".
- **🔲 Tegels** — grote knoppen.
- **🌳 Tekening** — alles in één grote habitat-illustratie (boerderij voor
  dieren, straat voor voertuigen). In de quiz wordt dit "zoek-in-de-tekening".

**🃏 Memory** (derde weergave, voor elk thema): elk plaatje van het thema ligt
twee keer omgekeerd op tafel. Per beurt draai je twee kaarten om; een paar
blijft open liggen en pas dan klinkt het geluid. Geen paar → een zacht
"oei-oei"-geluidje, de kaarten wiebelen en gaan terug dicht. Alles gevonden →
confetti en "🔄 Nog eens". Op een al gevonden kaart tikken laat het geluid
opnieuw horen; gesloten kaarten blijven stil. Bovenaan kies je het aantal kaarten (6, 8, 12, … of
alle); de keuze wordt onthouden. Bij een kleiner aantal komt telkens een
willekeurige selectie plaatjes op tafel. Elk spel wordt opnieuw geschud (en
herschud als het te veel op de vorige legging lijkt), de kaarten vallen in
willekeurige volgorde op tafel en liggen telkens een tikje anders scheef. De
kaarten schalen mee zodat het hele spel zonder scrollen in beeld past.

**Gemaakt voor de iPad.** Staand en liggend past elke weergave zonder scrollen in beeld:
`fitTiles()` kiest het aantal kolommen met de grootste plaatjes, `fitScene()` schaalt de
tekening. Er klinkt altijd maar een geluid tegelijk (een nieuwe tik stopt het vorige, de naam
volgt na het geluid) en een hele hand op het scherm telt als een tik.

**Even luid.** `src/loudness.py` brengt bij het bouwen alle geluiden op -16 LUFS (met
begrenzer); het resultaat wordt bewaard in `src/sounds_norm.json`.

**Bewegende tekeningen.** In de tekening-weergave leeft alles: vogels en het
vliegtuig vliegen traag van links naar rechts door de lucht, het verkeer rijdt
(alle auto's even snel, dus ze botsen nooit), dieren wandelen heen en weer en
pikken of grazen, de kikker springt, de bij zweeft, wolken drijven voorbij.
Alles beweegt bewust traag, zodat een peuter het makkelijk kan aantikken; wie
iets aantikt laat het (of de hele rijstrook) even stilstaan. Met de
toestelinstelling "Beperk beweging" staat alles stil.

De Nederlandse namen worden (als bonus) uitgesproken via de voorleesstem van
het toestel; de geluiden zelf zijn opnames en spelen altijd af.

## Realistische foto's

Foto's worden gegenereerd met beeldmodellen op Hugging Face (FLUX.1-schnell) of,
voor de keuken en de hulpdiensten, met Nano Banana in de Gemini-app (verknipt met `src/splits.py`),
op een effen groen/magenta/blauw scherm, en daarna uitgeknipt met
`src/cutout.py` (chroma-key). Een thema schakelt pas over op foto's (tegels én
een foto-tekening met bewegende dieren) als alle items een foto hebben.
Klaar: **Boerderij**, **Het erf**, **Wilde dieren**, **Voertuigen** (met verkeer in twee richtingen), **In huis**, **Klussen & tuin**, **Mensen** (speelkamer met bank). **Muziek** (podium met tien instrumenten). **Bouwwerf**. **Keuken** (aanrecht, plank en tafel). **Hulpdiensten** (kade met verkeer, boot en steiger).
Prompts: `src/photo_prompts.json`; posities/bewegingen: `src/photos.py`.

## Geluiden — bron & licentie

Echte opnames komen uit meerdere vrij gelicentieerde bronnen:
- **ESC-50** (https://github.com/karolpiczak/ESC-50) — boerderijdieren, **CC BY-NC 3.0**
- **YashNita/Animal-Sound-Dataset** — leeuw, aap, ezel
- **Animal-Sound-Dataset-Research-2019-Sri-Lanka** — olifant, **CC BY-4.0**
- **raimonvibe/animalguesses-web** — paard, eend, tijger, uil, geit, gans, kalkoen, duif, muis,
  wolf, vos, nijlpaard, neushoorn, gorilla, papegaai, adelaar, **MIT**
- **ESC-50** — ook de thema's *In huis* en *Mensen*, **CC BY-NC 3.0**
- **Boormachine** (*Klussen & tuin*) — samengesteld uit twee echte opnames
  (`src/boor_echt.py`): een boor die aanslaat en optoert (voorbeeldopname uit
  mikesmales/Udacity-ML-Capstone) en een boor die in de muur bijt
  (UrbanSound8K / Freesound 103199, **CC BY-NC 3.0**), met een uitloop waarin de
  toon zakt.
  Daarnaast staan drie boormachines als eigen tegel, elk met hun eigen echte
  opname: **Accuboor** (optoeren), **Klopboor** (in de muur, Freesound 103199) en
  **Drilboor** (breekhamer, UrbanSound8K / Freesound 103074, **CC BY-NC 3.0**).
- **Muziekinstrumenten** — per instrument een kort deuntje (`src/build_sounds_muziek.py`),
  samengesteld uit echte noten-opnames van nbrosowsky/tonejs-instruments (**CC BY 3.0**;
  oorspronkelijk VSCO2, Iowa, Karoryfer); de trommel uit slagen van een echte lage trommel
  (OLPC Berklee Sound Library via Tonejs/audio, **CC BY 3.0**).
- **Bouwwerf** — `src/build_sounds_werf.py`: echte dieselmotoren (ESC-50, **CC BY-NC 3.0**) met
  gesynthetiseerde piep, hydrauliek, trommel en trilrol; hijskraan, slijpmachine en cirkelzaag zijn
  volledig **gesynthetiseerd**; de drilboor is een echte opname (UrbanSound8K).
- **Hulpdiensten** en **Keuken** — `src/build_sounds_hulp.py` en `src/build_sounds_keuken.py` (hulpjes in
  `src/geluid.py`). Echt: tweetonige politiesirene, hond, motoren, brekend glas en schenken (ESC-50, **CC BY-NC 3.0**),
  helikopter, bakpan en microgolfpiep (Pixabay-licentie). De rest is **gesynthetiseerd**; per geluid staat de bron in
  `src/credits_hulp.json` en `src/credits_keuken.json`.
- **Schuurmachine** (*Klussen & tuin*) — **gesynthetiseerd** (`src/schuur_synth.py`):
  brommende motor (~190 Hz, aan- en uitlopend), trillend schuurplateau en het
  schurende geruis van schuurpapier op hout; er was geen vrije echte opname
  bereikbaar.

Per item is één fragment gekozen, kort geknipt en genormaliseerd. Enkele geluiden zonder ESC-50-bron zijn **gesynthetiseerd**
(`src/add_synth.py`): de **fietsbel**, de **motor** (optrekkend motorgeluid) en
de **boottoeter**. Exacte bronbestanden staan in `src/credits*.json`.
(De uil is inmiddels vervangen door een echte opname.)

## Opnieuw bouwen

Vereist internettoegang tot `raw.githubusercontent.com` en `ffmpeg`
(bijv. via `pip install imageio-ffmpeg`).

```bash
cd src
python3 build_sounds.py             # dieren  -> sounds_dieren.json
python3 build_sounds_voertuigen.py  # voertuigen -> sounds_voertuigen.json
python3 animate_scenes.py           # scene_base/*.svg + bewegingen -> scene_*.svg
python3 build_app.py                # bouwt app.html (= ../index.html) uit scene_*.svg + sounds_*.json
```

## Nieuw thema toevoegen

1. Maak `src/sounds_<thema>.json` (map key → data-URI mp3).
Alle zes thema's hebben inmiddels een eigen tekening. Een thema zonder
`scene_<thema>.svg` toont alleen de tegel-weergave (de weergave-schakelaar
wordt dan verborgen). In tekening-weergave stelt de quiz alleen vragen over
items die echt in de tekening staan.

2. Teken `src/scene_<thema>.svg` met per item een
   `<g class="animal-node" data-key="<key>">…</g>` (met een transparant
   `<rect class="hit">` als ruim tikvlak).
3. Voeg het thema toe in `build_app.py` (`sounds`, `SCENE_*`, en het
   `THEMES`/`THEME_ORDER`-blok met items en emoji's) en herbouw.

Bestaat er geen passende emoji (zoals voor een stofzuiger)? Geef het item
dan een `svg:'<svg viewBox="0 0 100 100">…</svg>'` mee naast `emoji:`; de
tegel toont dan die tekening. Zie `src/icon_*.svg`.

Het thema *Klussen & tuin* gaat een stap verder: de tekeningen in
`src/tools/*.svg` worden hergebruikt voor zowel de tegel als de scene, zodat
die twee niet uit elkaar kunnen lopen. De cirkelzaag is bewust weggelaten
(klinkt te veel als boor/kettingzaag); het geluid staat klaar in
`src/sounds_klus_cirkelzaag.json`.

## Bestanden

- `index.html` — het volledige spel (gegenereerd, geluiden ingesloten).
- `src/build_app.py` — bouwt de multi-thema pagina (HTML/CSS/JS + inbedding).
- `src/build_sounds*.py` — sourcet/verwerkt de audiofragmenten.
- `src/scene_base/*.svg` — de habitat-tekeningen (illustratie, vector).
- `src/animate_scenes.py` — zegt per item hoe het beweegt (`data-anim`) en
  schrijft `src/scene_*.svg`; de beweging zelf zit in `build_app.py`.
- `src/sounds_*.json`, `src/credits*.json` — geluiden + bronvermelding.
