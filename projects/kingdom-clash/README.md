# Kingdom Clash

A real-time card battler for desktop browsers (built for school Chromebooks). Two players each defend two Archer Towers and a King Tower; you play troops and spells from a hand of four, paying with Energy that refills over time, and knock down towers for crowns.

The Training Grounds have three trainers, played in order: **Trainer Owen** (the tutorial, built to lose), **Trainer Romeo** (mid tier) and **Trainer Luc** (hard). Beating all three unlocks the Trophy Road. The lobby is built as the full game's lobby, with the parts that don't exist yet (wallet, clans, events) shown in their locked or coming states. After the trainers comes the **Trophy Road**: trophy battles against bots in Arena 1 (Cinder Keep), road rewards, chests, two new cards (Skeleton Pack and Cannon) and card levels up to 15. Ten arenas, 70 cards, evolutions, the weekly Diamond Pass and Play a Friend followed; the SirSC wallet, the WardenChat account, cloud saves, friends and live battles with friends are connected by the backend (see `BACKEND_HANDOFF.md`).

Plain HTML, CSS and JavaScript with no build step and no dependencies. Open `index.html` in a browser, or serve the folder with `python3 -m http.server`.

## Screens

On the Trophy Road a **Claim all** button claims every reward that's ready at once (chests are opened on the spot) and shows them together in one reveal. In battle a troop faces the way it is heading: one that turns round to chase something coming at your towers turns to face it. Every character is drawn with soft light from above, a darker base for roundness, a bright rim, shine in the eyes and a soft shadow on the ground.

The top bar shows your **trophies** beside the Rubies, Coins and Diamonds once the Trophy Road is open (a click opens the road). The arena centerpiece in the lobby shows how far you are toward the next arena as a bar with no numbers; clicking it opens the Trophy Road, where each arena's trophy count is shown.

| Screen | What's on it |
| --- | --- |
| Lobby | A top bar (your name, level and experience, rubies and diamonds with + buttons, sound, settings with name and sound), the tab, and a bottom navigation bar (Shop · Cards · **Battle** · Clan · Trophy Road; keys `1`–`5`; switching tabs slides the screen toward the button you picked, and a gold-trimmed highlight glides behind the selected tab). The Battle tab is built around the Training Grounds centerpiece (`img/training-grounds.webp`, transparent): its empty bar is filled live from your progress ("1 / 3 Trainers Defeated", turning green at 3/3). Under it: the opponent ("Next Opponent: Trainer Romeo", or "Trophy Road Unlocked!"; **Trainers** opens a panel of all three with portraits, status and records, to pick a rematch), the **Battle** button (`Enter`) and four chest slots (locked until the Trophy Road; the slots also support empty, chest, unlocking and ready states). On wide screens, stone plaques at the sides show the Diamond Pass, what's coming up and the Training Grounds rewards. Everything fits a 1280×720 or larger screen without scrolling; under 1080 px wide the side plaques go; under 760 px the lobby scrolls with the navigation fixed at the bottom. |
| Cards | Your 8-card Battle Deck in one row with the average energy cost, and the Card Collection grid (name, rarity, level, energy, *In deck*). Click any card for its details: stats, description and its evolution. |
| Battle | Five columns, following the desktop layout concept: the Royal Grandstands (King statue, stands, banners, torches) · your 4 cards and the next one · the arena · the Energy bar · the Royal Waterfall with the timer and crown score over its sky. The spectators in both stands are animated and react to the match. Below 1000 px wide the scenery is dropped and the clock moves onto the arena. |
| Result | Victory / Defeat / Draw, both sides' crowns, the trainer's comment, anything you unlocked (next trainer, Trophy Road, a new level), why it ended and the experience earned, then **Battle *next trainer*** (after a first win), **Play Again** or **Home**. |

## The Trophy Road screen

Your trophies, arena and record at the top, then a bar with the next reward (its trophy count, how far to go and a *Find me* button), or how many rewards are waiting to claim (*Show me*). The road below is one gold track running under every reward, filled up to a marker with your trophy count; each reward sits above the track in its own card, tinted for its arena, with its trophy count below, so the track never crosses a card. Each arena starts with a large gate showing its badge. Arrows at the sides and the mouse wheel scroll it. On phones the header is compact so the road fits on screen.

## Phones

On a phone held upright the battle switches layout: the arena fills the top of the screen, and the hand (the next card, then the four you can play) and a horizontal energy bar run along the bottom, full width. The lobby keeps its centre column inside the screen (the opponent row wraps its Trainers and Play a Friend buttons onto their own line), and the Shop's offers are two to a row.

## How a match works

- **Energy**: start with 5, max 10, +1 every 2.8 seconds; double speed in the last minute and in overtime.
- **Deploying**: drag a card onto the arena, or press `1`–`4` and click. Troops go on your side of the river; once an enemy Archer Tower falls you can also deploy in that lane on their side, up to 4 tiles past the river, and on that lane's bridge (troops only, not buildings). The red area pulls back off that half of the river, and off the whole river once both Archer Towers are down. The water itself is never open: a card dropped in the river lands on the nearer bank you can use (the far bank only in an open lane). Fireball goes anywhere. `Esc` cancels.
- **Hand**: 4 cards plus the next one shown below; a played card goes to the back of the queue.
- **Towers**: Archer Towers (1,400 HP) shoot from the start; the King Tower (2,400 HP) sleeps until it is hit or one of its Archer Towers falls.
- **Winning**: an Archer Tower is 1 crown, the King Tower is all 3 and ends the match. After 3:00 the side with more crowns wins; if tied, 1:00 of overtime where the next tower wins; if still tied, sudden death (below).

## Sudden death, surrender and leaving

- **Sudden death**: if overtime ends level, every standing tower crumbles by the same share of its health, faster and faster, until one falls: that side loses (an exact tie is a draw). So every match ends on a falling tower. A red pulse rims the arena and a lead bar shows each side's weakest tower.
- **A tower falling**: a moment of slow motion and a flash, the tower shakes, sinks and crumbles to rubble, its crown flies to the score, and the crowd roars; a King Tower adds fireworks. Towers show cracks and smoke as they are damaged.
- **Surrender**: the flag on the arena, tapped twice within 3 seconds.
- **Leaving counts as a loss**: a trophy battle that is never finished (the page was reloaded or closed) counts as a loss the next time the game loads, and the lobby says so once.

## Matchmaking, trophies and pacing

Rules in `js/progress.js` (`TROPHIES`, `MATCH`, `FOE_SKILL`, `ECONOMY.foeLevels`); `node tools/economy-report.js` prints the careers below.

