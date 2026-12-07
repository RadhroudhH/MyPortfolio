"""All site copy and project data. Edit this file, then run: python tools/build.py

Rules for this file (from the portfolio brief):
- Only verified facts. Sources: the project docs, git history, jam slides and Radhi's own notes.
- Separate Radhi's work from teammates' work.
- Images are real captures or the game's own art. No generated key art.

Media keys point at assets/media/<key>-<width>.webp (images) or <key>.mp4 (videos).
"""

SITE_URL = "https://radhireychico.vercel.app/"  # hosted on Vercel (deploys from main); change if the domain changes

PERSON = {
    "name": "Radhi Reychico",
    "brand": "RadhMakesGames",
    "role": "Unity game developer & game designer",
    "email": "radhireych6@gmail.com",
    "cv": "Radhi_Reychico_CV.pdf",
    "links": [
        ("itch.io", "https://radhmakesgames.itch.io/"),
        ("GitHub", "https://github.com/RadhroudhH"),
        ("LinkedIn", "https://www.linkedin.com/in/mohamed-radhi-reychico-3698203a0/"),
        ("X", "https://x.com/RadhMakesGames"),
    ],
}

# ── Case studies (each gets /projects/<slug>/) ─────────────────────────────
# Order here = order on the homepage. The first one is the featured project.
CASE_STUDIES = [
    {
        "slug": "neon-ghost-protocol",
        "title": "NEON://GHOST_PROTOCOL",
        "mint": "GHOST",
        "kind": ["Solo project", "Mobile"],
        "summary": "A cyberpunk tower defense for Android that I design, program and balance on my own.",
        "card": "Three turrets with six upgrade tiers each, Hacker enemies that hijack your turrets mid-fight, and soul orbs you tap before the dead respawn.",
        "specs": [
            ("Genre", "Tower defense"),
            ("Platform", "Android (portrait, touch); web build on itch.io"),
            ("Engine", "Unity, C#"),
            ("Tech", "ScriptableObjects, object pooling, Android build pipeline, Blender"),
            ("Team", "Solo"),
            ("My role", "Design, programming, enemy AI, UI, audio integration, balancing"),
            ("Status", "Active development. Version 1 is on itch.io for player feedback."),
        ],
        "links": [("Play on itch.io", "https://radhmakesgames.itch.io/neonghost-protocol")],
        "feature_video": ("neon-ghost-protocol/loop-portrait", "NEON://GHOST_PROTOCOL gameplay"),  # homepage feature
        "head_video": ("neon-ghost-protocol/loop-wide", "NEON://GHOST_PROTOCOL gameplay",
                       "Gameplay: a hacked turret gets repaired, then a boss wave hits the grid."),
        "hero": {"type": "portrait",
                 "images": [("neon-ghost-protocol/shot-4", "A wave of enemies crossing the neon grid while turrets fire"),
                            ("neon-ghost-protocol/shot-2", "A hacked turret: tap it three times to reboot it"),
                            ("neon-ghost-protocol/shot-5", "A soul orb appears: tap it to purge it and damage nearby enemies")]},
        "cover": ("neon-ghost-protocol/loop-wide-poster", "NEON://GHOST_PROTOCOL gameplay: turrets defending a glowing path"),
        "sections": [
            ("The game", [
                ("p", "Enemies march along a glowing path toward your core. You spend gold on three turret types and upgrade them through six tiers each. Two systems keep you tapping instead of watching:"),
                ("ul", [
                    "<strong>Hack Attack:</strong> Hacker enemies take over a turret mid-fight. You tap the turret to reboot it before it fights for you again.",
                    "<strong>Ghost Protocol:</strong> killed enemies drop soul orbs. Tap the orb before it fades or the enemy respawns.",
                    "<strong>Bosses (Jonin class)</strong> have their own attack patterns and don't despawn, so you have to kill them fast.",
                ]),
            ]),
            ("The objective", [
                ("p", "It started as a mobile course project with a fixed checklist: ScriptableObjects, UI driven by data, a simulation system, and proper project setup (build settings, a settings menu, scene flow). I kept going after the class and turned it into a game I want to release."),
            ]),
            ("What I built", [
                ("ul", [
                    "<strong>Three turret archetypes:</strong> Gunner (fast, close range), Sniper (heavy, long range) and Slower (low damage, slows enemies). Tier 6 changes the role of each one: the Sniper's bullets pierce, the Slower adds damage amplification, and the Gunner fires a three-bullet burst.",
                    "<strong>Targeting controls</strong> per turret (first, switch) and a sell option, so placement mistakes can be undone.",
                    "<strong>Enemy waves and AI,</strong> including the Hackers, boss waves and the soul-orb respawn rule.",
                    "<strong>All UI and HUD:</strong> wave counter, gold, turret shop and upgrade panels, built for one-thumb portrait play.",
                ]),
            ]),
            ("Challenges and how I solved them", [
                ("problem", "Tower defense gets repetitive once you find one winning build.",
                 "Each turret type plays differently, enemies counter specific strategies (Hackers punish stacking turrets together), and the soul orbs give you something to do between waves."),
                ("problem", "Phones drop frames when dozens of enemies and bullets are on screen.",
                 "Object pooling for enemies and projectiles, fewer per-frame updates, fewer garbage collection spikes, and lightweight effects that keep the neon look."),
                ("problem", "Balancing 3 turrets × 6 tiers by editing code was slow.",
                 "Every turret and enemy stat lives in ScriptableObjects, so I can tune numbers in the Inspector and test immediately."),
            ]),
            ("What I learned", [
                ("p", "Running a whole solo production: design, implementation, optimization and testing. And listening to player feedback instead of guessing what's wrong."),
            ]),
            ("Result and what's next", [
                ("p", "Version 1 is playable on itch.io. Next: new turrets and enemies, a progression system, better UI and UX, and a Google Play release."),
            ]),
        ],
        "gallery": {"portrait": True, "items": [
            ("neon-ghost-protocol/main-menu", "Main menu"),
            ("neon-ghost-protocol/shot-1", "Opening wave: the shop sits at the bottom of the screen"),
            ("neon-ghost-protocol/shot-2", "Hack Attack: a hacked turret fires at your own towers until you tap it 3 times"),
            ("neon-ghost-protocol/shot-5", "Ghost Protocol: a soul orb appears; tap it to purge it and damage nearby enemies"),
            ("neon-ghost-protocol/shot-3", "Upgrade panel with damage, fire rate, range and slow values"),
            ("neon-ghost-protocol/shot-4", "Late wave with all three turret types"),
        ]},
    },
    {
        "slug": "bubble-trouble",
        "title": "Bubble Trouble",
        "mint": "B",
        "kind": ["Global Game Jam 2025", "Team of 3"],
        "badge": "3rd place, GGJ Tunisia",
        "summary": "A first-person puzzle game in a contaminated soap factory, made in 48 hours.",
        "card": "Find the secret code that shuts down an overloading generator before the timer runs out, using a gun that fires three kinds of soap.",
        "specs": [
            ("Genre", "First-person puzzle"),
            ("Platform", "PC"),
            ("Engine", "Unity, C#"),
            ("Event", "Global Game Jam 2025, theme “Bubbles”"),
            ("Duration", "48 hours"),
            ("Team", "The hoLOGraphics: Radhi Reychico, Yassine Jelassi, Hela Ayadi"),
            ("My role", "Game design, Unity programming, UI"),
            ("Result", "3rd place, Tunisia site"),
        ],
        "links": [],
        "hero": {"type": "wide", "video": "bubble-trouble/loop", "video_label": "Bubble Trouble gameplay"},
        "cover": ("bubble-trouble/loop-poster", "Bubble Trouble: first-person view of a dark soap factory with the soap gun in hand"),
        "sections": [
            ("The game", [
                ("p", "You're a hazmat expert called to the Subsational Soap Factory after a chemical spill corrupted its generator and every machine started to malfunction. Behind each black door with a green light is a puzzle. Solve them to piece together the secret code before the generator overloads."),
                ("p", "Your tool is the <strong>BubsGunny-6000</strong>, a gun loaded with three augmented soaps:"),
                ("ul", [
                    "<strong>Conductive soap,</strong> with a foam that resists water.",
                    "<strong>Magnetic soap,</strong> with a foam that reacts to metal objects.",
                    "<strong>Frost soap,</strong> with a foam that cools things down.",
                ]),
            ]),
            ("The objective", [
                ("p", "Turn the theme “Bubbles” into a tense puzzle game a jury could play in a few minutes, with one clear goal (find the code) and one clear threat (the timer)."),
            ]),
            ("What I worked on", [
                ("ul", [
                    "Game design of the puzzle loop and the timer rule (if the timer ends before the code is entered, you lose).",
                    "Unity programming of the soap gun and the puzzle interactions.",
                    "UI implementation.",
                ]),
                ("note", "Bubble Trouble was a three-person team effort. This page only lists my part; I don't take credit for my teammates' work."),
            ]),
            ("Challenges and how we solved them", [
                ("problem", "48 hours is not enough for a big level.",
                 "We built a compact factory floor and hid the puzzles behind recognisable doors (black, with a green light), so players always knew where the next puzzle was."),
                ("problem", "Three soap types must be readable at a glance.",
                 "A colour wheel on the gun shows the selected soap, and each soap has a single, distinct effect."),
            ]),
            ("Art direction", [
                ("p", "Blocky low-poly shapes, low-resolution textures and harsh, focused lights. That's cheap to produce in a jam, and it makes the factory feel oppressive."),
            ]),
            ("Result", [
                ("p", "3rd place at the Global Game Jam 2025 Tunisia site. Our post-jam plan: a crafting system, more floors and hostile enemies."),
            ]),
        ],
        "gallery": {"portrait": False, "items": [
            ("bubble-trouble/still-1", "A control-panel puzzle"),
            ("bubble-trouble/still-2", "A circuit board flashing a warning"),
            ("bubble-trouble/still-3", "A contaminated panel coated in residue"),
            ("bubble-trouble/still-4", "The factory floor and its machines"),
            ("bubble-trouble/cover", "Jam cover art"),
        ]},
    },
    {
        "slug": "counts-down",
        "title": "Count's Down",
        "mint": "C",
        "kind": ["GMTK Game Jam 2026", "Solo"],
        "summary": "A roguelike FPS where your gun counts down from nine, and so does everything you kill.",
        "card": "Freeze enemies mid-count with seeds, draft a new chamber rule between waves and survive a boss fight. Code, level design, audio and music by me.",
        "specs": [
            ("Genre", "Roguelike first-person shooter"),
            ("Platform", "PC (Windows)"),
            ("Engine", "Unity 6, URP, C#"),
            ("Tech", "ScriptableObject bullet rules, DOTween, Mixamo animations"),
            ("Event", "GMTK Game Jam 2026, theme “Countdown”"),
            ("Team", "Solo"),
            ("My role", "Programming, gameplay, level design, audio, original music"),
            ("Status", "Jam demo published on itch.io"),
        ],
        "links": [("Play on itch.io", "https://radhmakesgames.itch.io/counts-down")],
        "hero": {"type": "image", "image": "counts-down/shot-1", "alt": "Count's Down: a horde of skeletons charges the player while the revolver shows six shots left"},
        "cover": ("counts-down/shot-4", "Count's Down: the final wave, a boss fight against The Count in a red-lit hall"),
        "sections": [
            ("The game", [
                ("p", "Your revolver's chamber counts from nine down to one and reloads at zero, and the vampires you hunt count down with it. Survive each wave, then pick a new chamber rule before the next one."),
                ("ul", [
                    "<strong>Controls:</strong> WASD to move, mouse to aim, left click to fire. Bunny hopping works.",
                    "<strong>Seeds:</strong> throw them to freeze enemies mid-count, the boss included.",
                    "<strong>Chamber rules:</strong> a draft between waves changes how your bullets behave.",
                ]),
            ]),
            ("The objective", [
                ("p", "Make one original mechanic out of the theme “Countdown” and build a complete run around it, alone, within the jam deadline. It was also my first boss fight."),
            ]),
            ("What I built", [
                ("ul", [
                    "The nine-chamber revolver and its rule-based bullets, with each rule stored as data.",
                    "Wave survival leading into a boss fight with telegraphed indicator attacks, inspired by Megabonk's bullet-hell feel.",
                    "Fast, momentum-based movement with bunny hopping.",
                    "The arena, the audio and the soundtrack, composed during the jam.",
                ]),
            ]),
            ("Challenges and how I solved them", [
                ("problem", "Building the map and getting the overall feel (atmosphere and pacing) right was the hardest part.",
                 "I leaned on a low-framerate animation style, which gave the game much of its character, and spent the time I had on the atmosphere and pacing of a single arena."),
            ]),
            ("What's next", [
                ("p", "Count's Down grew into my end-of-studies project, <strong>Nine To None</strong>: a samurai hunts a vampire who buys people's mastery. Post-jam work so far: more air control, a held slide you can fire backward from, and a reload-dash. When the revolver is empty you slash-dash through enemies to reload it, with a moment of slow motion."),
            ]),
        ],
        "credits": "Asset packs: Low Poly Ultimate Pack, Low Poly Vampire, Trails VFX, VFX Fire Package. Character animations: Mixamo. Tweening: DOTween.",
        "gallery": {"portrait": False, "items": [
            ("counts-down/shot-2", "A skeleton wave in the castle hall"),
            ("counts-down/shot-3", "Between waves: choose a chamber rule (Fire, Silver or Heavy)"),
            ("counts-down/shot-4", "Final wave: The Count"),
            ("counts-down/cover", "Jam cover art"),
        ]},
    },
    {
        "slug": "tomte-town",
        "title": "Tomte Town",
        "mint": "T",
        "kind": ["Green Hackathon 2026", "Team lead, team of 5"],
        "summary": "A cosy city-builder by day and a tower defense by night, for Android, with online co-op.",
        "card": "Swedish house gnomes defend a village on an abandoned Tunisian construction site from living trash, then recycle it into buildings. I led the team and built the core game.",
        "specs": [
            ("Genre", "City-builder × tower defense"),
            ("Platform", "Android (landscape, touch); also runs on PC"),
            ("Engine", "Unity 6.3 LTS, URP, C#"),
            ("Tech", "Netcode for GameObjects, Unity Lobby and Relay, NavMesh, ScriptableObjects, custom shaders"),
            ("Event", "Green Hackathon, Swedish-Tunisian Games and Innovation Days, 20–22 Nov 2026. Theme: “Rien ne se jette, tout s'invente”"),
            ("Duration", "About 2.5 weeks (6–22 Nov 2026)"),
            ("Team", "5 ISAMM students (team Procrastinators)"),
            ("My role", "Team lead, gameplay and systems programmer, integration, music and SFX"),
            ("Result", "Playable Android APK delivered. It didn't place."),
        ],
        "links": [],
        "hero": {"type": "image", "image": "tomte-town/intro-3", "alt": "Tomte Town intro art: gnomes set up their village inside the walls of an abandoned construction site"},
        "cover": ("tomte-town/intro-5", "Tomte Town intro art: at night, living trash attacks the gnomes' village"),
        "sections": [
            ("The game", [
                ("p", "Tomtes, small Swedish house gnomes, set up a village on an abandoned construction site in a Tunisian neighbourhood. Every night, the trash neighbours throw over the wall comes alive and attacks."),
                ("ul", [
                    "<strong>By day:</strong> collect raw trash, carry it to the Plastic Press, Smeltery and Composter, and build anywhere with the recycled materials.",
                    "<strong>By night:</strong> towers defend automatically while you climb the Commander Tower and fire an aimed artillery shot.",
                    "<strong>The loop:</strong> defeat → collect → recycle → build → defend. A level is one week: 7 days and 7 nights.",
                    "<strong>Online co-op</strong> for 1 to 4 players, and an English/French language switch.",
                ]),
            ]),
            ("The objective", [
                ("p", "Answer the theme “nothing is thrown away, everything is reinvented” with a game where recycling is the core mechanic, not a message on top of it. Then ship a playable Android build with five students in about two and a half weeks."),
            ]),
            ("What I built", [
                ("ul", [
                    "<strong>Project architecture:</strong> a data-driven Unity 6 / URP project with ScriptableObject content, an event bus, managers and a debug panel for balancing. About 21,000 lines of C# in 123 scripts, written by the team.",
                    "<strong>Core loop:</strong> the day/night cycle and the tower defense.",
                    "<strong>The one-world redesign:</strong> rooms and doors, the player Commander, free building placement with physics checks, and the night commander mode.",
                    "<strong>Junk-craft UI:</strong> cardboard panels, hanging signs, the animated title screen and a liquid-fill shader for the village's health bottle.",
                    "<strong>Sticker characters:</strong> upright hand-drawn sprites in a 3D world with a stop-motion waddle, plus toon and outline shaders.",
                    "<strong>Integration:</strong> I owned the main scene, merged everyone's branches and made the final design calls.",
                    "<strong>All music and sound effects.</strong>",
                ]),
                ("note", "Teammates' work: one teammate built the online co-op (host-authoritative snapshots over Unity Relay), our game designer owned all balancing numbers and did late UI polish, our 2D artist drew the characters, enemies and icons, and our writer wrote the story and tutorial text."),
            ]),
            ("Challenges and how I solved them", [
                ("problem", "The design changed five times in two and a half weeks, from two separate scenes to one connected world.",
                 "Every balancing number lived in data and systems talked through events, so each redesign moved content around instead of rewriting it."),
                ("problem", "Too many features for the deadline.",
                 "I kept a written cut list. The boss (the Dumpster King), a ×2 speed button and some animations were cut on purpose so the core loop could be finished."),
                ("problem", "Five people working in one Unity scene cause merge conflicts.",
                 "I owned the main scene and integrated the work myself, and scene parts were turned into prefabs so people could work in parallel."),
            ]),
            ("What I learned", [
                ("p", "How to lead: cutting scope on purpose, protecting the build, and keeping design decisions in data so a team can change its mind daily without rewrites."),
            ]),
        ],
        "gallery": {"portrait": False, "items": [
            ("tomte-town/cast", "Drawn by our 2D artist: a villager Tomte and the Tomte Commander, then the living trash: Bag Blob, Can Brute and Rotten Apple"),
            ("tomte-town/intro-1", "Intro: the construction site is abandoned, leaving four walls and no roof"),
            ("tomte-town/intro-2", "Intro: the Tomtes leave their home in Tomte Land"),
            ("tomte-town/intro-4", "Intro: neighbours throw their trash over the walls at night"),
            ("tomte-town/intro-6", "Intro: by day, the Tomtes recycle what's left"),
            ("tomte-town/resources", "Design diagram: raw trash in the world becomes processed resources in the UI"),

        ]},
        "credits": "Intro illustrations, character art and story were made by the team. Free asset packs: BrokenVector LowPolyTreePack, LowpolyTexturesPack, Free Icon Pack.",
    },
    {
        "slug": "petit-conducteur",
        "title": "Petit Conducteur",
        "mint": "P",
        "kind": ["ONSR road-safety game", "School project"],
        "summary": "A 3D driving game that teaches road safety to children aged 5 to 9, run by a utility-AI scenario director.",
        "card": "Made with Tunisia's National Road Safety Observatory (ONSR). A utility-AI director watches how the child drives and picks the next situation: a child crossing, a car running a red light, an ambulance.",
        "specs": [
            ("Genre", "Educational driving game"),
            ("Platform", "Android tablets (landscape, tilt to steer)"),
            ("Engine", "Unity 6, URP, C#"),
            ("Tech", "Behavior Designer (behaviour trees), utility AI, RTLTMPro (Arabic right-to-left text), IL2CPP ARM64"),
            ("Partner", "ONSR, Observatoire National de la Sécurité Routière"),
            ("Duration", "Oct–Nov 2026, in progress"),
            ("Team", "ISAMM school team; every code commit in the repository is mine"),
            ("My role", "Gameplay and AI programming"),
            ("Status", "In development. Working Android test build."),
        ],
        "links": [],
        "head_video": ("petit-conducteur/loop", "Petit Conducteur gameplay",
                       "Gameplay: the seatbelt mini-game, stopping at red lights, then driving into traffic through the Tunisian town.",
                       "ratio-game-wide"),
        "hero": {"type": "none"},
        "cover": ("petit-conducteur/car", "Petit Conducteur: the player's little red car driving through a white and blue Tunisian street"),
        "sections": [
            ("The game", [
                ("p", "Children drive a small car through a low-poly Tunisian town inspired by Sidi Bou Said: traffic lights, STOP signs, pedestrians, speed, keeping right, the seatbelt, the horn and making way for an ambulance."),
                ("ul", [
                    "A tutorial and three missions: drive from a start point to a finish ring, guided by a compass arrow.",
                    "Three hearts per mission. Each mistake costs half a heart, and the hearts left become your stars.",
                    "Four themes with a badge each (Rules, Anticipation, Patience, Empathy), plus a Perfect Driver badge.",
                    "Go and Stop pedals, steering by tilting the tablet, a horn, and a seatbelt mini-game before you can drive.",
                ]),
            ]),
            ("The objective", [
                ("p", "Most players can't read yet, so the interface uses no text: icons, pulsing hints and a 51-line voice-over in Modern Standard Arabic (synthetic voice), with any on-screen text written right to left. The course also required utility AI, and only inside the scenario director's behaviour tree."),
            ]),
            ("The scenario director (utility AI)", [
                ("p", "A Utility Selector at the root of a behaviour tree chooses between seven scenarios: calm driving, speed warning, braking ahead, a child crossing, a pedestrian on a red light, a car running a red light, and an ambulance."),
                ("ul", [
                    "Each scenario's score = <strong>weight × the product of its criteria.</strong>",
                    "Each criterion is a <strong>response curve</strong> (logistic, bell, or a linear 0/1 gate) applied to an input measured from how the child drives: speed, distance to the car ahead, time spent calm, the next crossroads, whether the light ahead is green, and the mission's intensity.",
                    "A running scenario holds a score of 1.01 so nothing interrupts it, and nothing fires below 0.1.",
                    "A three-level <strong>debug overlay</strong> (U key, or three fingers on the tablet) shows behaviour text, live utility graphs read from the tree, and “test this event here” buttons that explain why a scenario can't fire.",
                ]),
            ]),
            ("Designing the first level", [
                ("p", "Level 1 (“Rules”) is a 450 × 450 m town seen from above. The suggested route runs from a start in the south-west to a finish ring in the north-east, past five traffic-light crossroads, STOP signs, pedestrian crossings and a school zone where you slow down."),
                ("ul", [
                    "Five danger zones are placed along the route: a child stepping out between parked cars, a right turn where a child may cross, a crossroads where a car may run the red light, a crossing where a pedestrian walks on red, and a car ahead that brakes if you follow too closely.",
                    "No violent scenes: every danger is a situation to recognise, never a crash to watch.",
                ]),
            ]),
            ("The rest of the town", [
                ("ul", [
                    "Traffic cars, pedestrians and a Vespa rider each run their own behaviour tree. The rider uses two-bone IK and leans into turns.",
                    "Every crossroads has its own traffic-light state machine, including red-light-runner detection.",
                    "A narrator queue that never plays two voice lines at once, and an audio manager with ducking and saved volumes.",
                ]),
            ]),
            ("Challenges and how I solved them", [
                ("problem", "AI that is hard to debug on a tablet in a child's hands.",
                 "The in-game overlay draws each scenario's curves live and can force or explain any event, so I can test a situation exactly where it should happen."),
                ("problem", "Catching real mistakes without punishing correct driving.",
                 "Each crossroads' light state machine does its own red-light detection, behaviour events are ignored once a level ends, and about 90 step-by-step tests are written down so every rule can be checked again on a device."),
            ]),
        ],
        "gallery": {"portrait": False, "items": [
            ("petit-conducteur/level-plan", "Level 1 plan: the suggested route, the five traffic-light crossroads, the school zone and the five danger zones (design board, in French)", "natural"),
            ("petit-conducteur/board-dangers", "The dangers and obstacles in the game: traffic lights, a Tunisian STOP sign, a child between parked cars, a pedestrian crossing, the ambulance and the school zone", "natural"),
            ("petit-conducteur/board-hero", "The little red car: the seatbelt mini-game before driving, and the four controls (go, brake, reverse, horn)", "natural"),
            ("petit-conducteur/board-menus", "The menus: a text-free home screen for the child and Arabic settings for the adult", "natural"),
            ("petit-conducteur/debug-graphs", "Debug overlay: live utility scores for every scenario, drawn in game"),
            ("petit-conducteur/traffic-light", "A red light: the child has to stop with the Stop pedal"),
        ]},
    },
]

