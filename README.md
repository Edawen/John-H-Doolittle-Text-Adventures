# John H. Doolittle Text Adventures

Nine interactive stories, one collection. Follow a title for player instructions or use its release link to download the **Windows x64 ZIP**. Verify it, choose **Extract All** and open the EXE. The game runs offline without Python.

Each story began as a Turbo BASIC program by John H. Doolittle. These editions build on the supplied Python adaptations. Edward Teach Computing maintains the console packages, per-user save handling, build process and tests.

## Master game index

| Game and player guide | Story | Original author | Version | Language | Platform | Downloads | Qualification |
|---|---|---|---|---|---|---|---|
| [Boardwalk](games/boardwalk/README.md) | A poetry prize sends a surfer to the boardwalk for a day of rides and unexpected obstacles. | John H. Doolittle | v1.0.4 | Python 3.12+ | Windows x64 | [Source](games/boardwalk/src/boardwalk.py) · [Release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/boardwalk-v1.0.4) | Automated pass · clean PC pending |
| [Cave of the Troll](games/cave-of-the-troll/README.md) | A free carnival attraction turns out to have a rather demanding gatekeeper. | John H. Doolittle | v1.0.1 | Python 3.12+ | Windows x64 | [Source](games/cave-of-the-troll/src/cave_of_the_troll.py) · [Release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/cave-of-the-troll-v1.0.1) | Automated pass · clean PC pending |
| [Cursed Castle](games/cursed-castle/README.md) | A chilly Scottish castle hides a mystery behind its abandoned rooms. | John H. Doolittle | v1.0.1 | Python 3.12+ | Windows x64 | [Source](games/cursed-castle/src/cursed_castle.py) · [Release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/cursed-castle-v1.0.1) | Automated pass · clean PC pending |
| [Farmtown](games/farmtown/README.md) | Explore a farming community where even a trip down the highway can be an adventure. | John H. Doolittle | v1.0.1 | Python 3.12+ | Windows x64 | [Source](games/farmtown/src/farmtown.py) · [Release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/farmtown-v1.0.1) | Automated pass · clean PC pending |
| [Hangtown](games/hangtown/README.md) | A Gold Rush town brings together curious characters, wildlife and hidden treasures. | John H. Doolittle | v1.0.1 | Python 3.12+ | Windows x64 | [Source](games/hangtown/src/hangtown.py) · [Release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/hangtown-v1.0.1) | Automated pass · clean PC pending |
| [Midnight Emergency](games/midnight-emergency/README.md) | An unsettling dream sends a babysitter searching a quiet townhouse at night. | John H. Doolittle | v1.0.1 | Python 3.12+ | Windows x64 | [Source](games/midnight-emergency/src/midnight_emergency.py) · [Release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/midnight-emergency-v1.0.1) | Automated pass · clean PC pending |
| [Pirate Island](games/pirate-island/README.md) | Explore an island of secret codes, maritime hazards and watchful pirates. | John H. Doolittle | v1.0.1 | Python 3.12+ | Windows x64 | [Source](games/pirate-island/src/pirate_island.py) · [Release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/pirate-island-v1.0.1) | Automated pass · clean PC pending |
| [Toyland](games/toyland/README.md) | Memory and language play unexpected roles in a factory staffed by androids. | John H. Doolittle | v1.0.1 | Python 3.12+ | Windows x64 | [Source](games/toyland/src/toyland.py) · [Release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/toyland-v1.0.1) | Automated pass · clean PC pending |
| [Uptown](games/uptown/README.md) | Partner with Andrea to investigate three cases while a police inspector is out of action. | John H. Doolittle | v1.0.1 | Python 3.12+ | Windows x64 | [Source](games/uptown/src/uptown.py) · [Release](https://github.com/Edawen/John-H-Doolittle-Text-Adventures/releases/tag/uptown-v1.0.1) | Automated pass · clean PC pending |

## About the Author and His Research

John H. Doolittle, Ph.D., is Professor Emeritus of Psychology at California State University, Sacramento. His research examines how riddles and interactive computer games can encourage cognitive flexibility, creative reasoning and problem-solving.

In interactive fiction, a player can form a hypothesis, try a command and use the response to reconsider an assumption. A puzzle can reward seeing an ordinary object in a new way. Describing why a second approach worked gives learners a way to reflect on their reasoning.

Doolittle, J. H. (1995). Using Riddles and Interactive Computer Games to Teach Problem-Solving Skills. *Teaching of Psychology, 22*(1), 33–36.

- [Read the full article at Sacramento State University](https://www.csus.edu/faculty/d/doolittl/publications.html)
- [Original journal publication (DOI)](https://doi.org/10.1207/s15328023top2201_10)

## Playing and developing

- [Install and verify a game](INSTALL.md) · [Windows build guide](docs/BUILD.md) · [Tests and limits](docs/TESTING.md)
- [Release history](CHANGELOG.md) · [Handoff](HANDOFF.md) · [Open work](TODO.md) · [Resume development](RESUME_DEVELOPMENT.md)
- [Architecture](docs/ARCHITECTURE.md) · [Maintenance scope](docs/STANDARDS.md) · [Qualification evidence](docs/QUALIFICATION.md)

With GNU Make and Python 3.12+ on Windows x64, start in the collection root.

```powershell
make setup
make check
make run GAME=boardwalk
make release GAME=cave-of-the-troll
```

Use `make help` for game names. Each directory under `games/` also works independently. Walkthroughs under each game's `docs/walkthroughs/` and regression fixtures contain spoilers.

## Rights and release status

This is a private collection of unsigned prereleases. The automated checks used Windows 11 x64. No clean Windows machine without Python was available for independent confirmation. [Rights and attribution](NOTICE.md) remain specific to the supplied materials. No public redistribution license has been established.
