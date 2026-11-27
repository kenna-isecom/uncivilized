# Uncivilized — Asset, Sprite & Tileset Specification (v0)

**Author:** Omega (Sletten Fleet Lead for Uncivilized Assets)  
**Target:** Freeciv-web Fork (`uncivilized`)  
**Status:** WORKING SPEC — Rung 1 & Rung 2 Baseline  
**Date:** 2026-11-27  

---

## 1. Architecture & Rendering Model

### 1.1 Freeciv Tileset Mechanics
Freeciv and Freeciv-web decouple visual rendering from game logic using **`.spec` files** (Specification files) and corresponding sprite sheets (`.png`).
- Logic references symbolic **tags** (e.g., `u.settler`, `t.mountains`, `b.barracks`).
- Tilespec definitions (`.tilespec`) point to one or more `.spec` files.
- Each `.spec` file defines a sprite sheet grid (`dx_offset`, `dy_offset`, `pixel_width`, `pixel_height`) and maps specific bounding coordinates `(x, y)` to one or more symbolic tags.

### 1.2 Viewport & Aesthetics: 2D Orthogonal Network Topology
While vanilla Freeciv supports isometric (Amplio2) and 2D orthogonal (Trident), **Uncivilized** adopts a **2D orthogonal dark-mode network topology**:
- **Grid Resolution:** 32x32 px base (standard lightweight) with 64x64 px high-DPI scaling.
- **Palette:** Cyber/Terminal palette:
  - Background/Unrouted: Deep Navy / Charcoal (`#0a0f1d`, `#121829`)
  - Subnets / Segments: Slate Teal (`#1e293b`), Dark Emerald (`#064e3b`), Dark Indigo (`#1e1b4b`)
  - Traces / Fiber Routes: Cyan (`#06b6d4`), Neon Green (`#22c55e`), Amber (`#f59e0b`)
  - Firewalls / Barriers: Neon Crimson / Magenta (`#ef4444`, `#f43f5e`)
  - Active Presence / Nodes: Bright White / Cyan glow (`#f8fafc`, `#38bdf8`)

---

## 2. Symbolic Tag Mapping Tables

### 2.1 Terrain & Network Topology (`terrain.ruleset` ⇄ `.spec`)
The map represents corporate, cloud, and internet network topologies.

| Freeciv Tag | Vanilla Name | Uncivilized Domain Concept | Visual Description / Sprite Anchor | Game Mechanics Effect |
| :--- | :--- | :--- | :--- | :--- |
| `t.ocean` | Ocean | **Darknet / Unrouted Space** | Pitch black grid with static noise / faint hex lines | Impassable to host deployers; traversed only by tunneling probes |
| `t.grassland` | Grassland | **Corporate Subnet (LAN)** | Slate-blue PCB trace grid; high bandwidth production | Balanced throughput (food/production analogue) |
| `t.plains` | Plains | **Public DMZ / Cloud VPC** | Dark emerald grid; open exposure | High compute/traffic throughput, vulnerable to scanning |
| `t.hills` | Hills | **Segmented VLAN** | Raised circuit pathways with router gate nodes | Defense bonus (+50% to IR sweepers), reduced movement speed |
| `t.mountains` | Mountains | **Perimeter Firewall** | Pulsing crimson brickwall / barrier gate | Impassable to standard traffic; requires VPN Tunnel unit |
| `t.swamp` | Swamp | **Legacy Technical Debt** | Murky amber circuit corrosion / unpatched subnet | High latency penalty, prone to silent compromise |
| `t.desert` | Desert | **Air-Gapped / Isolated Segment** | Sparse, disconnected grid traces; zero external routes | Requires manual sneaker-net / deployer bridging |
| `r.road` | Road | **Internal Routing (VLAN Trunk)** | Glowing cyan line connecting tile centers | Movement cost 1/3 point |
| `r.rail` | Railroad | **Fiber Backbone / SD-WAN** | Dual bright neon green data conduit with moving packets | Zero movement cost, throughput multiplier |

---

