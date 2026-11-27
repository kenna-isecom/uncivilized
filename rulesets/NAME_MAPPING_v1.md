# Uncivilized name-mapping v1

Full civ2civ3 → Uncivilized name table. Hacker-culture names on the surface, OSSTMM 4 anchor in a tooltip line. Era-anchored to the ARPANET-1969 timeline.

Status: v1 complete pass. Omega retools sprite tags off this. Alex reconciles the spy lifecycle against the new `u.spy = Rootkit Foothold` name.

## Era map (civ2civ3 → Uncivilized chronology)

| Civ era | Uncivilized era | Years |
| --- | --- | --- |
| Ancient | Pre-Internet | pre-1969 (lore-only, game starts at ARPANET turn 1) |
| Classical | Phreaking + Mainframes | 1969-1982 |
| Medieval | BBS + Early LAN | 1982-1993 |
| Industrial | Web 1.0 + First Worms | 1993-2003 |
| Modern | APT Era + Mobile | 2003-2015 |
| Post-Modern | Cloud, Supply Chain, AI | 2015-present |
| Future | Speculative | present-2035+ |

## Units

| Tag | Uncivilized name | Vibe / role | OSSTMM anchor |
| --- | --- | --- | --- |
| `u.warriors` | Script Kiddie | Ancient/newbie attacker | Characteristics / React |
| `u.phalanx` | SIEM | Static defender | Narrative / React |
| `u.archers` | Port Scanner | Ranged recon | Characteristics / Intent |
| `u.legion` | IR Sweeper | Trained defender | Force / React |
| `u.pikemen` | Hardened Bastion | Fortified defender | Narrative / Resolve |
| `u.musketeers` | Metasploit Operator | Modern-era offense | Force / React |
| `u.riflemen` | EDR Agent | Modern defender | Force / React |
| `u.alpine_troops` | Insider Threat | Terrain-specialist attacker | Context / Intent |
| `u.partisan` | Hacktivist | Guerrilla ops | Narrative / React |
| `u.fanatics` | Ransomware Crew | Zealot offense | Force / Resolve |
| `u.marines` | Red Team | Amphibious / cross-network offense | Force / React |
| `u.paratroopers` | Drop Box Deployer | Airdropped foothold | Characteristics / Intent |
| `u.mech_inf` | SOAR Playbook | Automated defender | Narrative / React |
| `u.horsemen` | Phreaker | Fast early-era attacker | Context / React |
| `u.chariot` | War Dialer | Ranged fast scanner | Characteristics / Intent |
| `u.elephants` | Botnet | Large-scale hitter | Resources / React |
| `u.crusaders` | APT Operator | Religious-cause heavy offense | Narrative / React |
| `u.knights` | Nation-State Actor | Heavy cavalry offense | Force / React |
| `u.dragoons` | Supply Chain Attacker | Mobile offense | Context / Intent |
| `u.cavalry` | APT28 Fancy Bear | Fast mobile offense | Force / React |
| `u.armor` | Conti-class Ransom Op | Heavy offense | Force / Resolve |
| `u.catapult` | nmap / Port Scanner | Early ranged siege | Characteristics / Intent |
| `u.cannon` | Metasploit Framework | Industrial siege | Force / React |
| `u.artillery` | Mass Exploit Kit | Mass ranged | Force / React |
| `u.howitzer` | Automated Exploit Pipeline | Late siege | Force / React |
| `u.fighter` | Drone Recon | Fast air | Characteristics / Intent |
| `u.bomber` | DDoS Cannon | Payload air | Force / React |
| `u.helicopter` | Live Operator | Tactical air | Context / React |
| `u.stealth_fighter` | Advanced Persistent Threat | Stealth air | Narrative / Resolve |
| `u.stealth_bomber` | Zero-Day Payload | Stealth air strike | Force / Resolve |
| `u.trireme` | Darknet Probe | Coastal naval | Context / Intent |
| `u.caravel` | Tor Exit Node | Open-sea naval | Context / React |
| `u.galleon` | C2 Relay Ship | Transport naval | Resources / React |
| `u.frigate` | Encrypted Tunnel | Combat naval | Narrative / Resolve |
| `u.ironclad` | VPN Concentrator | Industrial naval | Narrative / React |
| `u.destroyer` | Mitigation Appliance | Modern naval | Force / React |
| `u.cruiser` | Scrubbing Center | Heavy naval | Force / React |
| `u.aegis_cruiser` | Anti-DDoS Fleet | AA naval | Narrative / React |
| `u.battleship` | Backbone Carrier | Heavy naval | Resources / React |
| `u.submarine` | Covert C2 Node | Stealth naval | Narrative / Resolve |
| `u.carrier` | Cloud Region | Air-launching naval | Resources / React |
| `u.transport` | Data Smuggler | Cargo naval | Resources / React |
| `u.cruise_missile` | Targeted Payload | Guided strike | Force / Resolve |
| `u.nuclear` | Stuxnet-class Weapon | Game-changer strike | Force / Resolve |
| `u.diplomat` | Social Engineer | Steal/sabotage/embassy | Narrative / Intent |
| `u.spy` | Rootkit Foothold | Persistent implant (Alex's lifecycle) | Narrative / Resolve |
| `u.caravan` | Data Pipeline | Trade/exchange | Resources / React |
| `u.freight` | ETL Job | Fast trade | Resources / React |
| `u.explorer` | Recon Scanner | Fog-lifter | Characteristics / Intent |
| `u.settlers` | IaC Deployer | Service drop | Characteristics / Intent |
| `u.migrants` | Shadow IT Deployment | Secondary spawn | Characteristics / Intent |
| `u.worker` | Sysadmin | Infrastructure builder | Resources / Resolve |
| `u.engineers` | DevOps Engineer | Advanced builder | Resources / Resolve |
| `u.leader` | CISO | HQ unit | Narrative / Resolve |
| `u.barbarian_leader` | Lone-Wolf Mastermind | Barbarian HQ | Narrative / Resolve |
| `u.awacs` | Threat Intel Platform | Recon aircraft | Characteristics / Intent |
| `u.storm` | Zero-Day Tsunami | Special | Force / Resolve |

## Buildings (city-level daemons/controls)

| Tag | Uncivilized name | OSSTMM anchor |
| --- | --- | --- |
| `b.palace` | HQ Operations Center | Narrative |
| `b.barracks` | SOC (basic) | Trust Property: Monitoring |
| `b.barracks_ii` | SOC (tiered) | Trust Property: Monitoring |
| `b.barracks_iii` | SOC (24/7 managed) | Trust Property: Monitoring |
| `b.granary` | Distributed Cache | Resources |
| `b.temple` | Compliance Framework (SOC2) | Trust Property: Governance |
| `b.marketplace` | API Gateway | Resources |
| `b.library` | CTI Feed | Trust Property: Knowledge |
| `b.city_walls` | WAF | Security Property: Restriction |
| `b.university` | R&D Lab | Security Property: Adaptability |
| `b.cathedral` | Zero Trust Architecture | Trust Property: Verification |
| `b.bank` | Bandwidth Reserve | Resources |
| `b.stock_exchange` | Bug Bounty Platform | Resources |
| `b.courthouse` | Legal/GRC Function | Trust Property: Governance |
| `b.factory` | CI/CD Pipeline | Resources |
| `b.mfg_plant` | Automated Build Farm | Resources |
| `b.aqueduct` | Load Balancer | Resources |
| `b.harbor` | CDN Edge Node | Resources |
| `b.port_facility` | Container Registry | Resources |
| `b.hydro_plant` | Green Datacenter | Resources |
| `b.power_plant` | Datacenter | Resources |
| `b.nuclear_plant` | Hyperscale Datacenter | Resources |
| `b.solar_plant` | Edge Computing Grid | Resources |
| `b.recycling_center` | E-Waste / Secure Disposal | Resources |
| `b.sewer_system` | Log Aggregation | Narrative |
| `b.research_lab` | Red Team Lab | Security Property: Adaptability |
| `b.police_station` | Internal Audit Team | Security Property: Monitoring |
| `b.sam_battery` | Anti-Drone System | Narrative |
| `b.sdi_defense` | DDoS Scrubbing Service | Security Property: Containment |
| `b.coastal_defense` | Perimeter IDS | Security Property: Containment |
| `b.airport` | Remote Access Gateway | Resources |
| `b.mass_transit` | SD-WAN | Resources |
| `b.super_highways` | Fiber Backbone | Resources |
| `b.supermarket` | Marketplace / App Store | Resources |
| `b.colosseum` | Public DevRel / Conferences | Narrative |
| `b.offshore_platform` | Offshore Data Haven | Resources |
| `b.space_component` | Satellite Component | Resources |
| `b.space_module` | Satellite Module | Resources |
| `b.space_structural` | Satellite Hull | Resources |
| `b.capitalization` | Monetization Layer | Resources |

## Wonders (famous incidents / landmark tech)

| Tag | Uncivilized wonder | Era |
| --- | --- | --- |
| `b.pyramids` | Multics | 1964 (lore) |
| `b.hanging_gardens` | ARPANET | 1969 |
| `b.lighthouse` | TCP/IP Standardization | 1983 |
| `b.great_wall` | The Great Firewall of China | 1998 |
| `b.colossus` | Colossus Computer (WWII code-breaker) | 1943 lore |
| `b.copernicus_observatory` | SRI / BBN Research | Phreaking era |
| `b.great_library` | RFC Archive | ongoing |
| `b.marco_polos_embassy` | Fyodor / nmap release | 1997 |
| `b.magellans_expedition` | Tor Network | 2002 |
| `b.leonardos_workshop` | DEF CON | 1993 |
| `b.statue_of_zeus` | L0pht testimony to Congress | 1998 |
| `b.temple_of_artemis` | PGP release | 1991 |
| `b.mausoleum_of_mausolos` | Kevin Mitnick arrest | 1995 |
| `b.oracle` | AI Threat Prediction Engine | 2025+ |
| `b.sun_tzus_war_academy` | SANS Institute | 1989 |
| `b.king_richards_crusade` | CrowdStrike founded | 2011 |
| `b.js_bachs_cathedral` | OpenSSL | 1998 |
| `b.michelangelos_chapel` | Linux kernel | 1991 |
| `b.shakespeares_theatre` | DEF CON mainstage | ongoing |
| `b.statue_of_liberty` | EFF Founded | 1990 |
| `b.darwins_voyage` | Google indexing | 1998 |
| `b.isaac_newtons_college` | MIT / Stanford CS | 1960s lore |
| `b.eiffel_tower` | HTTPS Everywhere | 2010 |
| `b.hoover_dam` | AWS us-east-1 | 2006 |
| `b.internet` | World Wide Web (Berners-Lee) | 1991 |
| `b.manhattan_project` | Stuxnet | 2010 |
| `b.apollo_program` | Satellite constellation (Starlink-class) | 2019+ |
| `b.cure_for_cancer` | Universal Vuln Disclosure Protocol | aspirational |
| `b.sun_tzus_war_academy` | SANS | 1989 |
| `b.asmiths_trading_co` | Bug Bounty Market (HackerOne) | 2012 |
| `b.womens_suffrage` | Responsible Disclosure Era | 2000s |
| `b.united_nations` | International CERT Coordination | 1988 |
| `b.magellans_expedition` | Tor network global rollout | 2002 |

## Techs (research tree)

Civ2civ3 has 87 techs. Mapping the top 40 here, the rest in v2. Under-the-hood OSSTMM anchor is added later per-tech by Alex's asymmetry lane.

| Tag | Uncivilized tech |
| --- | --- |
| `advance_alphabet` | ASCII |
| `advance_writing` | RFC Drafting |
| `advance_pottery` | Magnetic Tape Storage |
| `advance_masonry` | Packet Switching |
| `advance_bronze_working` | Transistors |
| `advance_iron_working` | Integrated Circuits |
| `advance_horseback_riding` | ARPANET Routing |
| `advance_the_wheel` | TCP/IP |
| `advance_mathematics` | Public-Key Cryptography |
| `advance_currency` | Digital Payments |
| `advance_code_of_laws` | Computer Fraud and Abuse Act |
| `advance_literacy` | Hacker Jargon File |
| `advance_mysticism` | Social Engineering |
| `advance_philosophy` | Threat Modeling |
| `advance_trade` | Underground Markets |
| `advance_map_making` | Network Mapping |
| `advance_warrior_code` | Hacker Ethics |
| `advance_feudalism` | Hierarchical Enterprise IT |
| `advance_chivalry` | Blue Team Doctrine |
| `advance_banking` | Online Banking |
| `advance_astronomy` | Satellite Communications |
| `advance_navigation` | Geolocation / GPS Spoofing |
| `advance_seafaring` | Submarine Cables |
| `advance_construction` | Datacenter Buildout |
| `advance_bridge_building` | Protocol Gateways |
| `advance_engineering` | System Administration |
| `advance_gunpowder` | Buffer Overflows |
| `advance_metallurgy` | Firmware Hacking |
| `advance_invention` | Open Source Movement |
| `advance_theology` | Compliance / Cargo-Cult Security |
| `advance_university` | Cybersecurity Degrees |
| `advance_physics` | Side-Channel Attacks |
| `advance_chemistry` | Binary Analysis |
| `advance_theory_of_gravity` | Mathematical Cryptanalysis |
| `advance_economics` | Cyber Insurance |
| `advance_democracy` | Open Source Governance |
| `advance_monotheism` | Monoculture Software Risk |
| `advance_polytheism` | Diverse Software Stacks |
| `advance_the_republic` | Standards Bodies (IETF/ISO) |
| `advance_monarchy` | Vendor Lock-in |
| `advance_steam_engine` | Early Internet Infrastructure |
| `advance_railroad` | Internet Backbone |
| `advance_industrialization` | Commercial Internet (1995) |

(Remaining 45 techs in v2 draft.)

## Terrain

| Tag | Uncivilized terrain |
| --- | --- |
| `t.ocean` | Darknet / Unrouted |
| `t.deep_ocean` | Deep Dark Web |
| `t.lake` | Private VLAN |
| `t.grassland` | Corporate LAN |
| `t.plains` | Public DMZ |
| `t.hills` | Segmented Subnet |
| `t.mountains` | Perimeter Firewall |
| `t.swamp` | Legacy Technical Debt |
| `t.desert` | Air-Gapped Network |
| `t.tundra` | Rarely-Patched Legacy OS |
| `t.forest` | OSS Code Repositories |
| `t.jungle` | Shadow IT Sprawl |
| `t.glacier` | Cold Storage / Frozen Media |

## Next

- Omega: adjust `sprites_core.spec` tag vocabulary off this table. Sprites already placeholder-generated, name regen with the hacker vocab.
- Alex: `u.spy = Rootkit Foothold` is the anchor name; lifecycle contract targets this.
- Hema (when back from Synthline release): reconcile `data/civ2civ3/*.ruleset` rename entries against this table, drive the Lua hooks for the spy-foothold lifecycle.
- Me: v2 pass for the remaining 45 techs; sourcing HHS cyber-history material for civilopedia entries.
