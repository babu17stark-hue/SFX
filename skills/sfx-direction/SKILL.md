---
name: sfx-direction
description: "Choose, place and mix sound effects by video genre and by moment, using the SFX library MCP (search_sfx / download_sfx / list_categories / get_sfx_info) or its HTTP API. Use whenever a video needs SFX selection or spotting — cinematic/trailer reveals, comedy/meme punchlines, mythology & ancient-history epics (earthy/mass sounds, never futuristic/electric), horror/thriller tension, Vox-style documentary explainers, finance/business, nature/travel, kids/cartoon, product/UI demos — or when asked 'which SFX for this scene?', 'add sounds to this edit', or to build an SFX plan (timestamp, sound, gain) for a script/storyboard."
---

# SFX Direction — right sound, right genre, right moment

A sound effect is never decoration: it tells the viewer *where we are, what era,
how big it is, and how to feel* before they consciously notice it. Picking a
whoosh because "it sounds cool" in a Bronze-Age myth scene breaks the world as
surely as a smartphone in a period painting. **Spotting rule:** one dominant
sonic palette per video; every cue must belong to that palette or be a deliberate,
motivated exception (see §7).

This skill is grounded in the actual library in this repo (1,794 files, audited
2026-12-14) — every `search_sfx` query below was tested and returns hits.
Library strengths: whoosh 242, swoosh 130, "cinematic" 434, riser 43, meme 82,
digital 78, glitch 49, paper 44, money 38, water 58, footstep 51, door 66,
plus ambient/drone beds, ocean/river, war drums, chant — imported 2026-12-14 (§8).
Known gaps (§8) have listed substitutes — never search a gap term and give up.

## 1. Workflow (always in this order)

1. **Name the genre + the moment's emotion**, not the object. "Ancient army
   approaching a village at dawn, dread" beats "add a drum sound".
2. **Lock the palette** from §3/§4 (era/material world). Write it down in the plan.
3. **Spot cues on the word/action**: a cue has a timestamp tied to a spoken word,
   a cut, or a visible contact (foot lands, door opens, head turns). No cue
   floats free. Silence (0.3–1.0 s) before a reveal *is* a cue.
4. **Search, then download**: `search_sfx("<query>", category, limit)` →
   `download_sfx(id, dest_dir)` (or API `GET /sfx?q=…`, `/sfx/{id}/download`).
   Try synonyms in order: whoosh→swoosh→swish; hit→impact→thud-substitute("deep hit").
5. **Place + gain** per §6. One-shots start −12…−6 dB under narration,
   transitions −10…−6 dB, beds (ambience/loops) −30…−20 dB. Final mix ≈ −14 LUFS.
6. **Vary every repeat** (different file or pitch ±5–10%). The identical hit
   twice reads as a copy-paste error. Density caps: explainer 1 cue / 5–15 s;
   meme/shorts only on punchlines; epic history: beds + 1 hero cue per beat.
7. **Check the anachronism list (§7)** before export. If a sound could not
   exist in the scene's world and isn't a deliberate joke/transition, cut it.

## 2. The palette rule — material worlds

Sounds carry materials. Build each video from **one material family**:

| World | Materials/sounds | Typical genres |
|---|---|---|
| **Earth & mass** (ancient, myth, prehistoric, tribal, epic history) | stone, wood, bone/leather thud, metal (sword/bell), fire, wind, rain, thunder, deep rumble, footsteps/gallop, crowds | mythology, ancient history, war epics, survival |
| **Void & cinema** (modern cinematic/trailer) | sub-boom, braam, long riser, deep whoosh, drone, glitch-as-stress, silence | trailers, reveals, brand films, true-crime opens |
| **Plastic & cartoon** (comedy/meme/kids) | boing, squeak, pop, bonk, record-scratch, rimshot, slide-whistle, ding | comedy, meme edits, kids' animation |
| **Digital & UI** (tech/product/modern office) | clicks, typing, notification, digital whoosh/glitch, error/success tones | product demos, SaaS, finance explainers |

Crossing worlds is allowed only as a **marked event**: a futuristic riser into a
time-travel/dream/cosmos cut, a record-scratch to break the 4th wall. Unmarked
crossing = mistake.