- **What a battle is worth**: against an opponent with as many trophies as you, a win is +30 and a loss −30; every 10 trophies they have more than you add 1 to a win and take 1 off a loss (the other way round when they have fewer), always between 20 and 40. The VS screen shows the stakes (*Win +27 · Loss −34*) and the lobby an estimate.
- **Where opponents are found**: about 35 trophies below you (give or take 20), so a win pays about 27 and a loss costs about 33. A player therefore holds their place winning about 55–56% of their battles, and climbs when their cards or play get better. Two losses in a row bring an opponent from 65 below, three or more from 110 below with weaker play (a breather); three wins in a row, one level with you.
- **No hidden handicap**: opponents' troops hit your towers at full strength. How well they play rises with *their* trophies (`FOE_SKILL`: a beginner at 0, steady from 900, better from 4,000, the best at 7,000), and their card levels follow the curve a player's cards follow under the economy plan (`ECONOMY.foeLevels`: 4.5 at 300, 8.5 at 1,200, 11.6 at 2,000, 15 at 4,100). Cards that fall behind hold a player back; good play lets them sit higher than their cards alone would.
- **Careers on the ladder** (Part 3 of the economy report: trophies from simulated battles, upgrades from the real chest rolls and costs; an average player is assumed to play even with an opponent with the same cards, opponents' better play past 4,000 is taken as worth up to 1.2 card levels at 7,000, and players improve by 0.4 of a level a year of play):

| Trophies | An average player | A strong player | A casual player (half the battles) |
| --- | --- | --- | --- |
| 900 | day 19 | day 11 | day 39 |
| 2,000 | 2.8 months | 1.9 months | 6.3 months |
| 4,100 | 9.3 months | 5.7 months | 16.6 months |
| 5,000 | 9.8 months | 6.6 months | not within 3 years |
| 7,000 (end of the road) | not within 3 years | 8.9 months | not within 3 years |

  On the way they win 52–59% of their battles, with cards within about one level of their opponents'. Before this, the difficulty adapted to every player and steered everyone to about 50% wins, so everyone climbed about 6 trophies a battle and finished the road in 2–3 months with cards 3–4 levels behind.
- **SirSC**: from 4,100 trophies (Crystal Caverns on), about 1 trophy battle in 25 is against **SirSC** himself (`SIRSC` in `js/progress.js`): every card and his King Tower at level 50, the best play there is, and a champion deck (Dread Knight, Phoenix, Doom Meteor, Steel Titan, Griffin, Sky Guardian, Collapse, Archers with their evolution). Nobody beats him, so **losing to him costs no trophies** (and doesn't count toward a losing streak); a win, if it ever happens, pays like any other. The VS screen turns gold (*SirSC · no trophies lost*), the battle opens with a thunderclap and *SirSC appears!*, and the result says *Nobody beats SirSC. No trophies lost.* Leaving his battle costs nothing either.
- **The first hour**: every win against a trainer gives a chest opened on the spot (silver for the first win over each, wooden for a rematch); the first three trophy battles are against beginners with starter decks and level 1 cards; an opponent's King Tower counts only the levels they upgraded (a rare's starting level 3 no longer gives a new opponent a level 3 King Tower).

## Opponents

Every trophy opponent has a **play style** (`STYLES` in `js/bot.js`) and builds a deck for it from the cards the Trophy Road gives by their trophies (now and then one a little early, as chests give them): **Heavy pusher** (a tank from behind the King Tower), **Bridge rusher** (fast win conditions at the bridge), **Spell cycler** (cheap cards, spells on towers), **Counter-puncher** (defends, then counter-pushes), **Sky raider** (flyers) and **Spawner** (buildings that make troops). Every deck follows the same rules (`buildDeck`): one or two win conditions, two or three spells, at least three cards that hit air but no more than three flyers, a cheap card, an average cost between 2.9 and 4.4.

In battle the computer finishes a tower with any spell that would bring it down, chips the weakest tower when behind late on, deals with siege buildings before they set up, opens with a probe, backs up defenders that survive into a counter-push and switches lanes, each by its style. Its preferred lane is picked per match. Opponents have names (with clan tags for most) and a temperament for emotes: sporty, friendly, cocky or quiet (a greeting, a reaction when they take or lose a tower, a good game at the end). Trophy battles start with a short *Finding an opponent* moment; the VS screen shows your King (or your avatar) and trophies.

## Daily quests, the crown chest and win streaks

Under *Next Rewards* on wide screens (under the Battle button on narrow ones):
- **Daily quests**: three a day from nine kinds (win trophy battles, play them, take crowns, play cards, cast spells, deploy troops, a three-crown win, upgrade cards, open chests), the same all day, new at local midnight. Each gives a small chest (wooden, or silver for the harder ones) opened when claimed, plus rubies.
- **Crown chest**: ten crowns in a day's trophy battles fill a silver chest.
- **Win streak**: three or more trophy wins in a row pay each win's rubies twice.

A trophy win pays rubies by arena (about 30 at the start, 200 at 1,300 trophies, 900 at 4,100, 1,500 at 7,000; twice that on a win streak; the first 20 wins a day). The **result screen** of a trophy battle counts up the trophies and rubies, fills a bar toward the next Trophy Road reward, shows the chest won (or that the slots are full), the quests and the crown chest, and has a **Claim Rewards** button when something is ready. After a defeat it gives a tip: about card levels when the opponent's were half a level or more above yours, otherwise about play. On wide screens the result is two columns (the score on the left, the rewards on the right) with the buttons always in view. One result in five, chosen at random whatever the outcome, shows today's Shop offers in place of the rewards (with a line for what the battle earned): the first three that can still be bought, exactly as the Shop lists them and at its prices; buying one plays its reveal in the lobby.

**Under the VS screen** the battle is already laid out, so until the fight starts the opponent's name reads *Loading…* and your cards lie face down with a question mark; they flip over when it begins. In trophy battles the lobby has no opponent bar: the Battle button says what a win and a loss are worth, and **Practice** and **Play a Friend** sit with the daily buttons.

## The first battle and milestones

- **A guided first battle**: the first battle against Trainer Owen has a coach. A card and a glowing spot light up and Owen and the clock wait until you place it; then tips come as things happen (how troops and energy work, his first attack, a chance for a Fireball, the first tower down, double energy). *Skip tips* ends it; it is shown once.
- **Milestones**: the Trophy Road opening and every new arena get a full-screen scene with the arena and its cards (after any chest from that battle has been opened).
- **First-time pointers**: the lobby points at the first chest to unlock, the first upgrade or new card, and the first Trophy Road rewards, until each is done once.

## Decks and practice

- **Five deck slots** on the Cards tab (an older deck fills them all to begin with). Each slot keeps its own deck; the one picked is the one you battle with.
- **Deck warnings** under the deck: too few cards for flyers, no damage spell, no win condition, no cheap card, too expensive.
- **Suggest a deck** builds one from your cards in a play style you have the cards for (the same rules as the opponents' decks).
- **The collection** sorts by arena, energy, rarity, level or name, and shows all cards, troops, spells, buildings, cards that can be upgraded or cards not found yet.
- **Practice** (beside *Play a Friend*): a battle against an opponent like those in trophy battles with nothing at stake: no trophies, chests, rubies or quests. **Try it** in a card's window starts one with that card in your deck (found or not), at your deck's average level.

## Daily challenges

One mode a day, in turn: **Triple Energy** (energy refills three times as fast), **Sudden Death** (the first tower down wins), **Draft** (pick one card from each of eight pairs: a win condition, two spells, two for flyers, three of anything; the one you leave goes to your opponent), **Mirror Match** (both sides play your deck) and **Random Decks**. Both sides' cards and towers are at the same level (your deck's average), so it comes down to play. No trophies are won or lost; the first three wins a day each give a chest opened on the spot.

## Profile, battle log and replays

Your name in the top bar opens your **profile**: an avatar (any card you have found), trophies and best, King Tower, record and win rate, three-crown wins, cards found and the card you play most.
- **Battle log**: the last 20 battles, each with **Watch**. A replay runs the same simulation from the same starting options (seed, decks, levels) with the same plays at the same ticks, so it is the battle exactly as it was (at 1×, 2× or 4×).
- **Deck codes**: `KC1-` and 16 letters and numbers; paste one to put that deck in your current slot (if you have the cards).
- **Challenge a friend**: a friend code carries your name, deck, card levels and King Tower. A friend who pastes it battles a computer player playing your deck at your levels. Nothing is won or lost. (Live battles with friends are *Play a Friend*.)

## Music and sound

All synthesized with Web Audio, no sound files: a calm lobby tune and a driving battle tune (original chord progressions played by a small sequencer) that speeds up and adds hi-hats at double energy and turns darker with tom rolls in overtime and sudden death; a crowd murmur under battles that roars when a tower falls; deploy sounds by what lands (heavy troops, swarms, flyers, ranged troops, buildings); and battle sounds that vary a little in pitch. Settings has separate switches for **Sound effects** and **Music**; the speaker in the top bar switches both.

## Frame rate

Flashes on hit units and towers are drawn as a second, lighter pass instead of a canvas filter, which was the main cost on Chromebooks; Prism Echo copies get a cyan glow the same way.

## Arena art (js/arenas.js)

Every arena's images are listed in one place, `js/arenas.js`: the lobby **centerpiece** (with where its empty progress bar sits), the two battle **scenery** panels (with the rows the animated spectators sit on and where the lights are), and the playable **battlefield**. Nothing else names an arena image.

| Arena | Centerpiece | Left scenery | Right scenery | Battlefield |
| --- | --- | --- | --- | --- |
| Training Grounds | `training-grounds.webp` | `grounds-left.webp` | `grounds-right.webp` | drawn in code (grass, water, wooden bridges) |
| Cinder Keep | `cinder_keep_volcanic_arena_badge.webp` | `cinder_keep_volcanic_grandstand.webp` | `cinder_keep_lavafall_arena.webp` | `cinder_keep_molten_battle_arena.webp` |

A battlefield image is only art under the live game; the 18 × 32 tile simulation never changes. It is laid under the grid by anchor pairs (image pixel → tile), stretched piecewise so the tower pads sit under the Archer Towers (tiles 6.5 and 25.5), the lava edges on the river (tiles 15 and 17) and the bridges on the lanes (3.5 and 14.5). Cinder Keep's border is 1.4 tiles instead of 0.6 so its battlements and corner braziers show. If an image fails to load, the battlefield falls back to the drawn palette, the scenery to a plain gradient (the crowd still plays) and the lobby to the arena's name on a plaque. The bundler bakes every image into the single-page build.

## Arena 2: Briar Hollow

Reached at **300 trophies** (Arena 1's floor stays 0; Briar Hollow's is 300). An overgrown forest of stone ruins, roots, thorny vines and lanterns. Its four cards come from the Trophy Road: **Spears** at 330, **Pot Thrower** at 400, **Footmen** at 480 and **Flail Knight** at 560 (between them: 300 rubies at 370, a Gold Chest at 440, 400 rubies at 520). Arena 3, Sunstone Arena, follows at 600. Like the Arena 1 cards, they stay out of Training Grounds matches. Opponents add them to their decks as their trophies pass those marks.

**Art:** `img/briar_hollow_badge.webp` (lobby centerpiece), `img/briar_hollow_battlefield.webp` (the battlefield, laid onto the tile grid by its pads, stream edges and bridges), `img/briar_hollow_left.webp` (the king's statue and high stands) and `img/briar_hollow_right.webp` (the stands by the waterfall). All their measurements (bar, anchors, bridges, the four flickering wall lanterns, bench rows, lights, waterfall mist) are in the `briar` entry of `js/arenas.js`.

| Card | Energy | Rarity | What it does (level 1) |
| --- | --- | --- | --- |
| Spears | 3 | Common | Spell: a volley over a 3.5-tile area, 185 damage to ground and air (30% to towers), no knockback |
| Footmen | 5 | Common | Four armored soldiers, 420 HP and 85 damage every 1.3 s each; melt tanks, weak to splash |
| Flail Knight | 4 | Rare | 1,150 HP; each swing (150 damage every 1.7 s) hits every ground enemy within 1.6 tiles, towers included |
| Pot Thrower | 2 | Common | 150 HP, range 4.5, ground only; 88 splash damage in 1.1 tiles, then broken pottery deals 40 damage a second for 0.5 s |

`node tools/balance-test.js [matches]` plays the same bot with each new card swapped in for a card with the same job against the starter deck. At 100 matches: Spears 52%, Footmen 47%, Flail Knight 48%, Pot Thrower 58%, all four together 51%. It also times one-on-one trades (Flail Knight clears four Wolves in one swing; Footmen beat a Gorilla; a Snowman beats Footmen).

## Arena 3: Sunstone Arena

Reached at **600 trophies**: a sun-baked desert fortress of sandstone walls with an oasis channel for the river. **Art:** `img/sunstone_arena_badge.webp` (lobby centerpiece), `img/sunstone_arena_left.webp` (the sundial, lion statues and great stairs) and `img/sunstone_arena_right.webp` (the stands by the waterfall, with market stalls); their bar, bench rows, lights and waterfall mist are in the `sunstone` entry of `js/arenas.js`. The battlefield is `img/sunstone_arena_battlefield.webp`, laid onto the tile grid by its pads, the oasis channel's edges and the bridges, with its four corner fire bowls flickering. Arena 4, Stormspire, follows at 900.

Its four cards come from the Trophy Road: **Sandstorm** at 630, **Ram Cart** at 710, **Mole** at 790 and **Camel Jockey** at 870 (500 rubies at 670, a Gold Chest at 750, 600 rubies at 830 between them). Opponents add them as their trophies pass those marks, and they stay out of Training Grounds matches.

| Card | Cost | Rarity | What it does |
|---|---|---|---|
| Sandstorm | 3 | Common spell | A 3-second storm (radius 3) over enemy ground and air troops: 180 damage over its length at level 1 (35% on towers) and a 25% slow while they're in it. Never slows your own troops. Swirling sand rings, dust clouds and pebbles. |
| Ram Cart | 4 | Rare | Two soldiers push a wheeled ram with a golden ram's head (1,100 HP). It goes for buildings only and speeds up as it rolls (1 to 2.3 tiles a second); the first building it reaches takes 200 damage, up to double at full speed. Then it breaks apart and its two **Cart Soldiers** (340 HP, 80 damage each) fight on, hitting ground troops and buildings. If it's destroyed on the way, the soldiers jump out there. Spinning wheels, dust trail, impact burst. |
| Mole | 3 | Rare | Placed **anywhere** except the river or a tower, even on the enemy side. It digs out from in front of your King Tower and tunnels straight to the spot (a moving mound and a dirt trail), and nothing can hit it underground. It bursts out (a hole, flying dirt) and fights by the normal rules, troops and buildings; it hits towers for a quarter of its damage. |
| Camel Jockey | 5 | Legendary | Two attacks at once. The **camel** (1,150 HP) gallops for buildings and hits for 150, double on the first hit after a run of 2.5 tiles. The **rider** throws a lasso at the nearest enemy troop in 5 tiles every 1.3 s (45 damage), and one lasso in every 4 seconds also slows its target by 50% for 1.6 s, so nothing stays slowed for long. Galloping legs, sand kicked up, a rope flying out. |

Balance (`node tools/balance-test.js 120 <name>`; each new card takes a like-for-like slot in the starter deck, the same bot on both sides, sides swapped every match): Sandstorm 47%, Ram Cart 55%, Mole 57%, Camel Jockey 49% of decided matches. The bot plays all four: it casts Sandstorm on clumps, starts pushes with the Camel Jockey from the back and the Ram Cart at the bridge, and tunnels the Mole to just behind the weakest tower.

## Arena 4: Stormspire

Reached at **900 trophies**: a fortress on a mountain peak above the clouds. **Art:** `img/stormspire_badge.webp` (lobby centerpiece), `img/stormspire_battlefield.webp` (the battlefield, laid onto the tile grid by its pads, the stream's edges and the bridges, with flickering corner fire bowls), and `img/stormspire_left.webp` / `img/stormspire_right.webp` (the stands, with lanterns, fire bowls and waterfall mist); all measured in the `stormspire` entry of `js/arenas.js`. Arena 5, Frostfang Keep, follows at 2,000. **Play a Friend opens here** (battles with friends; the front end is built, the backend connects it).

Their cards and troops are drawn in code, styled after concept art: a gold-helmed owl in blue armor, a purple storm cloud with glowing yellow eyes and blue-white lightning, a golden griffin in gold armor with blue gems and blue eyes. Its four cards are all flyers, on the Trophy Road: **Bees** at 930, **Owl** at 1,040, **Thunder Cloud** at 1,160 and **Griffin** at 1,420 (Judgment Bolt at 1,290, Cyclone at 1,560 and Storm Conductor at 1,700, with rubies and chests between, so the long arena has a new card every 130 trophies or so). Opponents add them as their trophies pass those marks.

| Card | Cost | Rarity | Role | What it does (level 1) |
|---|---|---|---|---|
| Bees | 2 | Common | like Bats | Five tiny flyers (50 HP, 40 damage every 0.75 s) that sting ground and air. Fast, cheap, fragile. Wings a blur. |
| Owl | 4 | Rare | like the Flying Machine | One armored battle owl (640 HP) that flies slowly and fires steel-tipped quills (135 damage) from 6 tiles at ground and air. |
| Thunder Cloud | 5 | Epic | like the Balloon | A slow storm cloud (1,050 HP) that only goes for buildings and calls down a lightning bolt on them (480 damage, splashing ground troops round it). When destroyed it bursts in a final thunderclap (150 damage to ground troops within 2.2 tiles). Glowing eyes, rain, flickering electricity. |
| Griffin | 4 | Legendary | like the Inferno Dragon | A flying griffin (950 HP) that locks a lightning beam on one target, ground or air: 40 damage a second, then 120, then 360, stepping up every 2 seconds on the same target. The beam starts over on a new target, or when the Griffin is knocked back. |

Balance (`node tools/balance-test.js 120 <name>`): Bees 56%, Owl 46%, Thunder Cloud 53%, Griffin 53%. The bot plays all four: Bees and the Griffin defend, the Owl backs up pushes, and the Thunder Cloud starts pushes from behind the King Tower; it answers a Thunder Cloud with air-hitters.

## Arenas 5 to 10

Six more arenas follow Stormspire on the Trophy Road, four cards each (24 in all). **Eclipse Throne (Arena 10) is the last arena**: past it the lobby's bar counts toward the end of the Trophy Road (7,000) and then reads *Top arena*. Every card works like a well-known card of the genre (the *Works like* column) with Kingdom Clash's own name, look, sounds and description; its numbers are that card's tournament-level stats brought to this game's level-1 scale (health ×0.69, damage ×0.46, buildings a little sturdier), so they sit beside the older cards. Rarity sets the starting level as for every card (Rare 3, Epic 6, Legendary 9), and they use the same Level 15 upgrade tables and Ruby costs. Cards are in `js/cards.js`, their mechanics in `js/sim.js`, their art in `js/art2.js`, and `node tools/arenas5-10-test.js` checks every mechanic below.

| Arena | Trophies | Theme |
| --- | --- | --- |
| 5 Frostfang Keep | 2,000 | ice and snow |
| 6 Blackwater Harbor | 2,600 | pirates and ocean |
| 7 Gearforge Citadel | 3,300 | machinery and electricity |
| 8 Crystal Chasm | 4,100 | underground crystals |
| 9 Skyward Sanctuary | 5,000 | floating islands and healing |
| 10 Eclipse Throne | 6,000 | dark magic and a fallen kingdom |

| Card | Energy | Rarity | Works like | What it does in the game |
| --- | --- | --- | --- | --- |
| Frost Sprite | 1 | Common | Ice Spirit | Very fast; leaps at the first enemy within 2.5 tiles (air or ground) and bursts, freezing everything within 1.5 tiles for 1.2 s. Used up by the leap. |
| Icebound Giant | 2 | Rare | Ice Golem | Slow, cheap tank that only walks for buildings; when it shatters it damages and slows (35%, 1 s) air and ground in 2 tiles. |
| Winter Sage | 3 | Legendary | Ice Wizard | Range 5.5, small splash, every hit slows 35% for 2.5 s; a frost blast (3 tiles) as he lands. |
| Flash Freeze | 4 | Epic | Freeze | Instant: freezes every enemy troop, building and tower within 3 tiles for 4 s (no moving, no attacking, reloads start over), with a little damage. |
| Dock Raiders | 3 | Common | Goblin Gang | Three very fast cutlass pirates (ground) and two harpoon throwers (range 5, air and ground). |
| Boarding Barrel | 3 | Epic | Goblin Barrel | Thrown from your King Tower to anywhere; breaks on landing and lets out three cutlass pirates. |
| Harpoon Captain | 3 | Legendary | Fisherman | Melee; throws his harpoon at a ground enemy 3.5 to 7 tiles away (0.4 s wind-up, 3 s between throws): a troop is reeled in to him and slowed; a building or tower can't move, so he pulls himself to it. Pulled troops cross the river on the rope. |
| Broadside Cart | 5 | Epic | Cannon Cart | Fast, range 5.5, ground only, behind a plank shield that takes every hit; when the shield breaks it stops and becomes a cannon building (its full health) that crumbles over 30 s. |
| Coil Tower | 4 | Common | Tesla | A building hidden underground (troops and towers can't target it; spells can) until an enemy comes within 5.5 tiles; it rises (0.6 s), zaps air and ground, and sinks again after 1 s with nothing in range. Lasts 30 s. |
| Sparkbots | 4 | Rare | Zappies | Three robots, range 4.5, air and ground; every shot stuns for 0.5 s. |
| Steel Titan | 8 | Epic | Golem | Huge, slow, buildings only; when destroyed it bursts (2 tiles) and splits into two Titanlings, which also go for buildings and burst when they fall. |
| Arc Cannon | 6 | Legendary | Sparky | Slow; charges for 4 s (while moving too) and fires only with a full charge: a 1.8-tile ground splash for very high damage. Any stun or freeze drains the charge. |
| Gem Flash | 2 | Common | Zap | Instant: damage and a 0.5 s stun on troops, buildings and towers within 2.5 tiles. |
| Shard Guards | 3 | Epic | Guards | Three fragile spearmen (range 1.6) with crystal shields: a shield takes the whole of the next hit, however big, before it shatters. |
| Crystal Drill | 4 | Epic | Goblin Drill | A building placed anywhere: it bores from your King Tower (untouchable underground), bursts up (damage in 2 tiles), sends out a Crystal Imp every 3 s and two more when it breaks. Lasts 10 s. |
| Prism Archer | 4 | Legendary | Magic Archer | Range 7; each bolt flies on in a straight line past its target and hits every enemy in its way once. |
| Sun Sprite | 1 | Rare | Heal Spirit | Leaps at an enemy, a small burst of damage, then a glow that heals friendly troops within 2.5 tiles for a second. |
| Celestial Guardian | 4 | Rare | Battle Healer | Melee tank; every swing heals friendly troops within 4 tiles (herself too); she mends herself while not fighting. |
| Cloud Drake | 4 | Epic | Baby Dragon | Flying, range 3.5, splash on air and ground. |
| Dawn Phoenix | 4 | Legendary | Phoenix | Flying melee on air and ground; when destroyed it bursts in flame and leaves an egg; if the egg lasts 4.3 s the Phoenix is reborn (once). |
| Wraith Army | 3 | Epic | Skeleton Army | Fifteen fragile spectral swordsmen. |
| Doom Meteor | 6 | Rare | Rocket | A slow meteor from your King Tower; huge damage in a 2-tile area, a quarter of it on towers, with a knockback. |
| Abyss Gate | 5 | Legendary | Graveyard | A portal over any spot (4 tiles) for 10 s: 13 wraiths climb out at random spots inside it, from 2.2 s on. |
| Dread Knight | 7 | Legendary | Mega Knight | Heavy; a shockwave as he lands (2.2 tiles), every swing splashes ground troops around his target, and he leaps onto a ground enemy 3.5 to 5 tiles away (untouchable in the air), landing with the same shockwave. |

**Rules the engine gained** (all in the deterministic simulation, so they work online too): stuns and freezes (towers and buildings too; a stun resets the reload, drains a charge, breaks a beam, cancels a half-thrown hook), shields that absorb a whole hit, healing (pulses and zones), mixed squads, units that spawn units (on a timer, on death, out of a barrel or a portal), a troop that turns into a building, hidden buildings, piercing straight-line bolts, a hook that pulls troops or its thrower, leaps that cross the river, and an egg that hatches. Old cards are untouched.

**Unlocking:** each card is on the Trophy Road in its arena, and from the moment your best trophies reach an arena its cards are in your chests (never before). Opponents pick them up as their trophies pass where they unlock, and computer players use every one: spells on clumps (Gem Flash and Flash Freeze value stopping a charge or a beam), the Doom Meteor on a tower it would finish, the barrel and portal on the weakest tower, the drill beside it, the Steel Titan from the back, the Sun Sprite to heal hurt defenders.

**Balance** (`node tools/balance-test.js 40 ": "`, each new card in place of a starter card with the same job, both decks at level 9): most new cards win 40 to 68% of decided games against the starter deck. The outliers come down to how the computer plays them: the Coil Tower (23%) and Gem Flash (28%) replace a troop the computer attacks with; the Doom Meteor (90%) finishes towers; the Phoenix was trimmed a little.

**Arena art:** all ten arenas have their four images (`img/frostfang_*`, `img/blackwater_*`, `img/gearforge_*`, `img/crystal_*`, `img/skyward_*`, `img/eclipse_*`: badge, battlefield and both side panels, with the battlefields anchored to the game's grid and the crowds seated on each panel's steps). Notes: Blackwater's battlefield was replaced with a sandy harbor whose king pads sit a little close to its archer pads, so that strip is lightly stretched (the same at the top of Eclipse Throne); Skyward Sanctuary's badge came on black, which was cut away to transparency; Eclipse Throne's river is lava (the lava effects of Cinder Keep, with violet fire bowls). A new arena can be added before its art exists: listed under `PENDING` in `js/arenas.js`, its battlefield is drawn in code in its own colours, the lobby and Trophy Road show its name and number on a plaque, and its side panels are a plain gradient; no other arena's art is used. **Size:** the game ships as one file with a 16 MB limit; the images of the Training Grounds and Arenas 1 to 4 were re-saved at the same quality as the later arenas (they had been saved much heavier, with no visible difference), which brought the file from 15.6 MB to 13.2 MB with Eclipse Throne included.

## The card expansion: 24 more cards

24 cards join the ten arenas (14 spells, 9 buildings and a troop), bringing the collection to **70 cards: 22 spells, 12 buildings and 36 troops**. Nothing that was there before changed. Each works like a well-known card of the genre (the *Works like* column) under Kingdom Clash's own name, art and effects; its numbers are that card's tournament-level stats brought to this game's level-1 scale the same way as before (troops and spells: health ×0.69, damage ×0.46; buildings: health ×0.85, damage ×0.33 like the Cannon and the Coil Tower, except the two siege buildings, which use ×0.46 for damage). They start at their rarity's level (Rare 3, Epic 6, Legendary 9) and use the same Level 15 copies and Ruby costs as every card (about 257,000 Rubies to max a common). Damage, health and spawned units grow with the level; energy, durations, radii, lifetimes and special rules don't.

| Arena | Card | Energy | Rarity | Kind | Works like | What it does in the game |
| --- | --- | --- | --- | --- | --- | --- |
| 1 Cinder Keep | Magma Quake | 3 | Rare | Spell | Earthquake | Three tremors over 3 s in 3.5 tiles: ground troops only, slowed 50%; buildings take 4.5×; towers a third of that. |
| 1 Cinder Keep | Ashfall | 4 | Epic | Spell | Poison | A burning ash cloud for 8 s, one hit a second on troops and buildings, air and ground, towers for 30%. No slow. |
| 1 Cinder Keep | Magma Turret | 4 | Rare | Building | Bomb Tower | Lobs splashing magma rocks at ground troops (range 6); erupts when destroyed or burnt out. |
| 2 Briar Hollow | Thornroller | 2 | Legendary | Spell | The Log | Placed on your side; rolls 10.1 tiles straight ahead, hitting each ground enemy once (towers for 20%) and knocking troops back. |
| 2 Briar Hollow | Briar Bind | 3 | Epic | Spell | Vines | Holds the three toughest enemy troops or buildings in 2.5 tiles for 2 s (no moving, no attacking), pulling fliers down so ground troops can hit them; hurts them over the hold. |
| 2 Briar Hollow | Bramble Nest | 4 | Rare | Building | Goblin Hut | A thornling (a thorn thrower that hits air and ground) every 4.5 s for 29 s. |
| 3 Sunstone Arena | Scarab Shrine | 3 | Rare | Building | Tombstone | Two scarabs every 4 s, four more when it crumbles. |
| 3 Sunstone Arena | Dune Mortar | 4 | Common | Building | Mortar | Sets up for 3.5 s; lobs splashing stones at ground troops, buildings and towers 3.5 to 11.5 tiles away, so it hits a tower from your side. |
| 4 Stormspire | Judgment Bolt | 6 | Epic | Spell | Lightning | Three strikes, one after another, on the three toughest enemies in 3.5 tiles (towers too, for 30%), stunning each. |
| 4 Stormspire | Cyclone | 3 | Epic | Spell | Tornado | For 1.5 s drags every enemy troop in 5.5 tiles (air and ground) toward its eye; heavy troops resist; buildings stay. Light damage. |
| 4 Stormspire | Storm Conductor | 5 | Rare | Building | Inferno Tower | A beam on one air or ground target that grows stronger every 2 s and starts over on a new target or a stun. |
| 5 Frostfang Keep | Glacier Slam | 2 | Common | Spell | Giant Snowball | Thrown from your King Tower: damage, knockback and a 35% slow for 2.5 s, air and ground. |
| 5 Frostfang Keep | Frostfang Cage | 4 | Rare | Building | Goblin Cage | No attack; it draws enemy troops, and when it breaks or melts (20 s) a Frost Brute bursts out and fights. |
| 6 Blackwater Harbor | Powder Keg | 2 | Epic | Spell | Barbarian Barrel | Placed on your side; rolls 4.5 tiles over ground troops, bursts and a Buccaneer (a barbarian) jumps out (onto the nearer bank if over the water). |
| 6 Blackwater Harbor | Pirate Barracks | 6 | Rare | Building | Barbarian Hut | Two Buccaneers every 14 s for 35 s, one more when it falls. |
| 7 Gearforge Citadel | Overclock | 2 | Epic | Spell | Rage | For 6 s your troops and buildings in 3 tiles move and attack 35% faster (and for 1 s after leaving); a small jolt to enemies as it lands. |
| 7 Gearforge Citadel | Energy Foundry | 6 | Rare | Building | Elixir Collector | +1 battle energy every 9 s for 70 s (7 in all), never past 10. Battle energy only: no Rubies, Coins, Diamonds or anything kept. |
| 7 Gearforge Citadel | Walking Smelter | 4 | Rare | Troop | Furnace (troop) | A slow walking furnace that goes for buildings and has no attack of its own; two emberlings (fire spirits: leap and burst, air and ground) every 5 s. |
| 8 Crystal Chasm | Prism Echo | 3 | Epic | Spell | Clone | A copy of each of your troops in 3 tiles, beside it: the same attack and abilities, 1 health. No buildings, no enemies. |
| 9 Skyward Sanctuary | Heaven's Guard | 3 | Common | Spell | Royal Delivery | Placed on your side; a capsule lands after 2 s, hurting enemies in 3 tiles, and a shielded Heavenly Sentinel (a royal recruit) steps out. |
| 9 Skyward Sanctuary | Divine Reflection | last + 1 | Epic | Spell | Mirror | Plays the last card you played again, one level higher, for its cost + 1 (shown in your hand, with the card it would copy; "?" until you have played one). It never copies itself or becomes the last card. |
| 9 Skyward Sanctuary | Golden Ballista | 6 | Epic | Building | X-Bow | Sets up for 3.5 s; a bolt every 0.3 s at ground troops, buildings and towers up to 11.5 tiles away. |
| 10 Eclipse Throne | Soulblight | 2 | Epic | Spell | Goblin Curse | A curse for 6 s: enemies wither, take 20% more from your side, and every enemy troop that falls under it rises as a wraith on your side (each death once, however many fall together). |
| 10 Eclipse Throne | Abyssal Collapse | 5 | Epic | Spell | Void | Three strikes a second apart; each is shared by how many enemies are inside: one takes it all, 2 to 4 about half each, 5 or more about a fifth. |

**Where they come from:** each is on the Trophy Road inside its arena (Arenas 1 to 4 keep their trophies; a player already past them finds the new rewards waiting to be claimed), drops from chests from the moment the player's best trophies reach its arena, and shows in the collection, the Card Shop and as a card emote. Nothing a player had is reset. Opponents pick them up as their trophies pass where they unlock.

**The computer** uses them all: area spells on clumps (ground-only ones on ground troops; the rolls start behind attackers on its side), Judgment Bolt and Abyssal Collapse to finish a tower, Briar Bind on a big attacker or flier, Heaven's Guard on attackers on its side, defensive buildings by role, siege buildings at the bridge facing the weaker tower, the Energy Foundry behind a tower while nothing is attacking, Overclock and Prism Echo on its own pushes, and Divine Reflection only on a card worth copying, where it was just played.

**Balance** (`node tools/balance-test.js 30 "X:"`, each card in place of a starter card with the same job, both decks at level 9): most win 50 to 73% of decided games against the starter deck. The low ones are about how the computer plays them: the Golden Ballista (25%) and Dune Mortar (38%) in place of the Rhino leave the deck without a tank to protect them; Briar Bind, Cyclone and the Storm Conductor (33 to 40%) are control cards it uses plainly. The Scarab Shrine (83%) does what its reference card does, pulling the starter deck's Rhino away from the towers. Ashfall and Abyssal Collapse were trimmed. A battle full of spawners and copies runs at about 0.3 ms a step.

`node tools/expansion-test.js` checks all of this: the collection (70 cards, kinds, names), every card's cost, rarity, arena and road place, each mechanic, levels, the computer playing every one, and collecting, saving and upgrading to 15.

## Play a Friend and Friends (front end; the backend connects them)

From Stormspire on, the **Play a Friend** button beside *Trainers* in the lobby opens a window with two ways to battle a friend (there is no matchmaking with strangers):
- **Invite a friend**: your WardenChat friends, online ones first; *Invite* makes a room and sends its code to that friend through the account, and the window waits (*Waiting for Sam…*). The friend gets a banner in the game (*Sam invites you to battle*, **Battle** or **Not now**); Battle joins the room.
- **Invite with a code**: make a room and read its five-letter code to a friend, or type a friend's code.

The **Friends** button in the top bar (beside Settings) opens the friends list (online first, *Playing Kingdom Clash*, offline) with a *Battle* button for each, friend requests to accept or decline, and **Add friend** by WardenChat name; a dot on it means an invite or a friend request. **Settings** has the **WardenChat account** row (*Sign in* / *Signed in as …* / *Sign out*), which opens the sign-in window (sign in, or create a WardenChat account). The game keeps no friends list of its own: friends are the player's WardenChat friends.

**The WardenChat account** (`js/account.js`): signing in saves the player's progress to their account (and loads it on another device: the copy with more progress wins, and the other is kept), brings their friends, and connects the **SirSC wallet**: diamonds, coins and membership show what the wallet says, and the server takes the diamonds or coins before a purchase goes through. Until the back end answers (`kc_ping`), all of it stays switched off: the account row says *coming soon*, Play a Friend says **Battles with friends are coming soon** with both options greyed out, and the game saves on the device only, exactly as before. Once accounts are on, a signed-out player sees *Sign in* there instead. Battles with friends use each player's own deck, card levels, King Tower level and evolutions, and no trophies are won or lost.

**Trying it without the back end:** `python3 build-artifact.py demo.html --standalone --accounts-demo` builds the game with a pretend back end (`js/account-mock.js`): sign in as `demo`, `pal` or `sam` (password `kingdom12345`). Each tab keeps its own session, so a second tab can be a second player: invite them from Friends and accepting starts a battle between the two tabs (in the demo the two tabs share one progress save).

**What is built** (the front end):
- The screens: Play a Friend with its states (your friends to invite, a room code to share, typing a code, waiting for the invited friend, starting), the Friends window, the invite banner, the account row, the *Waiting for your opponent…* note in battle, and the online result screen.
- The battle side (`js/game.js`, the online part): both players run the same simulation from the same seed and send each other only their card plays (lockstep): a play made at tick *t* happens at tick *t* + 9 on both screens, a screen runs a tick only once it has every play the other made for it, each message repeats every play the other side hasn't confirmed, the second player sees the battle mirrored so each has their own side at the bottom, checksums are compared every two seconds (*out of sync* stops the battle), and a player who leaves loses. The simulation uses only exact arithmetic so two browsers compute the same battle (`tools/cards-test.js` checks both).
- Rooms, codes and friend invites (`js/net.js`), written against a small transport: a lobby with `emit`, `on`, `presence`, `peers`, `onPeers` and `join(name)` for a room per battle, and a friends provider (`list`, `invite`, `onInvite`, `decline`). Everything a player sends (their setup and plays) is checked before use.
- The WardenChat account (`js/account.js`): Supabase Auth, the cloud save, the SirSC wallet, friends, presence and invites (`kc_*` functions), and a room transport over Supabase Realtime (a private channel per room code). It reaches the game through `js/backend.js` (`KCBackend`), which the screens use: `pay` before any diamond purchase, `exchange` for coins, `saved` after every change of progress (sent two seconds after the last one).

**Trophy battles checked by the server.** Signed in, every trophy battle comes from the server (the `kc-battle` Edge Function): it picks the opponent and the seeds and reads your cards from your saved progress; the game plays that battle; at the end only your card plays go back, and the server replays the battle with the game's own code (the simulation and the computer player are deterministic) and pays the trophies for the result it finds. Trophies, best trophies, the record and the streak are then the server's, so editing a save can't change them. The server's code is the game's own files bundled by `python3 build-server.py` into `server/kc-battle-core.mjs` (with `server/verify.js`); `node tools/verify-test.js` plays battles the way the game does and checks the server's replay of each comes out the same, that tampered plays are caught and that trophies follow the game's rules. A rules version stamped in both builds keeps the server from checking a battle with other rules. Leaving a battle (closing or reloading the page) still counts as a loss; a finish that can't be sent waits on the device and goes before the next battle. Signed out, trophy battles are local as before.

**Live play is off until a player signs in**: `LIVE = false` at the top of `js/net.js`, and battles with friends switch on with the signed-in account's transport. Messages the transport relays between the two players in a room: `mp.start` (from the host: the seed and both players' setups), `mp.step` (each player's plays, about 15 a second), `mp.emote`, `mp.bye`. **`BACKEND_HANDOFF.md`** is the back-end handoff: a prompt for Codex, the exact contract the front end is built against (one migration in `warden-chat`), and how every part of the game works.

## Evolutions

Evolutions open in Sunstone Arena. An evolution is unlocked once, with **6 Evolution Shards** (Magic Items, or the Evolution part of the card's window) or from the Diamond Pass, and then works in every battle: **every second or third play of that card is the evolved one**. A card in your hand shows a violet pip for each play counted; when the next play will be evolved, the card turns into its violet evolved card and glows. Evolved troops stand a little bigger in a violet glow. Unlocking one plays its own scene: shards swirl into the card, it shakes and glows, then bursts into its evolved card. Seven are built (`KC_EVOS` in `js/cards.js`, mechanics in `js/sim.js`, checked by `node tools/evo-test.js`):

| Card | Evolved | Every | What changes | Against the plain starter deck (`node tools/balance-test.js 80 Evo`) |
| --- | --- | --- | --- | --- |
| Snowman | Giant Snowballs | 3rd | snowballs 1.5x the size and 1.5x as fast, same damage; an ice crown | 58% |
| Archers | Ricochet | 3rd | each arrow bounces on to another enemy within 2.5 tiles for 45% of its damage (not towers) | 60% |
| Wolves | Pack Howl | 2nd | while two or more of the pack are within 3 tiles, they bite about 50% faster | 58% |
| Gladiator | Shield Bash | 3rd | arrives with a shield worth a fifth of its health (a violet bubble); when it breaks, it bashes every ground enemy within 2 tiles | 61% |
| Hawks | Dive | 2nd | each hawk's first strike on a new target does double damage | 61% |
| Gorilla | Chest Pound | 2nd | every third hit is a chest pound for double damage, with a shockwave | 60% |
| Fireball | Burning Ground | 2nd | leaves the ground burning for 2 seconds (15% of its damage a second, towers at the spell's share) | 58% |

From 700 trophies opponents start to have the evolutions of cards in their deck (one or two; 20% each at 700, rising to 60%).

## The Diamond Pass

A season pass in the lobby (the Diamond Pass plaque; a small button under the chests on narrow screens), open from Sunstone Arena. **A season is a week**, Monday to Monday: when a new one starts, the rewards you reached but didn't claim are added for you (shown in a reveal), the pass starts again at tier 0, and the Diamond Pass track is bought for the week (members always have it; a pass bought before seasons were weekly lasts through the first weekly season). The Shop and the pass show the season and the time left. Every **crown** you take in a trophy battle is a pass point, and every 8 make a tier (15 tiers). Each tier has a **free** reward and a **Diamond Pass** reward, all shown before you buy:

- Free path: rubies, wild cards, **4 Gold Chests**, and **2 Evolution Shards** in all (tiers 5 and 10).
- Diamond Pass path: **the week's featured evolution at tier 1** (a different one each week, in turn), Gold, Platinum and Legendary Chests, rubies, wild cards, books and 4 more shards.

The Diamond Pass is bought in the **Shop** (first tile in Daily Offers) for **10 diamonds** (`PASS.price` in `js/progress.js`), with a second click to confirm. Members get it as part of their membership (`member` in the save; the membership itself comes with the wallet). An evolution you already own comes as its 6 shards instead. The result screen shows the crowns you earned and any new tier. In the pass, each tier's number sits in a **ring that fills like a progress bar**: the tier you're on fills as you earn its 8 crowns (half drawn = halfway there), tiers you've reached are full, tiers ahead are empty.

## The King Tower

A **King Tower** button in the top bar shows its level (1 to 15). The level sets the health and damage of all three of your towers in battle (8% a level, like card levels; level 1 is a 2,400 HP King Tower and 1,400 HP Archer Towers). To reach level L you need **L cards at level L or higher**: 2 cards at level 2 for level 2, 3 at level 3 for level 3, and so on up to 15 cards at level 15. Upgrading is then free and plays its own scene. Its window shows the towers' stats now and after, how many cards qualify (each card shown, greyed out until it is high enough), and the Upgrade button; the button in the top bar gets a green dot when an upgrade is ready, and upgrading a card that makes it ready says so. Trophy opponents' King Towers use the same rule (counting their collection along with their deck past level 8); trainers stay at level 1. Rules in `kingInfo` and `upgradeKing` in `js/progress.js`.

## Emotes in the Shop

The Shop has an **Emotes** section (and buttons at the top to jump to Daily Offers, Chests or Emotes). There are **33 emotes** to buy. Fifteen are the game's own King: Love Struck, Too Cool, Party Time, Dizzy, Nervous, Facepalm, Blow a Kiss, Hello!, Applause, Shh!, Popcorn, Champion, Mind Blown, Smug and Salute, each animated with its own sound. The other 18 are **card emotes**, one starring each card: its character in the sender's colours, with a move and an effect of its own (the Rhino charges and snorts steam, the Wolves howl musical notes, the Gorilla pounds its chest, the Skeletons rattle with bones flying, the Snowman stands proud in falling snow, the Archers hit a target, the Cannon fires, the Fireball blazes, the Mole peeks out of its hole, the Camel Jockey gallops with its lasso spinning, and so on), drawn from the card art (`portrait(id, w, h, { bare: true, team })` in `js/art.js`). **Three are on sale each day** from all 33 (the same three all day, a new set at midnight, skipping ones you own), each for **5,000 rubies or 1 diamond** (a diamond takes a second click to confirm; `EMOTE_SHOP` in `js/progress.js`). A bought emote is yours for good and joins the eight everyone has in the battle emote panel, which turns pages (an arrow button) once you have more than eight. Each opponent has four of the Shop's emotes of its own to use.

## Cards from chests before the Trophy Road

A chest can give **any card of the arenas you have reached**, found or not, not just the cards you have found. So in Briar Hollow a chest can hold Spears or a Flail Knight before the Trophy Road gets there, and it is found the moment it comes out (shown as *New card!*). Cards of arenas you haven't reached never drop. The Trophy Road still gives its card if you already have it (as copies).

## Emotes

In battle, the speech-bubble button at the bottom left of the arena (or **E**) opens the emote panel over the bottom of the arena: a mute button for the opponent's emotes, eight picture emotes of the game's own King (laughing, crying, angry, thumbs up, amazed, yawning, cheeky, thinking), and six phrases (*Good luck!*, *Nice play!*, *Whoa!*, *Thanks!*, *Good game!*, *Oops!*). An emote pops up beside its player's King Tower, animated, with its own sound, for under three seconds. Three emotes in a row and the panel rests for 3.5 seconds.

The opponent emotes back about a third of the time (more often to *Good game!* after the match), with a fitting reply, and about 40% of the time after taking one of your towers or winning. Muting hides its emotes for that battle. Everything lives in `js/emotes.js`; `KCEmotes.send(team, id)` is the one way an emote goes up, ready for an online opponent later. Chances are in `CHANCE` at the top.

## Magic items

A **Magic Items** tab sits beside the card collection (Cards → Magic Items). Pick an item to see the cards it can be used on, or use it from a card's details window.

- **Wild cards** (common, rare, epic, legendary) count as copies of any card of that rarity and fill up to the copies the card needs for its next level. They come from chests **from Arena 2 on**: none in wooden chests, from 2–4 common in silver up to 30–40 common, 8–12 rare, 2–3 epic and a 10% chance of a legendary in mythic (more with account level).
- **Book of Common / Rare / Epic / Legendary** fill all the copies a card of that rarity still needs for its next level; the **Book of Books** works on any rarity. The **Hammer of Books** upgrades a card one level for free: it fills any copies the card is missing and needs no rubies.
- Books and the hammer are rare finds: never in wooden chests, 0.1% in silver, 0.2% gold, 0.4% platinum, 0.7% legendary and 1% mythic (one roll per chest). Tested over 20,000–40,000 rolls.
- **Evolution shards** have a slot in the tab; nothing gives them yet.
- Item art is drawn in SVG (`js/items.js`), each item built from separate parts. In a chest reveal the parts fly in from every side, each trailing a comet, over a turning magic circle, and snap together; then the item flashes, a shockwave rolls out and its name appears. Books, the hammer and epic or legendary wild cards form more slowly and get a *Rare find!* tag.
- The **Hammer of Books** has a living texture: its head shifts colour, runes scroll across it, a sheen sweeps over it and the book in its face glows, everywhere it is shown. Every item has a passing sheen. With reduced motion, none of it moves.
- **Growing a card has its own scene** (`js/upgrades.js`), over everything, for every way a card grows:
  - *Upgrade with rubies*: copies stream out of the card's bar and rubies pour in from below, the card charges up and shakes, then bursts; the level number slams to the new one, Health and Damage count up, and the XP (and any account level-up) shows.
  - *Hammer of Books*: the hammer swings in and strikes the card three times (sparks, cracks of light, the screen shakes); the third strike bursts it into a rainbow level-up, *Free upgrade!*
  - *Wild cards*: the wild cards fly in one after another and melt into the card, each counting into its bar.
  - *Books and the Book of Books*: the book drops in, shakes and falls open, its pages turn and fly into the card as light, filling its bar; *Upgrade ready!* if it can now level.
  A click (or Space or Enter) skips to the end, another click closes it, Escape closes it. With reduced motion it opens on the end.
- Rules and drop tables are `MAGIC` and `MAGIC_RULES` in `js/progress.js`.

## The economy

Every number is in `ECONOMY` at the top of `js/progress.js`; `tools/economy-report.js` estimates what players earn with them, and `tools/progress-test.js` checks the rules. The aim: cards around **level 7–8 entering Arena 4** and 8–9 at 1,200 trophies, a full deck at level 15 in about a year of regular play.

**Three currencies.**
- **Rubies** (red gems) are the game's own currency: chests, battle wins, the Trophy Road and the Pass pay them; card upgrades, the Shop's card offers and chests, and emotes cost them. They never leave the game, so Kingdom Clash can't be farmed for SirSC Coins. Older saves' coins became Rubies one for one (in their chest slots and Shop offers too); nothing was reset.
- **Coins** are the SirSC wallet's currency (the gold coin chip with ⇄ in the top bar). The game never pays Coins out. They can be swapped one way for Rubies, **1 Coin = 1 Ruby**, or spent on the Shop's **Coin Cards**, together up to a **daily limit set by the highest arena reached**: 500 in Arena 1, 1,000 in Arena 2, 2,000 in Arena 3, 4,000 in Arena 4, 6,000 in Arena 5, then 7,000, 8,000, 9,000 and 10,000 from Arena 9. A player with a big wallet gets a head start on Rubies, but copies still hold them back (see the *wallet-rich* column below). **Wallet:** a signed-in player's Coins are their SirSC wallet's; the server takes them and enforces the limit (`kc_exchange`, see `BACKEND_HANDOFF.md`) before the Rubies are added.
- **Diamonds** are the premium currency: the Diamond Pass, chest skips, the mega bundle, emotes, and the 5,000-Ruby bundle. Rubies and Coins never buy Diamonds.

**Upgrades.** Rubies per level are the same for every rarity: 5, 20, 50, 150, 400, 1,000, 2,000, 4,000, 10,000, 15,000, 25,000, 40,000, 60,000, 100,000 (level 1→2 first). A card starts at its rarity's level and pays only the steps from there:

| Rarity | Starts at | Copies per level | Copies to 15 | Rubies to 15 |
| --- | --- | --- | --- | --- |
| Common | 1 | 2, 4, 10, 20, 50, 100, 200, 400, 800, 1,000, 1,500, 2,500, 3,500, 5,500 | 15,586 | 257,625 |
| Rare | 3 | 2, 4, 10, 20, 50, 100, 200, 300, 400, 550, 750, 1,000 | 3,386 | 257,600 |
| Epic | 6 | 2, 4, 10, 20, 30, 50, 70, 100, 130 | 416 | 257,000 |
| Legendary | 9 | 2, 4, 6, 9, 12, 14 | 47 | 250,000 |

The first copy of a card unlocks it and isn't counted as a duplicate. The card window shows the level, copies and Rubies for the next level, what's still missing, the health and damage now and at the next level, and what's left to level 15; the collection shows each card's copies and Ruby cost. Levels 13, 14 and 15 get a grander upgrade scene (level 15 is rainbow and says *Max level!*).

**Rewards scale with trophies first, then account level.** Copies are what limit progress (a big wallet can pay Rubies; it can't make copies), so rewards start small and grow late. The arena your trophies put you in sets the base: cards ×0.30, 0.37, 0.45, 0.55, 1.375, 1.925, 2.75, 3.3, 4.1 and 5.0 for Arenas 1 to 10 (Rubies a little less). Inside an arena rewards climb toward the next arena's, stopping 20% short, so every new arena is a clear step up (at least +15%); the long Stormspire stretch (900 to 2,000) climbs the most, so the late game pays what level 15 costs. Past Eclipse Throne, +5% every 500 trophies up to +30%. The account level multiplies that by 1.5% a level, up to level 40. Which cards can drop depends only on the **highest trophies you've reached**, so a high account level never brings cards of an arena you haven't reached. Values loaded from a save are checked: negative or broken numbers become 0, levels stay between the rarity's start and 15, best trophies are never below current trophies.

**Chests** keep their names, looks and timers. Their base contents (multiplied by the scaling above):

| Chest | Rubies | Cards | Rares | Epics | Legendaries |
| --- | --- | --- | --- | --- | --- |
| Wooden | 15–25 | 6 | 12% chance of one | – | – |
| Silver | 40–60 | 16 | at least 1 | 1% | – |
| Gold | 120–170 | 40 | at least 3 (11%) | 4% | 0.3% |
| Platinum | 320–420 | 90 | at least 8 (13%) | 30% | 2% |
| Legendary | 800–1,000 | 200 | at least 20 (15%) | at least 1, +50% | 8% |
| Mythic | 1,800–2,300 | 420 | at least 45 (16%) | at least 2, +50% | at least 1 |

Epic and legendary chances grow more slowly than the scaling. Floors are shown on the Shop's chest tiles. A rarity with nothing eligible yet is paid in the rarity below (a legendary as 3 epics, an epic as 5 rares). A chest's contents are rolled once, when it is won, bought or claimed, and saved with it, so reopening the game can't reroll them.

**Skipping a chest timer.** Under every waiting chest a blue button opens it now for diamonds: 1 for every 5 minutes of timer left, rounded up (`ECONOMY.skip`). A locked chest costs its whole timer (wooden 1, silver 3, gold 12, platinum 36, legendary 96, mythic 144); an unlocking one gets cheaper as it runs. The first click asks (*Open?*), the second pays and opens it at once; a chest already unlocking in another slot carries on. With too few diamonds it says how many are needed and nothing is spent.

**The Shop.** Card offers hold at most 50 commons, 10 rares or 1 epic (legendaries aren't offered); the 1-diamond mega bundle is 100 commons, 20 rares or 2 epics. Chests for Rubies: **one of each a day**, Wooden and Silver from Arena 1, Gold from Arena 2, Platinum from Arena 3, Legendary and Mythic from Arena 4 (by best trophies). A chest's price is twice its Rubies plus half the value of its cards (a copy is valued at 20 / 200 / 2,000 / 40,000 Rubies by rarity; `ECONOMY.shop.chestPriceScale`), so a bought Mythic costs about 57,000 Rubies in Arena 4. The free daily Wooden Chest holds 3× a normal one.

**Diamond-only sections** (made fresh at midnight; each item sells once a day; `ECONOMY.diamondShop`):
- **Daily Deals**: always two bundles of wild cards and Rubies, each worth over twice its price (the tile shows how much, counting copies at the mega bundle's rate and Rubies at the Ruby bundle's). *Daily deal*: 300 common and 20 rare wild cards and 4,000 Rubies for 2 diamonds in Arenas 2–4; *Big deal*: 800 common, 80 rare and 2 epic wild cards and 15,000 Rubies for 6. Contents and price grow together with the arena (half in Arena 1, up to 3× late), so the value stays the same; epic wild cards appear once an epic card can drop.
- **Magic Shop**: four different magic items a day, only ones you can use, rarer ones less often. Prices: Common Wild Cards ×40 1, Rare Wild Cards ×8 2, Epic Wild Card 4, Legendary Wild Card 12, Evolution Shard 6 (from Arena 3), Book of Common 6, Book of Rare 9, Book of Epic 13, Book of Legendary 17, Book of Books 21, and the **Hammer of Books 25**, the most.
- **Card Shop**: the three best cards your arena can give (highest rarity first, by best trophies; maxed cards skipped): a legendary ×1 for 10 diamonds, an epic ×3 for 6, a rare ×25 for 3 (a common ×150 for 2). A card you haven't found yet is unlocked by its first copy.

**Other sources.** A trophy win pays 10 Rubies × the Ruby scaling for the first 20 wins of each day. Trophy Road Rubies: 10, 30, 60, 145, 240, 420, 600, 900, 1,200. Diamond Pass Rubies: 375 to 1,050 on the free path, 1,125 to 2,250 on the paid one. **There are no daily quests or achievements in the game.**

**Opponents** follow the same curve as players (`ECONOMY.foeLevels`): average card level 1 below 50 trophies, about 4.5 at 300, 6.5 at 600, 7.5 at 900, 8.5 at 1,200, 10 at 1,500, 12 at 2,000, 13.5 at 3,000, 14.5 at 4,000 and 15 from 5,000 (rares, epics and legendaries are then raised to where their rarity starts). Their King Tower uses the players' rule (level N needs N cards at level N), counting the rest of their collection as levelled with their deck once all eight are past 8.

**Estimates** (`node tools/economy-report.js`; it uses the game's own chest rolls; the assumptions are at the top of the file). A day for five kinds of player:

| Player | Trophies | Level | Wins | Chests | Rubies | (of it from wins) | Commons | Rares | Epics | Legendaries | Per common card | Per rare card |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| New player, low trophies | 60 | 2 | 6 | 5.21 | 278 | 18 | 63 | 14.5 | 0.00 | 0.00 | 10.6 | 3.63 |
| Early Arena 1 | 200 | 6 | 8 | 7.99 | 456 | 24 | 104 | 24.3 | 0.00 | 0.00 | 17.3 | 6.07 |
| Mid game, Arena 3 to 4 | 850 | 18 | 10 | 10.0 | 1,095 | 50 | 228 | 42.6 | 0.00 | 0.43 | 22.8 | 6.09 |
| Advanced, high trophies | 2,000 | 32 | 12 | 12.0 | 4,633 | 228 | 942 | 138.8 | 3.18 | 0.68 | 85.7 | 17.4 |
| Late game, chasing level 15 | 4,000 | 40 | 15 | 15.0 | 15,109 | 750 | 3,047 | 445.0 | 6.46 | 0.97 | 277.0 | 55.6 |

A whole career with the starter deck (wild cards and Shop purchases left out; trophies follow a fixed schedule):

| Milestone | Spreading rubies over the deck | Focusing one card first | Casual: half the play, trophies 1.6x slower | Wallet-rich: swaps the daily Coin limit every day |
|---|---|---|---|---|
| first card at 7 | day 10 | day 10 | day 20 | day 7 |
| cards at 600 trophies | day 12: 7 6 7 7 6 7 7 6 | day 12: 7 7 7 7 6 7 6 6 | day 20: 6 6 6 7 7 7 7 7 | day 12: 6 6 6 7 7 8 7 7 |
| deck levels after 2 weeks | 7 7 7 7 6 7 7 7 | 7 7 7 7 7 7 7 7 | 5 5 6 6 6 6 6 5 | 7 6 7 7 7 8 7 7 |
| whole deck at 7 | day 16 | day 14 | day 30 | day 15 |
| cards at 900 trophies | day 21: 8 8 8 7 7 7 8 7 | day 21: 8 8 7 7 7 7 8 8 | day 34: 7 7 7 7 7 8 7 8 | day 21: 8 7 8 8 7 8 8 7 |
| first card at 9 | day 26 | day 26 | day 53 | day 24 |
| cards at 1200 trophies | day 35: 9 9 8 9 8 8 9 8 | day 35: 8 9 9 9 8 8 9 9 | day 56: 8 8 9 8 8 9 8 8 | day 35: 8 8 9 9 9 9 8 9 |
| whole deck at 10 | day 71 (about 2.3 months) | day 70 (about 2.3 months) | day 126 (about 4.1 months) | day 62 (about 2.0 months) |
| first card at 11 | day 75 (about 2.5 months) | day 74 (about 2.4 months) | day 133 (about 4.4 months) | day 67 (about 2.2 months) |
| deck levels after 3 months | 11 11 11 11 10 10 10 10 | 11 11 11 11 10 10 10 10 | 9 9 10 9 9 9 9 9 | 11 11 11 11 11 11 11 11 |
| cards at 2000 trophies | day 132: 12 12 12 12 11 11 11 11 | day 132: 12 12 12 12 11 11 11 11 | day 212: 11 12 12 11 11 11 11 11 | day 132: 12 13 13 13 13 12 12 12 |
| whole deck at 12 | day 150 (about 4.9 months) | day 149 (about 4.9 months) | day 263 (about 8.7 months) | day 118 (about 3.9 months) |
| first card at 13 | day 156 (about 5.1 months) | day 156 (about 5.1 months) | day 277 (about 9.1 months) | day 127 (about 4.2 months) |
| first card at 14 | day 208 (about 6.8 months) | day 208 (about 6.8 months) | day 374 (about 12.3 months) | day 161 (about 5.3 months) |
| whole deck at 14 | day 264 (about 8.7 months) | day 264 (about 8.7 months) | day 477 (about 15.7 months) | day 188 (about 6.2 months) |
| first card at 15 | day 276 (about 9.1 months) | day 277 (about 9.1 months) | day 498 (about 16.4 months) | day 206 (about 6.8 months) |
| whole deck at 15 | day 356 (about 11.7 months) | day 356 (about 11.7 months) | day 641 (about 21.1 months) | day 234 (about 7.7 months) |
| deck levels after 1 year | all at 15 already | all at 15 already | 13 13 13 13 13 13 13 13 | all at 15 already |

## The Trophy Road and Arena 1

Rules live in `js/progress.js` (no screen code; tested by `tools/progress-test.js`).

- **Opening it**: beat Owen, Romeo and Luc. The Battle button then plays trophy battles in **Arena 1: Cinder Keep** (the trainers can't be played again once the road is open: the Trainers button is gone and every battle is a trophy battle).
- **Trophies**: a win is about +27 and a loss about −33 (they depend on the opponent's trophies: see *Matchmaking, trophies and pacing*), never below the arena's floor (0 in Arena 1).
- **Opponents**: computer players with ordinary player names and portraits (nothing in the game labels them). They don't talk: no speech bubbles and no line on the result screen (trainers still do). Their **cards level up one at a time with their trophies**, along the same curve as a player's cards (see *The economy*: about 7–8 entering Arena 4, 15 at 4,000 trophies). Which cards are ahead differs from opponent to opponent, and levels show on their units' health bars. How well they play follows their trophies (see *Matchmaking, trophies and pacing* and *Opponents*). In the headless test (120 matches), players who kept their cards level with their best trophies won 56–61% once settled, near 1,000 trophies; one who never upgraded won 49% and stayed near 300.
- **Road rewards** (claimed on the Trophy Road tab): 20 trophies 50 rubies · 40 **Skeleton Pack** ×6 · 60 Silver Chest · 90 100 rubies · 120 **Cannon** ×4 · 160 Silver Chest · 200 200 rubies · 250 Gold Chest · 300 Arena 2 (coming soon).
- **Chests**: six tiers: Wooden, Silver, Gold, Platinum, Legendary and Mythic (Legendary and Mythic are animated: a pulsing halo, sparkles circling and, on the Mythic, a colour shimmer and float). A trophy win puts a chest in the first free slot (four slots), in a fixed repeating order of 24 that includes every tier. **Arena gate**: each arena allows higher tiers (Arena 1 wooden and silver, Arena 2 adds gold, Arena 3 platinum, Arena 4 legendary, Arena 5 mythic); a chest above the player's arena is given as the highest tier they have reached, in wins, Trophy Road rewards and the Shop. The gate is in `CHEST_RULES` in `js/progress.js` and is **on** (it also covers the crown chest, the daily challenge and the Diamond Pass, whose rewards show the chest you will get). Because it holds the bigger chests back, every chest in Arenas 1 to 4 holds more (`ECONOMY.gateBoost`: cards ×1.9, 1.61, 1.38 and 1.19, Rubies ×1.98, 1.66, 1.4 and 1.19, with extra rares and epics), which keeps the pace the economy was set for (the boosts fall no faster than rewards climb inside an arena, so no chest gets smaller on reaching a new arena: the step up is the new tiers); legendaries mostly come from the Legendary and Mythic Chests. Its contents are decided when it is won. One chest unlocks at a time on a real-time timer (wooden 1 minute, silver 15 minutes, gold 1 hour, platinum 3 hours, legendary 8, mythic 12). **Opening** is a scene of its own: the chest (wooden planks and iron, steel with a blue gem, or gold with a crown) drops in and rattles; a click cracks the lid open in a burst of light rays and sparkles; then each reward comes out one at a time. Rubies count up with a ruby shower. A card flies out face down, glowing in its rarity's colour (rares and new cards shake and take longer), flips over, and its copies count into its level bar, ending on *Upgrade ready!* when it fills. A click during a reveal finishes it, a click after moves on; a badge on the chest counts what's left; a summary closes the scene. Every step has its own sound. Trophy Road cards and Shop purchases use the same reveal without a chest.
- **The Shop** (Shop tab): five offers a day, made from the cards you have found and their levels, each showing exactly what you get. (1) *Closest to upgrade*: the copies your nearest card is missing. (2) *Rare pick*: a rare, one level's worth. (3) *Catch up*: your lowest-level card, cards found on the Trophy Road first. (4) *Mega bundle*: 100 commons, 20 rares or 2 epics of a deck card for 1 diamond. (5) *Ruby bundle*: 5,000 rubies for 1 diamond, buyable any number of times. Card offers hold at most 50 commons, 10 rares or 1 epic; legendaries aren't offered. A copy is priced at 20 rubies (common), 200 (rare), 2,000 (epic) or 40,000 (legendary); 1 diamond = 5,000 rubies (diamonds buy rubies; rubies never buy diamonds). Card offers sell once a day; offers change at local midnight (the clock on the tab is real). Cards you haven't found and cards at level 15 are never offered. Diamond purchases take a second click to confirm. Three more sections sell for diamonds only: **Daily Deals**, the **Magic Shop** and the **Card Shop** (see *The economy*). **Coin Cards** sells card packs for SirSC Coins: four a day from the cards you have found (your deck's first), each the copies toward that card's next level (up to 50 commons, 10 rares or 2 epics; no legendaries), priced like the Shop's card offers at 1 Coin per Ruby of value. The Coins count toward the same daily Coin limit as the Ruby swap, so only packs that fit it are offered; each sells once a day and takes a second click to confirm. With the wallet connected the server takes the Coins first (`kc_coin_spend`). A second row sells **chests for rubies only**, one of each a day (bigger chests from later arenas), with what is inside hidden until opened (each tile shows the card count and ruby range): a **free Wooden Chest** once a day, then Wooden, Silver, Gold, Platinum, Legendary and Mythic. A bought chest opens on the spot (no slot, no timer). **Contents and prices follow the same reward scaling as won chests** (trophies first, then account level; see *The economy*), and a chest's price is twice its rubies plus half the value of its cards. The free daily Wooden Chest holds 3× a normal wooden chest. Diamonds are the SirSC wallet's: a signed-in player's balance is what the wallet says, the server takes the diamonds before a purchase goes through (`kc_spend`), and there is no way to buy diamonds in the game (that happens on Warden Chat).
- **Card levels**: copies plus rubies level a card up, to 15 at most; rares start at level 3, epics at 6, legendaries at 9 (the tables are in *The economy*). Each level adds 8% health and damage. Units in battle show their level on their health bar.
- **Arena cards stay in Arena 1**: Skeleton Pack and Cannon are only found on the Trophy Road. Trainers never use them, and in a Training Grounds match your deck goes back to the eight starter cards (each Arena 1 card swaps for a starter card you left out).
- **Rubies** are the game's own currency and stay in the game. **Coins** are the SirSC wallet's, swapped one way for Rubies with a daily limit (see *The economy*). Both, and Diamonds, belong to the SirSC wallet once a player signs in (0 when signed out): the server decides every Coin and Diamond spend.
- **Arena 1 art**: Cinder Keep has its own four illustrations: the lobby badge, the volcanic grandstand (left) and the lavafall (right) battle scenery, and the molten battlefield itself (dark stone, lava river, reinforced bridges, corner braziers), with ember, lava-glow, heat-shimmer and fiery-explosion effects on top.

| New card | Energy | Rarity | What it does |
| --- | --- | --- | --- |
| Skeleton Pack | 1 | Common | Three skeletons (40 HP, 40 damage each), fast, ground only |
| Cannon | 3 | Common | A building: 700 HP, 70 damage every 0.9 s at ground troops within 5.5 tiles, lasts 30 seconds. Rhinos go for it before towers. |

## Unlocking a new card

Every time a card comes out of a chest, the Trophy Road, the Shop or the Diamond Pass, it gets the show for its rarity (`unlock` in `js/menu.js`), each with its own sound and banner (*New …!* the first time, then *Rare!*, *Epic!* or *Legendary!*; commons show no banner once found):

- **Common** (*New card!*): a blue sparkle burst, then the card flips with a shine.
- **Rare** (*New Rare!*): the card shakes as embers rise off it, then it flips over in a double flash and a small burst of gold rays turns behind it.
- **Epic** (*New Epic!*): the screen dims, a violet vortex turns behind the shaking card and lightning streaks into it, then the vortex implodes and the card flips in a shockwave.
- **Legendary** (*Legendary!*): the screen goes dark, rainbow beams sweep, the card comes down slowly inside a spinning rainbow halo while rainbow comets pour into it, the screen rumbles, a white-out, then the card flips to rainbow fireworks and a shimmering banner.

A click skips to the end.

## The starter deck (level 1)

| Card | Energy | Role | Notes |
| --- | --- | --- | --- |
| Rhino | 5 | Tank | 2,000 HP, only attacks towers, can't be knocked back |
| Wolves | 2 | Swarm ×4 | Very fast, 80 HP each |
| Gladiator | 3 | Mini tank | 900 HP |
| Hawks | 3 | Air ×2 | Fly over the river; ground melee troops can't hit them |
| Archers | 3 | Ranged ×2 | Range 4.5, hit air and ground |
| Snowman | 4 | Splash | Range 5.5, snowballs hit everything they land near |
| Gorilla | 4 | Tank killer | 300 damage a hit |
| Fireball | 4 | Spell | 320 damage in a 2.5-tile circle (30% to towers), knocks back light troops |

Every level adds 8% to HP and damage. Stats live in `js/cards.js`; tower stats, timings and energy are at the top of `js/sim.js`.

## The trainers

Defined in `js/trainers.js` (name, tier, bot skill, how hard their troops hit your towers, portrait, what they say). Every trainer plays the starter deck with the same rules and information a player has (`js/bot.js`); they differ in how fast they react, how long they wait between cards, how well they defend and place cards, and how hard their troops hit your towers.

| Trainer | Tier | Bot | Tower damage | Over 60–80 test matches, the trainer won against… |
| --- | --- | --- | --- | --- |
| Owen | Tutorial | reacts 2.6–4.2 s late, 4–7 s between cards, barely defends, no Fireball | 25% | a good player 0%, a sloppy player 0%, a random clicker 2% |
| Romeo | Mid tier | reacts 1.7–2.9 s, 2–3.4 s between cards, defends about half of pushes | 45% | a good player 22%, a sloppy player 18%, a random clicker 63% |
| Luc | Hard | reacts 1.4–2.5 s, 1.7–2.9 s between cards, defends most pushes, fireballs clumps | 60% | a good player 48%, a sloppy player 40%, a random clicker 88% |

`node tools/trainers-test.js 100` reruns those numbers (add `romeo` or `luc` to test one trainer). Any trainer beats a player who never plays a card.

Progress is saved in this browser: which trainers you have beaten, your record against each, your name and your account experience (a win is 20 XP, a draw 10, a loss 6, plus 30 for the first win against each trainer; 100 XP per level). Losing to a trainer costs nothing; you can replay any trainer you have unlocked from the opponent picker or the path.

## Files

| File | What it does |
| --- | --- |
| `js/cards.js` | The 8 cards and the starter deck |
| `js/trainers.js` | Owen, Romeo and Luc |
| `js/arenas.js` | Arena art: each arena's centerpiece, scenery panels (with crowd rows and lights) and battlefield image with its tile mapping; loads each image once |
| `js/progress.js` | Progress and its rules: trainers, trophies, bots, chests, road rewards, card levels, the deck |
| `js/backend.js` | Where the back end plugs into the game (`KCBackend`): account status, sign-in, the cloud save, friends, the battle transport, and paying with the SirSC wallet |
| `js/account.js` | The WardenChat account, the front-end half: Supabase Auth, the cloud save, the SirSC wallet, friends, invites and Realtime rooms (the back-end half is `BACKEND_HANDOFF.md`) |
| `js/account-mock.js` | A pretend back end following the contract, for `--accounts-demo` builds only (its trophy battles are checked with the server's bundle) |
| `server/verify.js` | The server's trophy-battle check: the opponent, the player's side, the replay and the trophies after it, all with the game's own rules |
| `server/kc-battle-core.mjs` | Generated by `build-server.py`: the game's rule files and `server/verify.js` in one ES module, for the `kc-battle` Edge Function (Deno) |
| `build-server.py` | `python3 build-server.py` writes `server/kc-battle-core.mjs` and computes the rules version both builds stamp |
| `tools/verify-test.js` | `node tools/verify-test.js [battles]` checks the server's replay against battles played the way the game plays them, tampering, and the trophy rules |
| `js/net.js` | Play a Friend (front end, live play off until the backend connects): room codes, friend invites, checking what the other player sends, and the transport the backend provides |
| `js/emotes.js` | Battle emotes: the panel, the King's faces (shaded SVG: lit skin, a curly beard, a jewelled gold crown over velvet in the sender's colour, glints in the eyes), the bubbles, and when the opponent emotes |
| `js/upgrades.js` | The full-screen scenes for upgrading a card and using a magic item on it |
| `js/items.js` | Magic item art (SVG built from parts that fly together in a chest reveal) |
| `js/menu.js` | The lobby, the Cards screen (deck, collection, upgrades), chest opening, the Trophy Road tab |
| `js/sim.js` | The battle: fixed 30 steps a second, no DOM, seeded, so it runs the same in the page, in Node and later on both ends of an online match |
| `js/bot.js` | The computer player: one bot with a skill setting (per trainer, or from an opponent's trophies), the play styles and their deck rules (`STYLES`, `buildDeck`) |
| `js/art.js` | Every troop, tower, card portrait and the arena, drawn in code. Each troop and tower has two views: your side is seen from behind (facing up the arena, toward the enemy) and the enemy faces you; cards use the front view |
| `js/scenery.js` | The Training Grounds side panels. Each draws its illustrated background (`img/grounds-left.webp`, `img/grounds-right.webp`) once into a cache cropped to cover the panel, then each frame the animated spectators seated on the illustrated benches (team-coloured outfits, flags; they jump for the side that takes a tower, celebrate the winner and slump if their side lost), torch glow, embers, twinkling stars and waterfall mist. Bench positions are in `LAYOUT`, in image coordinates |
| `js/audio.js` | Sound effects, music and the crowd, made with Web Audio (no sound files) |
| `js/game.js` | Screens, the game loop, drawing the battle, input |
| `tools/path-test.js` | `node tools/path-test.js` places every ground troop behind and beside each tower, for both teams, and checks it walks around instead of getting stuck |
| `tools/trainers-test.js` | `node tools/trainers-test.js 100 [trainer]` plays each trainer against a good player, a sloppy player, a random clicker and a player who does nothing, and prints how often the trainer wins |
| `tools/cards-test.js` | `node tools/cards-test.js` checks the Cannon (pulls a Rhino, lasts 30 s, placement rules), the Skeleton Pack, card levels, the Briar Hollow cards, and the Sunstone cards (Mole tunneling and placement, Sandstorm slows, the Ram Cart's charge and soldiers, the Camel Jockey's lasso cooldown) and the Snowman's evolution |
| `js/art2.js` | The troops, buildings, card pictures and spell art of Arenas 5 to 10, drawn in code in the style of `js/art.js` and added to it |
| `js/art3.js` | The second design of every character from the starter deck to Arena 4: chibi proportions, big eyes with glints, brows that frown and mouths that open in a fight, layered outfits in the team's colours. Its drawing helpers (eyes, mouth, head, legs, torso, arm, sword) are shared as `KCArt3`. Each design keeps its first design's size and options, and replaces it through `KCArt.add` |
| `js/art4.js` | The second design of the Arena 5 to 10 characters and of the Coil Tower and Crystal Drill, built on `KCArt3`'s helpers |
| `js/art5.js` | The expansion's art: its buildings, the units they bring, the Walking Smelter, the spell pictures (on cards and in battle) and all 24 card portraits, built on `KCArt3`'s helpers |
| `tools/expansion-test.js` | `node tools/expansion-test.js` checks the 24 expansion cards: collection, costs, arenas and road, every mechanic, levels, the computer playing them, collecting and upgrading |
| `tools/arenas5-10-test.js` | `node tools/arenas5-10-test.js` deploys all 24 new cards, checks each one's energy and rarity and every special mechanic (freeze, stun, shields, splitting, charging, hooks, hiding, piercing, healing, the egg, the portal, the jump), and has the computer play every card in full battles |
| `tools/economy-report.js` | `node tools/economy-report.js` prints a day's rubies and copies for five kinds of player, the days to each upgrade milestone, and careers on the ladder (trophies from battles), using `ECONOMY`, the matchmaking rules and the game's chest rolls |
| `tools/progress-test.js` | `node tools/progress-test.js [matches]` checks old saves, trophies, chests and timers, road rewards, upgrades, the deck and the Training Grounds deck rule, the Shop's offers and purchases, Sunstone Arena, evolutions and the Diamond Pass (2 free shards, the Snowman Evolution at tier 1, claiming, buying), the trophy stakes, the first steps, the deck rules, daily quests, the crown chest and win streaks, deck slots, practice, the daily challenge, the battle log (a replay is the same battle), deck and friend codes, SirSC (how often, level 50, no trophies lost), then plays trophy matches to check where players settle |
| `tools/balance-test.js` | `node tools/balance-test.js [matches]` plays decks with the Briar Hollow cards against the starter deck and times one-on-one trades |
| `tools/evo-test.js` | `node tools/evo-test.js` checks every evolution: it comes round on the right play, each evolved card does what it says against a plain copy in the same fight, and a battle with every evolution on both sides plays out the same twice |
| `tools/sim-test.js` | `node tools/sim-test.js 40` plays 40 bot-vs-bot matches headless and checks they end cleanly (no NaNs, no troops in the river) |
| `img/` | Arena art (see *Arena art*): the Training Grounds and Cinder Keep centerpieces (transparent), scenery panels (793 × 1983) and the Cinder Keep battlefield (1024 × 1536) |
| `BACKEND_HANDOFF.md` | The back-end handoff for Codex: a prompt to paste, the contract (tables, functions, JSON, error codes, Realtime policies, checklist) and how the whole game works |
| `build-sites.py` | `python3 build-sites.py` writes `dist/kingdom-clash-google-sites.html`, the Google Sites launcher, from `dist/kingdom-clash-standalone.html` |
| `build-artifact.py` | Bundles everything into one page, with the images baked in as data URIs: `python3 build-artifact.py OUT.html` (claude.ai Artifact), `--standalone` (a complete page), `--accounts-demo` (with the pretend back end; never published) |

Built copies are in `dist/`: `kingdom-clash.html` (Artifact bundle) and `kingdom-clash-standalone.html` (open anywhere, works offline apart from the Google font, which falls back to a system font).

## Google Sites (the launcher)

`dist/kingdom-clash-google-sites.html` is for a Google Site. Google Sites shows an embed in a small frame that blocks fullscreen, so this file is a **launcher**: the Training Grounds art, the name and one **Play** button, which opens a new tab and writes the full game into it. If the browser blocks the tab, the launcher says so and offers **Play here instead** (the game in the frame). Closing or reloading the game's tab ends it; Play opens it again. Progress saves in each visitor's own browser, and the WardenChat account (cloud save, friends, wallet) connects there once its back end is live.

To put it on a Google Site: open the file in a text editor, copy everything, then in Google Sites choose **Insert → Embed → Embed code**, paste it, and click **Next → Insert**. Drag the embed to the page's full width and about 700 px tall. The file is about 13.7 MB (the arena art is inside it), much larger than Wildcard Chess's; Google Sites documents no size limit for embed code, but if it refuses the paste, host `kingdom-clash-standalone.html` somewhere and link to it instead.

Rebuild it after any change: `python3 build-artifact.py dist/kingdom-clash-standalone.html --standalone`, then `python3 build-sites.py`.

The game saves your progress (everything in `kc.progress`) and the sound and music settings in the browser's local storage; once the backend is connected, a signed-in player's progress is also saved to their account.