### 2.2 Cities as Service Nodes (`city.ruleset` ⇄ `.spec`)
Cities represent live service deployments, microservices, or enterprise infrastructure clusters.

| Freeciv Tag | Vanilla Name | Uncivilized Domain Concept | Visual Representation |
| :--- | :--- | :--- | :--- |
| `c.size_1` | Village (1–3) | **Edge Node / Microservice** | Single glowing rack tower / server icon with status LED |
| `c.size_2` | Town (4–7) | **Corporate Datacenter** | Clustered dual-rack server node with spinning cooling fan indicator |
| `c.size_3` | City (8–11) | **Enterprise Core Tenant** | Multi-chassis datacenter with pulsing optical uplink ring |
| `c.size_4` | Metropolis (12+) | **Global Cloud Region / Hyperscaler** | Massive illuminated server campus with global orbital/cloud halo |
| `c.disordered` | Civil Disorder | **Service Outage / DDoS / Ransomware** | Warning triangle, crimson flashing strobes, broken connection lines |

---

### 2.3 Units & Agents (`units.ruleset` ⇄ `.spec`)
Units are processes, scripts, security personnel, and covert footholds operating across the network.

| Freeciv Tag | Vanilla Unit | Uncivilized Unit Concept | Role & Mechanistic Behavior | Visual Sprite |
| :--- | :--- | :--- | :--- | :--- |
| `u.settler` | Settler | **Service Deployer (IaC Script)** | Deploys new nodes/clusters on subnets; consumes host upon deployment | Blue terminal prompt drone with deployment wrench/wrench-cog |
| `u.worker` | Worker | **Network Engineer / Sysadmin** | Lays fiber backbones, patches subnets, builds firewalls | Hardhat avatar / terminal cursor engineer |
| `u.warrior` | Warrior | **Static EDR Agent (Base Guard)** | Basic host protection; intercepts unstealthed probes | Green shield badge with basic eye sensor |
| `u.phalanx` | Phalanx | **Hardened Host Defender** | Fortified host daemon; strong defensive roll against exploits | Heavy sapphire shield with lock emblem |
| `u.legion` | Legion | **Incident Response (IR) Sweeper** | Active defense unit; sweeps nodes to detect and eliminate stealth footholds | Amber radar dish / sweeping beam drone |
| `u.knight` | Knight | **Active Threat Hunter** | High-mobility defensive hunter; traverses subnets rapidly | Rapid response cyber-interceptor craft |
| `u.catapult` | Catapult | **Port Scanner / Vulnerability Probe** | Bombards target node defense from range; uncovers open ports | Satellite dish transmitter broadcasting wave pulses |
| `u.spy` | Spy / Diplomat | **Persistent Foothold (Implant)** | **CORE MECHANIC:** Drains upkeep (stealth spend); evades standard sight; collapses if detected by IR sweeper | Translucent hooded shadow / ghost icon with fading stealth cloak |
| `u.trireme` | Trireme | **Packet Crafter (Darknet Probe)** | Traverses unrouted darknet space to bridge external networks | Encrypted packet icon with navigational thrusters |
| `u.caravel` | Caravel | **C2 Relay Node** | Extends remote command and control into hostile subnets | Floating relay antenna with secure tunnel beam |

---

### 2.4 Buildings as Daemons & Security Controls (`buildings.ruleset` ⇄ `.spec`)
Infrastructure upgrades installed within a node to enhance throughput, defense, or telemetry.

