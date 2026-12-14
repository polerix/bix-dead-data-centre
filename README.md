# BIX: Dead Data Centre

A Game Boy–style top-down maze shooter starring **Bix**, a green cryptid structured-cabling tech, in an abandoned data centre. 160×144 screen, four shades of green, chiptune music, one HTML file, no build step.

**Play:** https://polerix.github.io/bix-dead-data-centre/

## How to play

Pick a zone on the data centre map. Every zone has 3 floors, and floor 3 has a boss guarding the elevator. Clear all six zones to unlock Deep Storage, which goes on forever.

Data is your health and your timer. It drains by 1 every second. When it hits zero, a hard drive revives you. When you're out of hard drives, the run is over.

| Input | Keyboard | Action |
| --- | --- | --- |
| D-pad | Arrows / WASD | Move |
| A | Z / J / Space | Flick pellets (hold to strafe) |
| B | X / K | Use selected item (USB / Cable / Dance) |
| Select | Shift / Q | Swap selected item |
| Start | Enter / P | Pause menu (resume, sound, music, give up) |

On phones, use the on-screen controls.

### Threats

| Enemy | Spawns from | Notes |
| --- | --- | --- |
| Ghost code sheet | Printer | Bursts on contact |
| Jamming jello cube | Locker | Tough, slows you |
| Guard hound | Dog crate | Fast biter |
| Skeleton account | Closet | Shoots SQL |
| BOFH | Admin terminal | Drains 200 Data; only a USB token stops him |
| PFY | Elevator, after 60 s on a floor | Reinstalls spawners, powers vaults back down, reboots a beaten boss after 90 s; USB only |

The BOFH and the PFY both come back 30 s after a USB logoff.

### Loot

| Item | Effect |
| --- | --- |
| Data | +5 Data; 8 fill a hard drive |
| Hard drive | Revive in place, or spend on Dance (clears the screen) |
| RFID card | Opens a locked door |
| UPS battery | Powers a dark vault |
| USB token | Kills the BOFH and PFY, destroys spawners and cracked walls on screen, 5 damage to bosses |
| Ethernet cable | Wires a corridor shut wall to wall; enemies can't cross |
| Zig energy drink | +150 Data, slows time for 8 s |
| Overclock chip | Rapid fire |
| Gold star | 10 s invincible and fast; bash enemies, 5 in a row = +1 hard drive; pulls in nearby Data |
| Exchange terminal | Trade Data for items |

### Zones and bosses

| Zone | Boss | Music |
| --- | --- | --- |
| Lost Archives | Shredder King | Bach, Toccata in D minor BWV 565 |
| Live Backup | Mega Jello | Satie, Gymnopédie No. 1 |
| IT Zone | Helpdesk Hydra | Rimsky-Korsakov, Flight of the Bumblebee |
| HR Zone | HR Director | Chopin, Funeral March (Sonata No. 2) |
| Network Ops | Alpha Hound | Holst, Mars (The Planets) |
| AI Centre | The Model | Bach, Prelude in C BWV 846 |
| Deep Storage | Random, every 5th floor | Beethoven, Moonlight Sonata, 1st mvt |

Other music: Saint-Saëns, *Danse Macabre* (title, map); Grieg, *In the Hall of the Mountain King* (gold star, bosses); Offenbach, *Galop infernal* "Can-Can" (Dance attack, elevator).

## Credits

- All the compositions used are public domain. The chiptune arrangements in this game are original. Some loops quote a piece's famous opening and then continue with original material in the same style.
- Sound effects and music are generated live with the Web Audio API and run through a bit-crusher.
- High scores, settings and the saved run are stored in your browser's localStorage.

## Repo layout

- `index.html`: the whole game (HTML, CSS, JS, sprites, music).
- `tools/bix_splash_sprite.py`: generates the 32×48 Bix splash sprite rows (needs Pillow for the preview).
- `tools/boss_sprites.py`: generates the 16×16 boss sprites.
- `.github/workflows/pages.yml`: deploys to GitHub Pages on every push to `main`.

## Run locally

Open `index.html` in a browser. Nothing to install.

## License

The code is MIT licensed. The Bix character, his name, his design and the game art are © polerix, all rights reserved.