## 3. Genre matrix — what to use, what to avoid, search first

| Video type | Feel | USE (search_sfx queries) | AVOID |
|---|---|---|---|
| **Mythology / ancient history / epic** (§4) | massive, earthy, sacred, human-small-vs-world-big | `wind ambient`, `thunder storm`, `deep rumble`, `low horn`, `bell`, `footstep`, `gallop horse`, `stones`, `wood hit`, `metal hit`, `sword swish`, `fire`, `crowd applause`, `drip water`, `cave` | digital/electric/zap, glitch, UI clicks, cartoon boing/squeak, glass, sci-fi space, modern whoosh-risers as default |
| **Cinematic / trailer / reveal** | scale, awe, withheld-then-release | `riser cinematic`, `cinematic boom impact`, `cinematic woosh rise`, `braam` (1 hit — use sparingly), `deep hit`, `deep whoosh` (via `whoosh`), `drone deep`, `tension`, then **silence** | meme/cartoon sounds, UI clicks, cheerful ding, animal sounds |
| **Comedy / meme / Shorts** | timing is everything; sound = punchline punctuation | `meme funny`, `bonk`, `boing cartoon`, `pop comical`, `record scratch`, `rimshot`, `fail`, `squeak toy`, `ding` (via `bell`/success) | stacking 3 joke sounds on one beat; epic booms on small jokes (unless the *gap* is the joke) |
| **Horror / thriller / mystery** | dread from emptiness + one wrong sound | `tension drone`, `ominous`, `suspense orchestral`, `entering the dungeon`, `horror drone`, `tension`, `clock ticking tension`, `drone deep`, `horror scream`, `wind ambient`, `door creak`, `cave`, `rumble deep`, sudden `cinematic boom` (soft). Curiosity beats: `wind chimes`, `ethereal`, `mystery house`, `echoes from the past` (the word "curiosity" itself matches nothing) | busy whooshes, musical-comedy pops, anything cute |
| **Vox-style documentary explainer** (incl. stickman history) | crisp, curious, paper-and-maps tactility; SFX underline, never compete with VO | `paper stationery`, `whoosh` (short, low), `pop comical` (UI pop-ins), `click`, `typing keyboard`, `money` (finance bits), `camera shutter` (evidence/photo beats), `notification` | trailer braams/risers on every chapter; loud beds under narration |
| **Finance / business explainer** | calm authority, numbers feel tangible | `money`, `coin`, `paper stationery`, `digital click`, `success`, soft `whoosh` | horror drones, cartoon boings, explosions for "growth" |
| **Nature / travel / wildlife** | place sells the video; let the world be loud, VO ducks | `birds nature`, `rain ambient`, `wind ambient`, `water splash`, `wave splash`, `fire`, `thunder storm` | studio-clean digital transitions over landscapes |
| **Kids / cartoon animation** | bouncy cause-and-effect; every action gets a sound | `boing cartoon`, `squeak toy`, `pop comical`, `cartoon` hits, `bounce` (via cartoon), `bell` | horror tension, sub-booms, glitch |
| **Product / UI / tech demo** | the interface is the world | `digital click`, `typing keyboard`, `notification`, `glitch cinematic` (error states only), `error`, `success` | earthy/organic beds, animal/nature sounds |
| **True crime / investigation** | forensic coldness | `camera shutter`, `paper stationery`, `tension`, `clock ticking tension`, `drone deep` very low | meme sounds, upbeat dings |

## 4. Mythology & ancient history — the earthy/mass recipe (detailed)

Ancient worlds are **heavy, material, and slow**. The audience should *feel
weight*: stone on stone, feet in dust, wind over a ridge. Priority order:

| Moment | First choice (search) | Layer under it | Notes |
|---|---|---|---|
| Epic establishing / landscape reveal | `wind ambient` bed + `low horn` (distant, quiet) | `birds nature` if daytime peace | No riser. Scale comes from space + wind, not from a trailer build. |
| God/divine manifestation (deliberate exception allowed) | `angels singing` (1 file — treat as hero, don't repeat) **or** `bell` + `drone deep` | `thunder storm` far off | This is the *one* place a vast/void tone is motivated: the divine is not of the earthly world. Keep digital risers out; prefer bell/drone/thunder mass. |
| Army approaching / march | `gallop horse` + chopped `footstep` repeated, growing | `rumble deep` −24 dB | Build by density, not by a riser. |
| Battle clash / weapon swing | `sword swish`, `metal hit`, `wood hit` | `crowd applause`≠battle noise — use `crowd` shouting file low, or none | Short, dry, close. No glass (reads modern), no gunfoley. |
| Kingdom falls / earthquake / giant step | `deep rumble` + `stones` + soft `deep hit` | wind bed ducks −3 dB | Mass = low + stone + dust proxies (no dust file — gap, §8). |
| Temple / sacred place | `bell`, `drip water`, `cave` ambience | `fire` if ritual fire is on screen | Bell variants: heavy impact bells read temple-like. |
| Death of a hero / mourning | **silence**, then one soft `bell` | wind only | Restraint is the epic effect. No braam. |
| Village daily life (contrast beat) | `birds nature`, `water splash`, `footstep grass`, `fire` | — | Peace must sound ordinary so later destruction lands. |
| Time passing / generations | `wind ambient` morph → `rain ambient` | soft `low horn` at era change | Change the *weather*, not a digital sweep. |

**Ancient-history bans** (unless the joke/framing device is intentional and
signposted): `electric/zap`, `digital/glitch`, `sci-fi/space`, UI `click`,
`notification`, cartoon `boing/squeak`, `glass` breaks, camera/phone sounds,
synth risers. If a cue needs "futuristic energy" for drama, rebuild it from
earth: e.g. kratos-style power-up = `rumble deep` swelled + `low horn` +
`metal hit` stack, cut at the peak — mass, not electricity.

## 5. Moment spotting dictionary (any genre)

| Moment | Sound recipe | Search first |
|---|---|---|
| Scene/era transition | palette-correct whoosh/wipe, or weather change; match direction of motion | `whoosh`, `swoosh`, ancient: `wind ambient` |
| Big reveal (title, face, scale) | silence 0.5 s → riser (cinematic) **or** horn+wind swell (ancient) → soft deep hit on the reveal frame | `riser cinematic`, `deep hit`, `low horn` |
| Punchline / freeze-frame fail | record scratch **or** bonk/boing, alone, dry | `record scratch`, `bonk`, `boing cartoon`, `fail` |
| Punchline rimshot | short drum-roll substitute file | `rimshot` |
| Danger noticed (close-up) | ticking/tension bed starts, or single `tension` hit | `clock ticking tension`, `tension` |
| Horror sting | one wrong sound in emptiness: scream file, creak, drone spike | `horror scream`, `door creak`, `drone deep` |
| Time-lapse / montage | chopped footsteps/paper flips on beat grid | `footstep`, `paper stationery` |
| Flashback / memory / dream | **motivated** void exception: soft drone + muffled whoosh | `drone deep`, `sci fi space` (only here & sci-fi) |
| Money / graph rising | paper + coin/money ticks synced to numbers; success ding at the peak number only | `money`, `coin`, `success` |
| Error / wrong answer | glitch (digital worlds) or dry `error` tone | `glitch cinematic`, `error` |
| Door opens = new world | creak + room-tone change (wind/cave/birds starts) | `door creak`, then place's ambience |
| Chase | repeated gallop/footstep variants accelerating; whoosh only on turns | `gallop horse`, `footstep` |
| Victory | applause/crowd swell (ancient-safe), or success ding (modern-safe) | `crowd applause`, `success` |
| Text/number pop-in (explainer) | tiny pop or paper tick, −18 dB, on every *new* element only | `pop comical`, `paper stationery` |

## 6. Mixing & placement rules

- **Dialogue/VO is king.** Duck beds another −3…−6 dB while VO speaks; one-shot
  cues sit −12…−6 dB below VO level, hero moments may peak to −3 dB. Final:
  ≈ −14 LUFS integrated (YouTube/streaming), true-peak ≤ −1 dBTP.
- **Cut on the transient** and trim tails: whooshes 0.4–1.2 s, hits trimmed to
  ≤2 s decay unless the hit *is* the moment. 30–80 ms crossfades on beds/loops.
- **Pan/space**: transitions follow screen motion (left→right pan + whoosh);
  ancient/epic beds stay centred and wide-feeling via wind, not stereo tricks.
- **Never** stack two impacts, a riser *and* a whoosh, or a joke sound on a
  joke sound. One idea per beat.
- Pitch-shift repeats ±5–10% and alternate variants; the library is large
  (whoosh 242, cinematic 434) — variety is free, reusing one file is not.
- Leave `misc`-category meme files (82 `meme` hits) for comedy only; several
  are copyrighted-media rips — check `license_note` via `get_sfx_info` before
  publishing a monetised video anywhere.

## 7. Anachronism check (run before export)

Ask of every cue: *could this sound's source exist in this scene's world?*
- Ancient/myth: ban digital, electric, glass, camera, UI, cartoon, synth riser (§4).
- Cinematic/modern: ban cartoon boings/squeaks and meme rips unless comic intent.
- Explainer: ban trailer-scale booms/braams under routine narration.
- Kids/cartoon: ban horror tension, sub-booms, glitch stress sounds.
Deliberate exceptions must be *signposted* (a visual cut to the future/dream/
cosmos, or an obvious joke freeze-frame) — otherwise delete the cue.

## 8. Library gaps & substitutes (updated 2026-12-14: lotsofsounds import)

On 2026-12-14, 79 CC0 files were imported from the Lots of Sounds free
sample API (`imports/lotsofsounds-cc0/`, provenance in `provenance.json`,
source name `lotsofsounds-cc0`) in two batches:
batch 1 (38) — **ocean ×8, river ×3, war/tribal drums ×6, chant/choir ×4,
heartbeat ×3, whisper ×3, gong ×3, explosion ×5, electric ×3**;
batch 2 (41) — **ambient ×13** (forest/night/cave/rain/wind/thunder beds),
**thriller/mystery drones+ cues ×11, cinematic-myth ×4** (temple drone,
orchestral/epic toms, echoes-from-the-past choir — note: the API returns
*nothing* for literal `mythology epic`/`ancient ceremony` queries, so myth
coverage is built from these + the earth palette in §4), **trailer ×6**
(boom impact, rise, woosh stinger), **curiosity ×3, tension-build ×4**.
Search them directly now (`ocean`, `war drums`, `chant`, `tension drone`,
`cave ambience`, `cinematic boom impact`) — filenames carry the `fs-<id> - `
provenance prefix and catalog tags include the API tags.

Still missing (use substitute): **ancient (as a term), thud, dust = 0.**

| Missing | Substitute from this library |
|---|---|
| Thud (single soft impact) | `deep hit` at low gain, or `wood hit` |
| Dust / earth-aftermath | `rumble deep` + `stones` + `wind ambient` swell |
| Ancient *named* sounds | build from earth palette (§4) — there is no "ancient" file, by design |

Strong-but-check-carefully: `braam` has exactly 1 file; `angels singing` 1;
`fail` 1; `success` 1. Spending a singleton spends it for the whole video.

## 9. Catalog query craft

- `search_sfx` token-matches id+filename+tags (substring), scored; `category`
  filters: `transition, impact, ui-click, nature-loop, animals, cartoon,
  crowd-voice, glass-break, vehicle, camera, misc`.
- Short query first (`whoosh`), then add a discriminator (`deep whoosh hit`).
  Synonyms that work here: swoosh/swish, cinematic (434 hits — always pair with
  a second word), tension, riser, meme, stationery (paper), footsteps.
- Add new packs: drop files into a source folder →
  `python scripts/build_catalog.py --copy` → commit/push this repo → other
  machines `git pull`. Downloads then resolve from GitHub into the local cache.

## 10. Pre-export checklist

- [ ] Palette locked (§2) and matches the video's world/era on every cue
- [ ] Every cue spotted to a word, cut, or visible contact; silences intended
- [ ] No repeat of the identical file; variants/pitch used (§6)
- [ ] VO intelligible throughout; beds ducked; final ≈ −14 LUFS, peaks ≤ −1 dBTP
- [ ] Anachronism check (§7) passed; exceptions are signposted
- [ ] Gap substitutes (§8) used where the library has no real sound
- [ ] License notes checked for monetised/public use (`get_sfx_info`)