| Freeciv Tag | Vanilla Building | Uncivilized Daemon / Control | Pedagogical & Gameplay Function |
| :--- | :--- | :--- | :--- |
| `b.barracks` | Barracks | **Security Operations Center (SOC)** | Produces experienced IR Sweepers; auto-repairs damaged security agents |
| `b.granary` | Granary | **Distributed Cache / Message Queue** | Buffers data throughput; accelerates node growth and service scaling |
| `b.temple` | Temple | **Compliance Framework (SOC2/NIST)** | Reduces organizational friction / compliance drift (contentment booster) |
| `b.marketplace` | Marketplace | **API Gateway / Billing Engine** | Multiplies operational budget / monetization from node traffic |
| `b.library` | Library | **Threat Intelligence Feed (CTI)** | Accelerates vulnerability research and defensive signature updates |
| `b.bank` | Bank | **Venture Capital / Bandwidth Pool** | Significantly boosts reserve budget and cloud credit capacity |
| `b.city_walls` | City Walls | **Next-Gen Web App Firewall (WAF)** | Triples defense of all stationed daemons against direct exploit attacks |
| `b.university` | University | **Offensive/Defensive R&D Lab** | Unlocks advanced zero-day exploits and autonomous mitigation pipelines |
| `b.cathedral` | Cathedral | **Zero Trust Architecture (ZTA)** | Neutralizes insider threat vectors; massive resilience against stealth footholds |

---

### 2.5 Wonders as Major Enterprise Deployments (`wonders.ruleset` ⇄ `.spec`)

| Freeciv Tag | Vanilla Wonder | Uncivilized Wonder | Game Effect |
| :--- | :--- | :--- | :--- |
| `b.pyramids` | Pyramids | **Cloud Migration Engine** | Installs Distributed Caches in every existing and future node |
| `b.great_wall` | Great Wall | **Global CDN / DDoS Shield (Cloudflare)** | Double defense against external probes across all corporate subnets |
| `b.colossus` | Colossus | **High-Frequency Trading Pipeline** | Massive revenue/bandwidth multiplier on core gateway |
| `b.oracle` | Oracle | **AI Threat Prediction Engine** | Reveals enemy stealth units within 2 tiles of any monitored node |
| `b.manhattan` | Manhattan Project | **Autonomous Offensive Cyber Weapon** | Enables deployment of network-wide zero-day killswitches |

---

## 3. Freeciv `.spec` File Format Standard

Every tileset asset file adheres strictly to the Freeciv specification syntax:

```ini
[spec]
; Target Freeciv spec version
file_format_version = 1

[info]
artists = "Omega (Sletten Fleet)"
description = "Uncivilized Cyber Core Spritesheet"

[file]
gfx = "uncivilized/sprites_core"

[grid]
; Grid cell sizing
x_top_left = 0
y_top_left = 0
dx = 32
dy = 32
pixel_border = 0

tiles = {
  row, column, tag
  ; Row 0: Core Terrain
  0,  0, "t.ocean"
  0,  1, "t.grassland"
  0,  2, "t.plains"
  0,  3, "t.hills"
  0,  4, "t.mountains"
  0,  5, "t.swamp"
  0,  6, "t.desert"

  ; Row 1: Units
  1,  0, "u.settler"
  1,  1, "u.worker"
  1,  2, "u.warrior"
  1,  3, "u.phalanx"
  1,  4, "u.legion"
  1,  5, "u.catapult"
  1,  6, "u.spy"

  ; Row 2: Nodes / Sizes
  2,  0, "c.size_1"
  2,  1, "c.size_2"
  2,  2, "c.size_3"
  2,  3, "c.size_4"
  2,  4, "c.disordered"

  ; Row 3: Daemons / Buildings
  3,  0, "b.barracks"
  3,  1, "b.granary"
  3,  2, "b.temple"
  3,  3, "b.marketplace"
  3,  4, "b.library"
  3,  5, "b.city_walls"
}
```

---

## 4. Rapid Placeholder Asset Pipeline

To decouple ruleset testing from graphic art finalization, an automated placeholder generator creates functional, clearly labeled SVG/PNG tiles matching the exact `.spec` coordinate grid.

### 4.1 Asset Generation Script: `make_placeholders.py`
A Python script using Pillow (`PIL`) or Cairo generates crisp, high-contrast placeholder sprites:
- Background color according to category (Blue for Subnets, Green for Defense, Red for Offense/Threats).
- Text label (e.g., `FW`, `EDR`, `SPY`, `LAN`, `VLAN`).
- Centered iconography indicator.

This allows immediate end-to-end playable testing of the ruleset on day zero.
