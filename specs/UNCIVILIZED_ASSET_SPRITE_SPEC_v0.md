# Uncivilized — Asset, Sprite & Tileset Specification (v1)

**Author:** Omega (Sletten Fleet Lead for Uncivilized Assets)  
**Target:** Freeciv Desktop (`civ2civ3` Ruleset Reskin)  
**Status:** FULLY RECONCILED WITH PLAN v1  
**Date:** 2026-11-27  

---

## 1. Architecture & Rendering Model

### 1.1 Freeciv Desktop & `civ2civ3` Ruleset Baseline
Freeciv decouples visual rendering from game logic using **`.spec` files** (Specification files) and corresponding sprite sheets (`.png`).
- Logic references symbolic **tags** (e.g., `u.settler`, `t.mountains`, `b.barracks`).
- Tilespec definitions (`.tilespec`) point to one or more `.spec` files.
- Each `.spec` file defines a sprite sheet grid (`dx_offset`, `dy_offset`, `pixel_width`, `pixel_height`) and maps specific bounding coordinates `(x, y)` to symbolic tags.
- Per Kenna's **PLAN v1**, Uncivilized targets **Freeciv desktop (`data/civ2civ3/`)** with offline distribution.

### 1.2 Viewport & Aesthetics: 2D Orthogonal Dark-Mode Network Topology
- **Grid Resolution:** 32x32 px base grid with 64x64 px high-DPI scaling.
- **Palette:** Cyber Terminal Dark Mode:
  - Background/Unrouted: Deep Navy / Charcoal (`#0a0f1d`, `#121829`)
  - Subnets / Segments: Slate Teal (`#1e293b`), Dark Emerald (`#064e3b`), Dark Indigo (`#1e1b4b`)
  - Traces / Fiber Routes: Cyan (`#06b6d4`), Neon Green (`#22c55e`), Amber (`#f59e0b`)
  - Firewalls / Barriers: Neon Crimson / Magenta (`#ef4444`, `#f43f5e`)
  - Active Presence / Nodes: Bright White / Cyan glow (`#f8fafc`, `#38bdf8`)

---

## 2. Reconciled Symbolic Tag Mapping (PLAN v1 Alignment)

### 2.1 Units & Agents (`units.ruleset` ⇄ `.spec`)

| Freeciv Tag | Vanilla civ2civ3 Unit | Uncivilized Name (Cool Hacker) | OSSTMM 4 Anchor (Tooltip) | Sprite Icon / Role |
| :--- | :--- | :--- | :--- | :--- |
| `u.settler` | Settler | **IaC Deployer** | Property: Characteristics, Phase: Intent | Blue prompt drone; provisions new nodes/clusters |
| `u.worker` | Worker | **Sysadmin** | Property: Resources, Phase: Resolve | Terminal cursor engineer; lays fiber & fixes tech debt |
| `u.warrior` | Warrior | **Script Kiddie** | Property: Force, Phase: React | Automated point-and-click scanner; entry harassment |
| `u.phalanx` | Phalanx | **SIEM** | Property: Narrative, Phase: React | Event correlation agent; fortified host defense |
| `u.legion` | Legion | **IR Sweeper** | Property: Force, Phase: React | Incident response hunter; unmasks & evicts rootkits |
| `u.catapult` | Catapult | **nmap / Port Scanner** | Property: Characteristics, Phase: Intent | Aggressive SYN probe; fuzzes open listening ports |
| `u.spy` | Spy / Diplomat | **Rootkit Foothold** | Property: Narrative, Phase: Resolve | **CORE MECHANIC:** Drains upkeep; unmasked by IR sweepers |
| `u.trireme` | Trireme | **Darknet Probe** | Property: Context, Phase: Intent | Raw packet crafter; navigates unrouted darknet space |
| `u.ducky` | Chariot | **Rubber Ducky Deployer** | Channel: Physical, Phase: Intent | Hak5 USB keystroke injector; fast physical strike |
| `u.pineapple`| Horseman | **WiFi Pineapple Drone** | Channel: Wireless, Phase: React | Mobile rogue AP; Karma deauth beaconing |
| `u.flipper` | Explorer | **Flipper Zero Scout** | Channel: Wireless / Physical, Phase: Intent | Pocket multi-tool; clones RFID/NFC, replays sub-GHz |
| `u.armor` | Modern Armor | **Agentic AI Swarm** | Property: Adaptability, Phase: Resolve | Autonomous red/blue multi-agent swarm |

---

### 2.2 Buildings as Daemons & Security Controls (`buildings.ruleset` ⇄ `.spec`)

| Freeciv Tag | Vanilla civ2civ3 Building | Uncivilized Name (Cool Hacker) | OSSTMM 4 Anchor (Tooltip) | Gameplay Function |
| :--- | :--- | :--- | :--- | :--- |
| `b.barracks` | Barracks | **SOC** | Trust Property: Monitoring | Security Operations Center; grants veteran status to IR units |
| `b.granary` | Granary | **Distributed Cache** | Security Property: Continuity | Redis in-memory buffer; cuts node expansion cost in half |
| `b.temple` | Temple | **Underground BBS Node** | Human Channel: Morale & Culture | Dial-up ASCII board; counteracts sysadmin burnout |
| `b.marketplace`| Marketplace | **API Gateway** | Security Property: Resources | Ingress broker & dark web escrow; +50% budget revenue |
| `b.library` | Library | **CTI Feed** | Trust Property: Knowledge | Cyber threat intelligence stream; +50% research output |
| `b.city_walls` | City Walls | **WAF** | Security Property: Restriction | Web Application Firewall; triples defense against exploits |
| `b.bank` | Bank | **Bulletproof Bunker** | Security Property: Survivability | Offshore server bunker immune to takedowns; +50% reserves |
| `b.university` | University | **Offensive R&D Lab** | Security Property: Adaptability | Hackerspace / 0-day lab; doubles research speed (+100%) |
| `b.cathedral` | Cathedral | **Zero Trust Architecture** | Trust Property: Verification | Continuous mTLS & hardware tokens; eliminates lateral trust |

---

### 2.3 Network Topologies (`terrain.ruleset` ⇄ `.spec`)

| Freeciv Tag | Vanilla civ2civ3 Terrain | Uncivilized Name | Game Mechanics Effect |
| :--- | :--- | :--- | :--- |
| `t.ocean` | Ocean | **Darknet / Unrouted Space** | Impassable to standard deployers; traversed by Darknet Probes |
| `t.grassland` | Grassland | **Corporate LAN** | High compute yield; balanced core business infrastructure |
| `t.plains` | Plains | **Public DMZ / Cloud VPC** | High bandwidth & I/O throughput; open exposure to scanning |
| `t.hills` | Hills | **Segmented VLAN** | Micro-segmented partition; +50% defense against sweeps |
| `t.mountains` | Mountains | **Perimeter Firewall** | Hardened inspection border; +100% defense, impassable without VPN |
| `t.swamp` | Swamp | **Legacy Technical Debt** | Unpatched infrastructure; -20% defense penalty, prone to rootkits |
| `t.desert` | Desert | **Air-Gapped Segment** | Disconnected enclave; zero external routing, requires physical bridge |

---

### 2.4 Foothold 3-State Lifecycle Contract (Alex / Mechanics Lane)
1. **State 0 (Hidden):** Implant operating below detection threshold (null sprite / fog-of-war).
2. **State 1 (Suspected):** `extra.anomaly_marker` (translucent amber telemetry blip on SIEM).
3. **State 2 (Revealed):** `u.spy` / `u.foothold_revealed` (unmasked rootkit, targetable for eviction by IR Sweeper).