# ── Systems section: skills shown through real examples ────────────────────
SYSTEMS = [
    {
        "title": "Utility AI scenario director",
        "text": "Scores seven traffic situations from response curves applied to how a child drives, and picks the next lesson. Includes a live debug overlay that explains every decision.",
        "project": "petit-conducteur",
        "image": ("petit-conducteur/debug-graphs", "In-game debug overlay with live utility graphs"),
    },
    {
        "title": "Data-driven tower defense",
        "text": "Three turret archetypes × six upgrade tiers, with every stat in ScriptableObjects. Tuned on device, without touching code, and kept smooth on Android with object pooling.",
        "project": "neon-ghost-protocol",
        "image": ("neon-ghost-protocol/shot-3", "Upgrade panel with turret stats"),
    },
    {
        "title": "A day/night loop in one connected world",
        "text": "Rooms and doors, free building placement with physics checks, and a night commander mode. It held together through five redesigns because content lived in data and systems talked through events.",
        "project": "tomte-town",
        "diagram": {
            "day": ["Collect", "Recycle", "Build"],
            "night": ["Defend", "Defeat"],
            "note": "Defeated trash drops tomorrow's materials",
            "label": "Tomte Town's core loop. By day: collect trash, recycle it, build. By night: defend the village and defeat the living trash, which drops the next day's materials.",
        },
    },
    {
        "title": "First-person feel and rule-based weapons",
        "text": "A nine-chamber revolver whose bullets follow rules you draft between waves, plus momentum movement with bunny hopping. Made solo, music included.",
        "project": "counts-down",
        "image": ("counts-down/shot-3", "Choosing a chamber rule between waves"),
    },
]

