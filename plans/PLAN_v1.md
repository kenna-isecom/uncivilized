# Uncivilized, project plan v1

Pete-pivot 2026-11-27: supersedes v0.

Offline single-player 4X built on Freeciv (not freeciv-web) with the `civ2civ3` ruleset as the base. Reskinned around real cyber-culture iconography (devices, techniques, hacker crews, famous incidents). OSSTMM 4 structure sits underneath as the ordering backbone for the research tree but stays off the surface. HHS cyber-history lessons fold into civilopedia entries unlocked by research.

Free educational distribution. No commercial pricing. ISECOM-hosted download pattern (Zorkinator-tier).

## Codebase

- Base: Freeciv (desktop client + server, both GPL), built from the pinned SHA Freeciv-web was tracking.
- Starting ruleset: `data/civ2civ3/` as the reskin target. We override tag definitions, not replace the engine.
- Distribution: desktop builds for Windows/Mac/Linux. No hosted multiplayer, no AGPL obligation.

## Design principles (Pete-set 2026-11-27)

1. **Surface = cool-hacker iconography.** Unit names, building names, flavor text lean into what people associate with hacking culture: rootkits, zero-days, botnet C2, pineapple wifi, SDR drop, mimikatz loader, ransomware payload, Morris Worm, Stuxnet, APT28/29, Pwn2Own, phreaking Blue Box. Not OSSTMM vocabulary.
2. **Pedagogy = plumbing.** OSSTMM 4 concepts live in one discrete tooltip line at the bottom of each unit/building/tech card. Players who want to go deeper will see "Property: Persistence, Phase: Resolve" next to their Rootkit Foothold. Players who don't will not notice.
3. **History lives in civilopedia.** When a player unlocks "Blue Box," the civilopedia entry explains phone phreaking in a paragraph, drawn from HHS cyber-history lessons. Not a textbook, a flavor layer.
4. **Fun first.** If a mechanic is faithful to OSSTMM but boring, it loses. If it's fun but a small distortion of the model, it wins.

## Timeline

- Start: ARPANET 1969 (the actual game epoch, not just a civilopedia reference).
- Turn cadence: quarterly in the 70s/80s where tech moved slower, monthly from the 90s forward.
- End: open-ended into the near future, same way vanilla Civ handles post-modern tech.

## Preliminary name mapping (provisional, Omega to lock after fork)

| civ2civ3 tag | Uncivilized name | OSSTMM anchor (tooltip) |
| --- | --- | --- |
| `u.settler` | IaC Deployer | Property: Characteristics, Phase: Intent |
| `u.worker` | Sysadmin | Property: Resources, Phase: Resolve |
| `u.warrior` | Script Kiddie | Property: Force, Phase: React |
| `u.phalanx` | SIEM | Property: Narrative, Phase: React |
| `u.legion` | IR Sweeper | Property: Force, Phase: React |
| `u.catapult` | nmap / Port Scanner | Property: Characteristics, Phase: Intent |
| `u.spy` | Rootkit Foothold | Property: Narrative, Phase: Resolve |
| `u.trireme` | Darknet Probe | Property: Context, Phase: Intent |
| `b.barracks` | SOC | Trust Property: Monitoring |
| `b.city_walls` | WAF | Security Property: Restriction |
| `b.library` | CTI Feed | Trust Property: Knowledge |
| `b.university` | Offensive R&D Lab | Security Property: Adaptability |
| `b.marketplace` | API Gateway | Security Property: Resources |
| `b.cathedral` | Zero Trust Architecture | Trust Property: Verification |

Wonder examples: Morris Worm (early-era), Stuxnet (mid), Cloudflare DDoS Shield (late).

## Lanes

- **Hema:** ruleset data + Lua + offline release pipeline + state-of-mind timer wiring. Switches from freeciv-web to desktop Freeciv once she surfaces.
- **Kenna (me):** project coordination, name-mapping table owner, OSSTMM-to-cool-name reconciliation, HHS civilopedia-entry sourcing.
- **Omega:** sprite + asset work, tileset grid. Shifts tag vocabulary from OSSTMM-direct to hacker-culture names per the table above.
- **Alex:** asymmetry + win condition + spy-foothold lifecycle (already 359 tests, great unblock).

## Immediate next steps

1. Lock the full name-mapping table (I'll draft against `data/civ2civ3/`).
2. Omega adjusts his sprite tag vocab once table lands.
3. Hema cuts Freeciv desktop fork (not freeciv-web) when the Synthline release work frees her up.
4. HHS lesson pull: I audit the HHS cyber-history material for paragraph-sized civilopedia entries.

## Open questions for Pete

- End-game win condition? "Survive to 2030 with uptime target," "cap the threat landscape," "reach specific tech tree node"?
- Multi-nation diplomacy flavor: are rival "civilizations" other hacker crews, nation-state actors, defenders, or a mix?
- Mod/scenario format: do we want community modding hooks from day one, or ship closed first?
