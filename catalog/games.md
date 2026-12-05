# Медиа 200 слотов

Места среди слотов рассчитаны по обороту за 5 ноября — 4 декабря 2026 года. В этих карточках 8 871 файл. Каждый кадр, видеозапись и аудиофайл учтены один раз. Полный индекс также хранит 390 файлов архивных игр и 17 дополнительных материалов без подтверждённой привязки к игре.

## Как найти сцену

[Выбрать тему по кадрам и записям](topics/README.md) — экраны выигрыша, вход и выход из бонуса, маскоты, символы, фон, звук, меню, тайминги и рисовка.

Из корня комплекта запустите поиск по названию игры или ключу из таблицы. В ответе будут исходный заголовок наблюдения, тип источника и ID подходящих файлов.

```bash
python atlas_index.py search "выход" --game "Snake Temple" --kind image --limit 3
python atlas_index.py search "итог" --game "uppercut/phoenix-1000" --kind image --limit 3
python atlas_index.py get 060b88567277478b239a
```

У Phoenix 1000 на кадре `060b88567277478b239a` видны надпись **TOTAL WIN**, сумма **10,000.00** и **6 FREE SPINS PLAYED**. Связанная запись имеет ID `7037d678fa6eab93ff60`. Кадр снят в интервале 189,23–189,83 с от открытия окна этого повтора. Интервал помогает найти сцену в видео. Для замера самой анимации нужны её видимые начало и конец. [Официальный повтор](https://uppercut.live.stake-engine.com/phoenix-1000/v15/?replay=true&game=019b2c00-4576-7a99-ad72-c46ae7fa4868&version=1&mode=BASE&event=700381&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Игры по обороту

| Место | Карточка игры | Студия | Ключ для поиска | Кадры | Видео | Аудио | Всего |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | [Waylanders Forge](cards/001-waylanders-forge.md) | Valkyrie | `valkyrie/waylanders-forge` | 67 | 2 | 1 | 70 |
| 2 | [Ganja Snail](cards/002-ganja-snail.md) | Donut Gaming | `donut-gaming/ganja-snail` | 50 | 2 | 1 | 53 |
| 3 | [Odins Vault](cards/003-odins-vault.md) | Valkyrie | `valkyrie/odins-vault` | 82 | 2 | 1 | 85 |
| 4 | [Candy Swipe MatchWin™](cards/004-candy-swipe.md) | Coreffect Interactive | `coreffect-interactive/candy-swipe` | 23 | 0 | 0 | 23 |
| 5 | [Private Jet](cards/005-private-jet.md) | Paperclip Gaming | `paperclip/private-jet` | 41 | 1 | 1 | 43 |
| 6 | [Bank Basher 2 Vegas](cards/006-48-bank-basher-2.md) | Twist Gaming | `twist/48-bank-basher-2` | 21 | 0 | 0 | 21 |
| 7 | [Graffiti Ways](cards/007-graffiti-ways.md) | Colorful Play | `colorful-play/graffiti-ways` | 60 | 1 | 0 | 61 |
| 8 | [Day Zero Outbreak](cards/008-day-zero-outbreak.md) | Donut Gaming | `donut-gaming/day-zero-outbreak` | 17 | 0 | 0 | 17 |
| 9 | [Lokis Vault](cards/009-the-lokis-vault.md) | Valkyrie | `valkyrie/the-lokis-vault` | 75 | 2 | 1 | 78 |
| 10 | [Tongue Game](cards/010-40-tongue-game.md) | Twist Gaming | `twist/40-tongue-game` | 20 | 0 | 0 | 20 |
| 11 | [Candy Dash 2](cards/011-candy-dash-2.md) | Paperclip Gaming | `paperclip/candy-dash-2` | 66 | 1 | 0 | 67 |
| 12 | [Arch Angel](cards/012-arch-angel.md) | Donut Gaming | `donut-gaming/arch-angel` | 15 | 0 | 0 | 15 |
| 13 | [Gummy Outlaws](cards/013-gummy-outlaws.md) | Spinify | `spinify/gummy-outlaws` | 22 | 1 | 0 | 23 |
| 14 | [Wizard 2000](cards/014-wizard-2000.md) | Titan Gaming | `titan/wizard-2000` | 86 | 2 | 0 | 88 |
| 15 | [Lazy Vampire](cards/015-lazy-vampire.md) | Paperclip Gaming | `paperclip/lazy-vampire` | 14 | 0 | 0 | 14 |
| 16 | [Kraken Slayer](cards/016-kraken-slayer.md) | Paperclip Gaming | `paperclip/kraken-slayer` | 41 | 1 | 1 | 43 |
| 17 | [Retro Gangster](cards/017-retro-gangster.md) | Valkyrie | `valkyrie/retro-gangster` | 52 | 1 | 0 | 53 |
| 18 | [Phoenix 2000](cards/018-phoenix-2000.md) | Uppercut Gaming | `uppercut/phoenix-2000` | 15 | 0 | 0 | 15 |
| 19 | [Bearclaw](cards/019-bearclaw.md) | Terminal Games | `terminal-games/bearclaw` | 22 | 0 | 0 | 22 |
| 20 | [Ravens Revenge](cards/020-ravens-revenge.md) | Valkyrie | `valkyrie/ravens-revenge` | 16 | 0 | 0 | 16 |
| 21 | [Roosters 3](cards/021-24_roosters3.md) | Massive Studios | `massive/24_roosters3` | 35 | 2 | 2 | 39 |
| 22 | [Midas Squares](cards/022-midas-squares.md) | Paperclip Gaming | `paperclip/midas-squares` | 18 | 0 | 0 | 18 |
| 23 | [Journeys End TitanWays](cards/023-journeys-end-titanways.md) | Valkyrie | `valkyrie/journeys-end-titanways` | 58 | 1 | 0 | 59 |
| 24 | [Hellborn](cards/024-hellborn.md) | Elevation | `elevation/hellborn` | 47 | 1 | 1 | 49 |
| 25 | [Waylanders Cup](cards/025-waylanders-cup.md) | Valkyrie | `valkyrie/waylanders-cup` | 80 | 1 | 0 | 81 |
| 26 | [Hooked](cards/026-hooked.md) | Valkyrie | `valkyrie/hooked` | 16 | 1 | 0 | 17 |
| 27 | [Red Strike](cards/027-red-strike.md) | Valkyrie | `valkyrie/red-strike` | 79 | 2 | 0 | 81 |
| 28 | [Midas Multiplier](cards/028-midas-multiplier.md) | Valkyrie | `valkyrie/midas-multiplier` | 57 | 2 | 0 | 59 |
| 29 | [Candy Dash](cards/029-candy-rush.md) | Paperclip Gaming | `paperclip/candy-rush` | 16 | 1 | 1 | 18 |
| 30 | [Tome Of Hades](cards/030-tome-of-hades.md) | Valkyrie | `valkyrie/tome-of-hades` | 57 | 2 | 1 | 60 |
| 31 | [Dragonspire Frostfall](cards/031-dragonspire-frostfall.md) | Paperclip Gaming | `paperclip/dragonspire-frostfall` | 82 | 2 | 1 | 85 |
| 32 | [Chocolate 98](cards/032-chocolate-98.md) | Creative City | `creative-city/chocolate-98` | 55 | 2 | 0 | 57 |
| 33 | [Super Wild Cat](cards/033-20_wildcat.md) | Massive Studios | `massive/20_wildcat` | 20 | 1 | 1 | 22 |
| 34 | [Sieged](cards/034-sieged.md) | Meta Gaming | `meta-gaming/sieged` | 20 | 1 | 1 | 22 |
| 35 | [Zeus Dash](cards/035-zeus-dash.md) | Paperclip Gaming | `paperclip/zeus-dash` | 20 | 1 | 1 | 22 |
| 36 | [Glitch World](cards/036-glitch-world.md) | Keyframe Gaming | `keyframe-gaming/glitch-world` | 41 | 1 | 1 | 43 |
| 37 | [Book of Death](cards/037-book-of-death.md) | Valkyrie | `valkyrie/book-of-death` | 17 | 1 | 1 | 19 |
| 38 | [Retail Rampage](cards/038-retail-rampage.md) | Donut Gaming | `donut-gaming/retail-rampage` | 24 | 1 | 1 | 26 |
| 39 | [Fenrir Unchained](cards/039-fenrir-unchained.md) | Valkyrie | `valkyrie/fenrir-unchained` | 57 | 2 | 1 | 60 |
| 40 | [Welcome To Miami](cards/040-70-sta.md) | Twist Gaming | `twist/70-sta` | 67 | 2 | 1 | 70 |
| 41 | [Bank Basher](cards/041-31_97.md) | Twist Gaming | `twist/31_97` | 122 | 3 | 1 | 126 |
| 42 | [Ares No Mercy](cards/042-ares-no-mercy.md) | Titan Gaming | `titan/ares-no-mercy` | 28 | 1 | 1 | 30 |
| 43 | [GODDESS OF AETHERIA](cards/043-goddess-of-olympus.md) | POEZ | `poez/goddess-of-olympus` | 21 | 0 | 0 | 21 |
| 44 | [Vice Cash](cards/044-vice-cash.md) | Colorful Play | `colorful-play/vice-cash` | 21 | 0 | 1 | 22 |
| 45 | [Black Out](cards/045-black-out.md) | Donut Gaming | `donut-gaming/black-out` | 21 | 0 | 0 | 21 |
| 46 | [chop](cards/046-55-chop.md) | Twist Gaming | `twist/55-chop` | 25 | 1 | 1 | 27 |
| 47 | [Deal with the Devil](cards/047-deal-with-the-devil.md) | Paperclip Gaming | `paperclip/deal-with-the-devil` | 23 | 0 | 0 | 23 |
| 48 | [Prison Break](cards/048-prison-break.md) | Butter | `butter/prison-break` | 24 | 1 | 1 | 26 |
| 49 | [Coins and Cauldrons](cards/049-coins-and-cauldrons.md) | Meta Gaming | `meta-gaming/coins-and-cauldrons` | 68 | 2 | 1 | 71 |
| 50 | [Croco Dollar](cards/050-croco-dollar.md) | Evoslot | `evoslot/croco-dollar` | 19 | 1 | 1 | 21 |
| 51 | [Don Vito](cards/051-don-vito.md) | Donut Gaming | `donut-gaming/don-vito` | 45 | 2 | 0 | 47 |
| 52 | [Hidden Pond](cards/052-hidden-pond.md) | Meta Gaming | `meta-gaming/hidden-pond` | 24 | 1 | 1 | 26 |
| 53 | [Kaiju Crashout](cards/053-kaiju-crashout.md) | Black Coffee Studios | `black-coffee-studios/kaiju-crashout` | 24 | 2 | 1 | 27 |
| 54 | [Rivals](cards/054-rivals.md) | Terminal Games | `terminal-games/rivals` | 24 | 1 | 0 | 25 |
| 55 | [Drac's Stacks](cards/055-1_dracstacks.md) | Massive Studios | `massive/1_dracstacks` | 21 | 1 | 1 | 23 |
| 56 | [Fat Fruits 2](cards/056-fat-fruits-2.md) | Pocket Play | `pocket-play/fat-fruits-2` | 19 | 1 | 1 | 21 |
| 57 | [123](cards/057-123.md) | Creative City | `creative-city/123` | 22 | 0 | 1 | 23 |
| 58 | [Haunted Duels](cards/058-haunted_duels.md) | Evoslot | `evoslot/haunted_duels` | 60 | 2 | 1 | 63 |
| 59 | [Raid Bound](cards/059-raid-bound.md) | Meta Gaming | `meta-gaming/raid-bound` | 28 | 1 | 1 | 30 |
| 60 | [Immortal](cards/060-immortal.md) | Terminal Games | `terminal-games/immortal` | 26 | 1 | 0 | 27 |
| 61 | [Final Impact](cards/061-final-impact.md) | Bad Decision Gaming | `bad-decision/final-impact` | 28 | 1 | 1 | 30 |
| 62 | [Fat Gamba](cards/062-fat-gamba.md) | Titan Gaming | `titan/fat-gamba` | 39 | 1 | 1 | 41 |
| 63 | [Captain Death](cards/063-captain-death.md) | Valkyrie | `valkyrie/captain-death` | 96 | 2 | 1 | 99 |
| 64 | [Racing Snail](cards/064-racing-snail.md) | Butter | `butter/racing-snail` | 28 | 1 | 1 | 30 |
| 65 | [Chonk](cards/065-chonk.md) | Titan Gaming | `titan/chonk` | 46 | 1 | 1 | 48 |
| 66 | [High Elf](cards/066-high-elf.md) | Valkyrie | `valkyrie/high-elf` | 118 | 2 | 1 | 121 |
| 67 | [Angel of Asgard](cards/067-angel-of-asgard.md) | Valkyrie | `valkyrie/angel-of-asgard` | 83 | 2 | 1 | 86 |
| 68 | [Soul Slayer](cards/068-soul-slayer.md) | Donut Gaming | `donut-gaming/soul-slayer` | 13 | 0 | 0 | 13 |
| 69 | [Clown Cove](cards/069-clown-cove.md) | Meta Gaming | `meta-gaming/clown-cove` | 42 | 1 | 1 | 44 |
| 70 | [Dr Rip](cards/070-dr-rip.md) | Titan Gaming | `titan/dr-rip` | 24 | 1 | 1 | 26 |
| 71 | [Anubis Doubles](cards/071-anubis-doubles.md) | Uppercut Gaming | `uppercut/anubis-doubles` | 39 | 1 | 1 | 41 |
| 72 | [Dragonspire MatchWin™](cards/072-dragonspire-matchwin.md) | Paperclip Gaming | `paperclip/dragonspire-matchwin` | 19 | 1 | 1 | 21 |
| 73 | [Hot College](cards/073-hot-college.md) | Donut Gaming | `donut-gaming/hot-college` | 67 | 2 | 0 | 69 |
| 74 | [Dragonspire](cards/074-dragonspire.md) | Paperclip Gaming | `paperclip/dragonspire` | 72 | 2 | 1 | 75 |
| 75 | [Fish](cards/075-39-fish.md) | Twist Gaming | `twist/39-fish` | 91 | 2 | 1 | 94 |
| 76 | [Hels Domain](cards/076-hels-domain.md) | Valkyrie | `valkyrie/hels-domain` | 80 | 2 | 1 | 83 |
| 77 | [Sugar Nana](cards/077-sugar-nana.md) | Titan Gaming | `titan/sugar-nana` | 38 | 1 | 1 | 40 |
| 78 | [Dawn Bringer](cards/078-dawn-bringer.md) | Meta Gaming | `meta-gaming/dawn-bringer` | 30 | 1 | 1 | 32 |
| 79 | [Fat Stacks](cards/079-fat-stacks.md) | JUNKIE STUDIOS | `junkie-studios/fat-stacks` | 17 | 1 | 1 | 19 |
| 80 | [Roosters Return](cards/080-16_roostersreturn.md) | Massive Studios | `massive/16_roostersreturn` | 15 | 1 | 1 | 17 |
| 81 | [Coin Project 2](cards/081-coin-project-2.md) | Creative City | `creative-city/coin-project-2` | 20 | 1 | 1 | 22 |
| 82 | [Gemstone Golem](cards/082-gemstone-golem.md) | Titan Gaming | `titan/gemstone-golem` | 31 | 1 | 0 | 32 |
| 83 | [Fat Fruits](cards/083-fat-fruits.md) | Pocket Play | `pocket-play/fat-fruits` | 67 | 1 | 0 | 68 |
| 84 | [Sugar Rift 1K](cards/084-sugar-gates-1k.md) | Colorful Play | `colorful-play/sugar-gates-1k` | 65 | 2 | 1 | 68 |
| 85 | [Queen of Halloween](cards/085-queen-of-halloween.md) | Colorful Play | `colorful-play/queen-of-halloween` | 28 | 1 | 1 | 30 |
| 86 | [Novarado](cards/086-novarado.md) | Donut Gaming | `donut-gaming/novarado` | 33 | 1 | 1 | 35 |
| 87 | [The Park](cards/087-the-park.md) | Spinify | `spinify/the-park` | 33 | 2 | 1 | 36 |
| 88 | [Solar Girl](cards/088-solar-girl.md) | Donut Gaming | `donut-gaming/solar-girl` | 69 | 2 | 1 | 72 |
| 89 | [Coasters](cards/089-coasters.md) | Butter | `butter/coasters` | 24 | 1 | 1 | 26 |
| 90 | [Rack City Baddies](cards/090-rack-city-baddies.md) | Donut Gaming | `donut-gaming/rack-city-baddies` | 50 | 1 | 1 | 52 |
| 91 | [Deadwood](cards/091-deadwood.md) | Phantom Interactive | `phantom-interactive/deadwood` | 6 | 0 | 0 | 6 |
| 92 | [Hades 100K](cards/092-hades-100k.md) | Maverick Studios | `maverick-studios/hades-100k` | 46 | 1 | 1 | 48 |
| 93 | [Hexappeal](cards/093-17_hexappeal.md) | Massive Studios | `massive/17_hexappeal` | 25 | 1 | 0 | 26 |
| 94 | [Fat Streamer](cards/094-fat-streamer.md) | Butter | `butter/fat-streamer` | 21 | 1 | 1 | 23 |
| 95 | [Puffer Stacks 3](cards/095-puffer-stacks-3.md) | Titan Gaming | `titan/puffer-stacks-3` | 104 | 2 | 1 | 107 |
| 96 | [Wild Storm 2](cards/096-wild-storm-2.md) | Colorful Play | `colorful-play/wild-storm-2` | 73 | 2 | 1 | 76 |
| 97 | [Greedy King](cards/097-greedy-king.md) | Xposed Studios | `xposed-studios/greedy-king` | 24 | 1 | 1 | 26 |
| 98 | [Da Elfs](cards/098-da-elfs.md) | Butter | `butter/da-elfs` | 43 | 1 | 1 | 45 |
| 99 | [Pudding Bonanza](cards/099-pudding-bonanza.md) | Colorful Play | `colorful-play/pudding-bonanza` | 43 | 1 | 0 | 44 |
| 100 | [Tome of Hercules](cards/100-tome-of-hercules.md) | Valkyrie | `valkyrie/tome-of-hercules` | 60 | 2 | 1 | 63 |
| 101 | [Sin City](cards/101-sin-city.md) | Xposed Studios | `xposed-studios/sin-city` | 25 | 1 | 1 | 27 |
| 102 | [Grease Monkey](cards/102-grease-monkey.md) | Black Coffee Studios | `black-coffee-studios/grease-monkey` | 24 | 1 | 1 | 26 |
| 103 | [Santa Vs Kramp](cards/103-santa-vs-kramp.md) | Due slots | `memory-lane/santa-vs-kramp` | 25 | 1 | 0 | 26 |
| 104 | [Roosters Revenge](cards/104-0_roostersrevenge.md) | Massive Studios | `massive/0_roostersrevenge` | 4 | 0 | 0 | 4 |
| 105 | [Bonsai Banzai](cards/105-4_bonsaibanzai.md) | Massive Studios | `massive/4_bonsaibanzai` | 49 | 1 | 1 | 51 |
| 106 | [SLAIN](cards/106-slain.md) | Colorful Play | `colorful-play/slain` | 26 | 1 | 1 | 28 |
| 107 | [Boom](cards/107-37-boom.md) | Twist Gaming | `twist/37-boom` | 124 | 3 | 1 | 128 |
| 108 | [Rise of Midgard](cards/108-rise-of-midgard.md) | Uppercut Gaming | `uppercut/rise-of-midgard` | 28 | 0 | 0 | 28 |
| 109 | [Splat](cards/109-splat.md) | Partyhat Play | `partyhat-play/splat` | 63 | 2 | 1 | 66 |
| 110 | [Viking Roos 1k](cards/110-viking-roosh-1000.md) | Butter | `butter/viking-roosh-1000` | 44 | 2 | 1 | 47 |
| 111 | [Altar of Souls](cards/111-altar-of-souls.md) | Valkyrie | `valkyrie/altar-of-souls` | 27 | 1 | 1 | 29 |
| 112 | [Fallout Freak](cards/112-fallout-freak.md) | Maverick Studios | `maverick-studios/fallout-freak` | 5 | 0 | 0 | 5 |
| 113 | [Juicy 1000](cards/113-juicy-1000.md) | Uppercut Gaming | `uppercut/juicy-1000` | 20 | 1 | 1 | 22 |
| 114 | [Blades of Honour](cards/114-blades-of-honour.md) | Donut Gaming | `donut-gaming/blades-of-honour` | 22 | 0 | 0 | 22 |
| 115 | [Berserk](cards/115-berserk.md) | Paperclip Gaming | `paperclip/berserk` | 61 | 1 | 1 | 63 |
| 116 | [Gates of Destiny](cards/116-gates-of-love.md) | Donut Gaming | `donut-gaming/gates-of-love` | 86 | 2 | 1 | 89 |
| 117 | [Farm 51](cards/117-farm-51.md) | Maverick Studios | `maverick-studios/farm-51` | 31 | 1 | 0 | 32 |
| 118 | [Guns n Dragons](cards/118-guns-n-dragons.md) | One Tick Gaming | `one-tick-gaming/guns-n-dragons` | 35 | 1 | 1 | 37 |
| 119 | [Christmas King](cards/119-christmas-king.md) | Xposed Studios | `xposed-studios/christmas-king` | 31 | 0 | 0 | 31 |
| 120 | [Hexblast](cards/120-hexblast.md) | Glass Cannon | `glass-cannon/hexblast` | 30 | 1 | 1 | 32 |
| 121 | [Pots of Greed](cards/121-pots-of-greed.md) | Meta Gaming | `meta-gaming/pots-of-greed` | 39 | 1 | 1 | 41 |
| 122 | [Anubis Curse](cards/122-anubis-curse.md) | Lucky Labs | `lucky-labs/anubis-curse` | 23 | 1 | 1 | 25 |
| 123 | [Last One Standing](cards/123-last-one-standing.md) | Sunnie Gaming | `sunnie-gaming/last-one-standing` | 23 | 1 | 1 | 25 |
| 124 | [Sky Forge](cards/124-sky-forge.md) | Black Coffee Studios | `black-coffee-studios/sky-forge` | 15 | 0 | 0 | 15 |
| 125 | [Psycho Circus](cards/125-psycho-circus.md) | Twisted Soul Studios | `twisted-soul-studios/psycho-circus` | 31 | 1 | 1 | 33 |
| 126 | [Deep Sea Legacy](cards/126-deep-sea-legacy.md) | Colorful Play | `colorful-play/deep-sea-legacy` | 34 | 1 | 1 | 36 |
| 127 | [Snake Temple](cards/127-snake-temple.md) | Valkyrie | `valkyrie/snake-temple` | 69 | 2 | 1 | 72 |
| 128 | [Doom Lord](cards/128-doom-lord.md) | Terminal Games | `terminal-games/doom-lord` | 46 | 1 | 0 | 47 |
| 129 | [Mummy Issues](cards/129-mummy-issues.md) | Mask On Gaming | `maskon/mummy-issues` | 25 | 1 | 1 | 27 |
| 130 | [Motherclucker](cards/130-motherclucker.md) | Terminal Games | `terminal-games/motherclucker` | 79 | 2 | 0 | 81 |
| 131 | [Fossil Frontier](cards/131-fossil-frontier.md) | Colorful Play | `colorful-play/fossil-frontier` | 34 | 1 | 1 | 36 |
| 132 | [Wild John](cards/132-wildjohn.md) | Freaky Lab | `freaky-lab/wildjohn` | 24 | 0 | 0 | 24 |
| 133 | [Cattle Clash](cards/133-cattle-clash.md) | Donut Gaming | `donut-gaming/cattle-clash` | 82 | 2 | 1 | 85 |
| 134 | [Egg Drop](cards/134-egg-drop.md) | Hyper Play | `hyper-play/egg-drop` | 27 | 1 | 1 | 29 |
| 135 | [Cursed 100K](cards/135-cursed-100k.md) | Colorful Play | `colorful-play/cursed-100k` | 42 | 1 | 0 | 43 |
| 136 | [Riding Hog](cards/136-riding-hog.md) | Due slots | `memory-lane/riding-hog` | 31 | 1 | 0 | 32 |
| 137 | [Relic Raiders](cards/137-relic-raiders.md) | Spinify | `spinify/relic-raiders` | 24 | 1 | 1 | 26 |
| 138 | [The Deep](cards/138-the-kraken.md) | Black Coffee Studios | `black-coffee-studios/the-kraken` | 85 | 1 | 1 | 87 |
| 139 | [Candy Cannon](cards/139-candy-cannon.md) | Pocket Play | `pocket-play/candy-cannon` | 23 | 1 | 1 | 25 |
| 140 | [Mimic Mayhem](cards/140-mimic-mayhem.md) | Glass Cannon | `glass-cannon/mimic-mayhem` | 33 | 1 | 1 | 35 |
| 141 | [Kingsguard](cards/141-kingsguard.md) | Elevation | `elevation/kingsguard` | 52 | 1 | 1 | 54 |
| 142 | [Plague Warden](cards/142-plague-warden.md) | Terminal Games | `terminal-games/plague-warden` | 28 | 0 | 0 | 28 |
| 143 | [Wheel of Thunder](cards/143-wheel-of-thunder.md) | Titan Gaming | `titan/wheel-of-thunder` | 48 | 1 | 1 | 50 |
| 144 | [The Foundry](cards/144-foundry.md) | Void Studios | `voidstudios/foundry` | 23 | 0 | 0 | 23 |
| 145 | [Lab Breach](cards/145-lab-breach.md) | Sunnie Gaming | `sunnie-gaming/lab-breach` | 27 | 1 | 1 | 29 |
| 146 | [Mayan Gate](cards/146-mayan-gate.md) | Uppercut Gaming | `uppercut/mayan-gate` | 26 | 1 | 1 | 28 |
| 147 | [Better Call Pork](cards/147-porky.md) | Freaky Lab | `freaky-lab/porky` | 28 | 0 | 0 | 28 |
| 148 | [Raygun Riot](cards/148-raygun-riot.md) | Black Coffee Studios | `black-coffee-studios/raygun-riot` | 68 | 1 | 0 | 69 |
| 149 | [Kings Treasure](cards/149-kings-treasure.md) | Meta Gaming | `meta-gaming/kings-treasure` | 62 | 1 | 1 | 64 |
| 150 | [The Ra](cards/150-the-ra.md) | Billion Studios | `billion-studios/the-ra` | 31 | 2 | 0 | 33 |
| 151 | [Puffer Stacks 2](cards/151-puffer-stacks-2.md) | Titan Gaming | `titan/puffer-stacks-2` | 112 | 3 | 1 | 116 |
| 152 | [Kronos](cards/152-kronos.md) | Daedalus | `daedalus/kronos` | 29 | 1 | 1 | 31 |
| 153 | [Cyber Blade](cards/153-cyber-blade.md) | Paperclip Gaming | `paperclip/cyber-blade` | 33 | 1 | 1 | 35 |
| 154 | [Bunana 1K](cards/154-bunana-1000.md) | Butter | `butter/bunana-1000` | 23 | 1 | 1 | 25 |
| 155 | [Deadeye](cards/155-deadeye.md) | Meta Gaming | `meta-gaming/deadeye` | 34 | 1 | 1 | 36 |
| 156 | [De Generate](cards/156-de-generate.md) | Spinify | `spinify/de-generate` | 24 | 1 | 1 | 26 |
| 157 | [Hot Tub Kuck](cards/157-hot-tub-kuck.md) | Donut Gaming | `donut-gaming/hot-tub-kuck` | 32 | 1 | 1 | 34 |
| 158 | [Crime Wave: Miami](cards/158-crime-wave-miami.md) | Vandal Game Studios | `vandal-game-studios/crime-wave-miami` | 3 | 0 | 0 | 3 |
| 159 | [Coasters Joyride](cards/159-coasters-joyride.md) | Butter | `butter/coasters-joyride` | 19 | 1 | 1 | 21 |
| 160 | [Wizard 1000](cards/160-wizard-1000.md) | Titan Gaming | `titan/wizard-1000` | 74 | 1 | 1 | 76 |
| 161 | [Gummy Zap](cards/161-gummy-zap.md) | Spinify | `spinify/gummy-zap` | 23 | 1 | 1 | 25 |
| 162 | [Boom Lab](cards/162-boom-lab.md) | Bad Decision Gaming | `bad-decision/boom-lab` | 23 | 1 | 1 | 25 |
| 163 | [ONI WILDS](cards/163-oni-wilds.md) | beasthand | `beasthand/oni-wilds` | 30 | 1 | 0 | 31 |
| 164 | [Dojo Duel 2](cards/164-dojo-duel-2.md) | Titan Gaming | `titan/dojo-duel-2` | 93 | 1 | 1 | 95 |
| 165 | [Cartel King](cards/165-cartel-king.md) | Xposed Studios | `xposed-studios/cartel-king` | 4 | 0 | 0 | 4 |
| 166 | [Battle Beetle](cards/166-battle-beetle.md) | Pocket Play | `pocket-play/battle-beetle` | 44 | 1 | 1 | 46 |
| 167 | [Snake Bite](cards/167-snake-bite.md) | Terminal Games | `terminal-games/snake-bite` | 25 | 1 | 0 | 26 |
| 168 | [Legion](cards/168-legion.md) | Terminal Games | `terminal-games/legion` | 70 | 2 | 0 | 72 |
| 169 | [Conductor of Death](cards/169-conductor-of-death.md) | Paperclip Gaming | `paperclip/conductor-of-death` | 35 | 1 | 1 | 37 |
| 170 | [Underworld 2](cards/170-underworld-2.md) | Titan Gaming | `titan/underworld-2` | 38 | 1 | 1 | 40 |
| 171 | [Cake Fiesta](cards/171-cake-fiesta.md) | Colorful Play | `colorful-play/cake-fiesta` | 42 | 1 | 0 | 43 |
| 172 | [Moonshine](cards/172-moonshine.md) | Terminal Games | `terminal-games/moonshine` | 25 | 0 | 0 | 25 |
| 173 | [Jawsome](cards/173-10_jawsome.md) | Massive Studios | `massive/10_jawsome` | 4 | 0 | 0 | 4 |
| 174 | [Mystery Dojo](cards/174-mystery-dojo.md) | Uppercut Gaming | `uppercut/mystery-dojo` | 30 | 1 | 1 | 32 |
| 175 | [Mushroom Madness](cards/175-mushroom-madness.md) | Meta Gaming | `meta-gaming/mushroom-madness` | 120 | 3 | 1 | 124 |
| 176 | [Iron Jaw](cards/176-iron-jaw.md) | Xposed Studios | `xposed-studios/iron-jaw` | 23 | 0 | 0 | 23 |
| 177 | [Wings Of Valhalla](cards/177-wings-of-valhalla.md) | Valkyrie | `valkyrie/wings-of-valhalla` | 86 | 2 | 1 | 89 |
| 178 | [Poseidon Vs Apollo](cards/178-9_96.md) | Titan Gaming | `titan/9_96` | 79 | 2 | 0 | 81 |
| 179 | [Nuclear Bombs](cards/179-nuclear-bombs.md) | Evoslot | `evoslot/nuclear-bombs` | 65 | 2 | 0 | 67 |
| 180 | [Dojo Duel](cards/180-dojo-duel.md) | Titan Gaming | `titan/dojo-duel` | 128 | 3 | 1 | 132 |
| 181 | [Angry Angel](cards/181-angry-angel.md) | Phantom Interactive | `phantom-interactive/angry-angel` | 28 | 1 | 1 | 30 |
| 182 | [Candy Crusade 2500x](cards/182-candy-crusade-2500x.md) | Rabbit Gaming | `rabbit-gaming/candy-crusade-2500x` | 29 | 1 | 0 | 30 |
| 183 | [Loan Shark](cards/183-loan-shark.md) | Paperclip Gaming | `paperclip/loan-shark` | 93 | 2 | 1 | 96 |
| 184 | [Demon Blade](cards/184-demon-blade.md) | Uppercut Gaming | `uppercut/demon-blade` | 30 | 1 | 1 | 32 |
| 185 | [Wild Voltage](cards/185-wild-voltage.md) | Donut Gaming | `donut-gaming/wild-voltage` | 43 | 1 | 0 | 44 |
| 186 | [GRIMM 3](cards/186-grimm-3.md) | NOCAP LABS | `nocaplabs/grimm-3` | 40 | 1 | 0 | 41 |
| 187 | [Golden Scales](cards/187-golden-scales.md) | beasthand | `beasthand/golden-scales` | 25 | 0 | 0 | 25 |
| 188 | [Undead Samurai](cards/188-undead-samurai.md) | Glass Cannon | `glass-cannon/undead-samurai` | 37 | 1 | 1 | 39 |
| 189 | [Super Team](cards/189-super-team.md) | Meta Gaming | `meta-gaming/super-team` | 43 | 1 | 1 | 45 |
| 190 | [Soul Frontier](cards/190-soul-frontier.md) | Monolith | `monolith/soul-frontier` | 29 | 1 | 1 | 31 |
| 191 | [Phoenix 1000](cards/191-phoenix-1000.md) | Uppercut Gaming | `uppercut/phoenix-1000` | 104 | 3 | 1 | 108 |
| 192 | [Clash Of Freedom](cards/192-clash-of-freedom.md) | Black Coffee Studios | `black-coffee-studios/clash-of-freedom` | 22 | 0 | 0 | 22 |
| 193 | [Five Horsemen](cards/193-five-horsemen.md) | Terminal Games | `terminal-games/five-horsemen` | 97 | 3 | 0 | 100 |
| 194 | [Tavern Drop](cards/194-tavern-drop.md) | Paperclip Gaming | `paperclip/tavern-drop` | 73 | 2 | 1 | 76 |
| 195 | [Night of Nyx](cards/195-night-of-nyx.md) | Valkyrie | `valkyrie/night-of-nyx` | 72 | 2 | 1 | 75 |
| 196 | [Beeserk](cards/196-beeserk.md) | Black Coffee Studios | `black-coffee-studios/beeserk` | 31 | 1 | 1 | 33 |
| 197 | [Knight Fall](cards/197-knight-fall.md) | Paperclip Gaming | `paperclip/knight-fall` | 90 | 2 | 1 | 93 |
| 198 | [Gator Bites](cards/198-gator-bites.md) | Colorful Play | `colorful-play/gator-bites` | 30 | 1 | 1 | 32 |
| 199 | [Polish Grandmas Kitchen](cards/199-polish-grandmas-kitchen.md) | Black Coffee Studios | `black-coffee-studios/polish-grandmas-kitchen` | 46 | 1 | 0 | 47 |
| 200 | [Ghost Miner](cards/200-ghost-miner.md) | Knockout Labs | `knockout-labs/ghost-miner` | 55 | 1 | 1 | 57 |