TOOLS = ["Unity", "C#", "Blender", "Photoshop", "FL Studio", "FMOD", "Git & GitHub", "Android builds"]

# ── Jam history (newest first) ─────────────────────────────────────────────
JAMS = [
    ("2026", "Green Hackathon (Swedish-Tunisian)", "Tomte Town", "tomte-town", "Team lead"),
    ("2026", "GMTK Game Jam", "Count's Down", "counts-down", "Solo"),
    ("2026", "Game Jam Plus", "Amiss", None, "Team"),
    ("2026", "Global Game Jam, Tunisia site", "Wear", None, "2nd place"),
    ("2025", "SICCA Game Jam", "Remains of a Legend", None, "Finished"),
    ("2025", "Global Game Jam, Tunisia site", "Bubble Trouble", "bubble-trouble", "3rd place"),
]

WEAR = {
    "image": ("wear/cover", "Wear title card: three masks above the word WEAR"),
    "text": "Wear is a Global Game Jam 2026 entry built around the theme “Mask”. It placed 2nd at the Tunisia site. I worked on game design, Unity programming and gameplay implementation in a small jam team.",
}

# ── More projects (short entries, expandable on the homepage) ──────────────
ARCHIVE = [
    {
        "title": "Amiss",
        "meta": ["Game Jam Plus 2026", "2.5D horror visual novel", "Team"],
        "text": "A sleepover at an old friend's house turns into a night chase through the house. I co-programmed it (43 of the project's 100 commits).",
        "points": [
            "Voxel and low-poly rooms with billboarded pixel-art sprites in five directions.",
            "Dialogue with portraits, typewriter text, voice blips, choices and full-screen cutscene pictures.",
            "A chaser AI that follows the player through doors, room by room, using the rooms as a graph.",
            "Built with Unity 6.3, URP, Cinemachine 3 and AI Navigation.",
        ],
    },
    {
        "title": "VR Hangout",
        "meta": ["Class project", "2026", "Multiplayer VR"],
        "text": "A multiplayer VR social space with crossplay, account login, an in-world web browser and hats-and-glasses avatar customisation. It's where I learned Unity multiplayer: keeping players and their customisation in sync.",
        "points": [],
    },
    {
        "title": "Street Dash",
        "meta": ["Freelance", "2026", "Lane runner", "Solo"],
        "text": "My first paid job: a lane runner through a low-poly city, with sound effects and level-to-level progression, written to a brief that only allowed beginner-level Unity code.",
        "points": [],
    },
    {
        "title": "Renomals",
        "meta": ["Class project", "VR"],
        "text": "A VR game where you renovate a house for animal clients and unlock furniture as they come to trust you. It was designed as a low-pressure space for autistic players to practise social interaction.",
        "points": [],
        "images": [("renomals/shot-1", "Renomals in VR: an animal client in an apron talks to the player"),
                   ("renomals/shot-2", "Renomals: the player's VR hands in front of a client")],
    },
    {
        "title": "Mindfield",
        "meta": ["Class project", "SDG 3 (mental health)", "Narrative"],
        "text": "Explore a surreal version of your own mind, collect memory fragments and sneak past enemies that stand for intrusive thoughts. The level itself tells the story, without exposition.",
        "points": [],
    },
    {
        "title": "Remains of a Legend",
        "meta": ["SICCA Game Jam 2025", "Story prototype"],
        "text": "A low-poly story prototype where the environment hints at a much older history.",
        "points": [],
    },
    {
        "title": "Escape The Rooms",
        "meta": ["Personal", "Procedural horror"],
        "text": "A backrooms-style game where rooms and corridors are generated at runtime from modular pieces, with rules that prevent dead ends and unreachable areas.",
        "points": [],
    },
    {
        "title": "Shadow Caster",
        "meta": ["Personal", "Endless runner"],
        "text": "A dino-runner with its own twist on the formula, made to practise tight, responsive controls.",
        "points": [],
    },
    {
        "title": "2D Roguelike Dungeon Generator",
        "meta": ["Personal", "Tool"],
        "text": "Generates connected rooms and corridors and guarantees every layout can be fully explored.",
        "points": [],
    },
    {
        "title": "2D Assetless Platformer",
        "meta": ["Personal", "Mechanics prototype"],
        "text": "A wall-dash and a time rewind working together, with the state handling needed when you rewind through a dash.",
        "points": [],
    },
    {
        "title": "Space Invaders recreation",
        "meta": ["Personal", "Learning project"],
        "text": "The classic formula rebuilt to practise object pooling and input handling.",
        "points": [],
    },
    {
        "title": "Mobile Quiz Game",
        "meta": ["Personal", "Prototype"],
        "text": "A data-driven question system and mobile UI flow. I later reused its UI patterns in NEON://GHOST_PROTOCOL.",
        "points": [],
    },
]

ABOUT = [
    "I'm Radhi Reychico, a Unity game developer from Tunisia, and I've been building games, prototypes and jam entries for more than six years.",
    "I care most about gameplay systems and game design: the rules, the feel and the numbers behind them. Jams taught me to prototype fast and cut scope on purpose. On Tomte Town I led a team of five and kept every balancing number in data, so the design could change daily without rewrites.",
    "I'm studying game development at ISAMM. I make the music and sound for my own games, and next I want to join a professional team as a gameplay programmer or game designer.",
]
FACTS = [("Based in", "Tunisia"), ("Studying", "Game development, ISAMM"), ("Unity", "6+ years"), ("Open to", "Gameplay programming and game design roles, jam teams, small Unity freelance work")]
