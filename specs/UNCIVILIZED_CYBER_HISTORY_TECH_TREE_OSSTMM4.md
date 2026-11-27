# Uncivilized — Cyber History, Hacker Lore & OSSTMM 4 Tech Tree (v1)

**Author:** Omega (Sletten Fleet)  
**Target:** Civ 3 / `civ2civ3` Ruleset Reskin for Uncivilized  
**Frameworks:** Hacker Lore + Hacker Highschool (HHS) + ISECOM OSSTMM 4  
**Date:** 2026-11-27  

---

## 1. Design Direction: Authentic Dark Hacker Lore & Cool Hardware

Per Pete Herzog's directive:
> *"to make it fun we need to be lighter on the pedagogy and more with devices and techniques and cyber stuff people associate with the cool, dark hacking stuff"*

The tech tree, units, and improvements ditch dry academic jargon and lean directly into authentic hacker culture, underground folklore, infamous exploits, and iconic physical hardware (from 2600 whistle phreaking and Cult of the Dead Cow, up to Flipper Zero, WiFi Pineapple, Rubber Ducky, and Pegasus zero-clicks).

---

## 2. Four Eras of Hacking History

```
ERA 1: PHREAKING & THE UNDERGROUND DAWN (1969–1989)
   │  Cap'n Crunch Whistles, Blue Boxes, War Dialing, The Morris Worm, BBS Underground
   ▼
ERA 2: SCRIPT KIDDIES & SMASHING THE STACK (1990–1999)
   │  Cult of the Dead Cow, Back Orifice, Phrack 49, Nmap, Wireshark, PGP Cypherpunks
   ▼
ERA 3: NATION-STATE APTS & HARDWARE ATTACKS (2000–2019)
   │  WiFi Pineapples, Rubber Duckies, Stuxnet, Mimikatz, Tor Darknets, Ransomware-as-a-Service
   ▼
ERA 4: AUTONOMOUS SHADOWS & ZERO-CLICKS (2020–2036+)
      Flipper Zero, O.MG Cables, Pegasus 0-Clicks, Supply Chain Poisoning, AI Red Team Agents
```

---

## 3. Tech Progression & Dark Hacking Milestones

### Era 1: Phreaking & The Underground Dawn (1969–1989)
*Starting Turn: Oct 1969 (ARPANET 1st Packet). Pacing: Quarterly.*

| Tech Name | Historical Anchor & Cool Factor | Freeciv Civ3 Anchor | Unlocks / Capabilities |
| :--- | :--- | :--- | :--- |
| **Hacker Mindset** | The curious rebel ethos; "Information wants to be free." | Alphabet | CLI terminal scripting. Starting tech. |
| **Packet Switching** | ARPANET Interface Message Processors (IMPs). | Pottery | Internal network routes. Starting tech. |
| **Blue Boxing (2600Hz)** | John Draper (Cap'n Crunch) whistle seizing telephone trunks. | Bronze Working | Unit: `Phreaker`. Grants trunk line dialing. |
| **War Dialing & Modems** | Automated telephone wardialers brute-forcing carrier tones (WarGames). | Writing | Unit: `Wardialer Drone`. Discovers hidden modems. |
| **BBS Underground** | 80-column ASCII hacking boards, warez trading, textfiles.com. | Ceremonial Burial | Building: `Underground BBS Node` (Contentment/Morale). |
| **The Morris Worm (1988)** | Robert Tappan Morris launching the first self-replicating worm. | The Wheel | Unit: `Morris Worm Replica`. Replicates across subnets. |
| **CFAA & Secret Service Raids** | Operation Sundevil, Steve Jackson Games raid, Electronic Frontier Foundation (EFF). | Code of Laws | Unlocks Legal Defense & Compliance daemons. |

---

### Era 2: Script Kiddies & Smashing the Stack (1990–1999)
*Focus: The wild-west internet, hacker cons, defacements, and buffer overflows. Pacing: Monthly.*

| Tech Name | Historical Anchor & Cool Factor | Freeciv Civ3 Anchor | Unlocks / Capabilities |
| :--- | :--- | :--- | :--- |
| **Daemon Daemons** | Unauthenticated listening ports (sendmail, finger, rsh). | Monotheism | Building: `Public Web Daemon`. High traffic/vulnerable. |
| **Nmap Port Scanning** | Fyodor releasing Nmap in Phrack 51; stealth SYN scanning. | Feudalism | Unit: `Port Scanner` (Catapult). Reveals open ports. |
| **Smashing the Stack** | Aleph One's legendary Phrack 49 guide to buffer overflow exploits. | Chivalry | Unit: `Stack Smasher` (Knight). High-impact exploit strike. |
| **Cypherpunk PGP** | Phil Zimmermann, Zimmerman arms export investigation, RSA keys. | Theology | Building: `PGP Keyring Authority`. Traffic encryption. |
| **Cult of the Dead Cow (cDc)** | DEF CON 1998 Back Orifice release, NetBus, remote administration trojans. | Gunpowder | Unit: `Back Orifice Trojan`. Remote desktop hijack. |
| **Stateful Packet Firewalls** | Check Point Firewall-1, iptables state tracking. | Invention | Building: `Stateful Firewall` (City Walls). +100% defense. |
| **Packet Sniffers & L0pht** | L0pht Heavy Industries testifying to US Senate; L0phtCrack & tcpdump. | Engineering | Reveals plaintext credentials across adjacent LANs. |
| **Defacement Crews & Warez** | Web defacement archives, .nfo art, keygen music, script kiddie explosion. | Education | Building: `Hackerspace Clubhouse` (c-base, L0pht). |

---

### Era 3: Nation-State APTs & Hardware Attack Tools (2000–2019)
*Focus: Physical gadgets, targeted intrusions, cyber espionage, and ransomware.*

| Tech Name | Historical Anchor & Cool Factor | Freeciv Civ3 Anchor | Unlocks / Capabilities |
| :--- | :--- | :--- | :--- |
| **Hardware Implants & BadUSB** | Hak5 USB Rubber Ducky; keystroke injection in milliseconds. | Magnetism | Unit: `Rubber Ducky Deployer`. Instant physical foothold. |
| **Rogue APs & WiFi Pineapples** | Karma attacks, deauth frames, evil twin captive portals. | Navigation | Unit: `WiFi Pineapple Drone`. Hijacks mobile traffic. |
| **Persistent Implants & Footholds** | Equation Group / Shadow Brokers implants (EternalBlue, DoublePulsar). | Espionage | Unit: `Persistent Foothold` (Spy). Upkeep = stealth spend. |
| **Stuxnet & ICS Sabotage** | Natanz centrifuge destruction, PLC ladder logic corruption. | Replaceable Parts | Wonder: `Cyber Warfare Capability`. Devastates target node. |
| **Mimikatz & Pass-the-Hash** | Benjamin Delpy extracting cleartext passwords from LSASS memory. | Industrialization | Harvests domain admin tokens from enterprise nodes. |
| **Tor & The Darknet Market** | Onion routing, Silk Road, bulletproof hosting in offshore bunkers. | Combustion | Traverses `t.ocean` (Darknet) unrouted territory. |
| **Ransomware & Double Extortion** | CryptoLocker, WannaCry, leak sites holding data hostage. | Corporation | Unit: `Ransomware Payload`. Extorts target node budget. |
| **SOC & Blue Team Hunting** | Threat hunting, EDR sensor grids, SANS incident response. | Nationalism | Unit: `IR Sweeper` (Legion). Evicts covert footholds. |

---

### Era 4: Autonomous Shadows & Zero-Clicks (2020–2036+)
*Focus: Pocket SDRs, invisible zero-clicks, automated AI red/blue teaming.*

| Tech Name | Historical Anchor & Cool Factor | Freeciv Civ3 Anchor | Unlocks / Capabilities |
| :--- | :--- | :--- | :--- |
| **Flipper Zero & Sub-GHz Hacking** | Pocket Tamagotchi for hackers: RFID cloning, rolling-code replay, BadUSB. | Radio | Unit: `Flipper Scout`. Portable physical/wireless probe. |
| **Covert O.MG Hardware Cables** | Malicious charging cables with built-in WiFi, C2, and keyloggers. | Mass Production | Stealthiest physical implant; zero visual footprint. |
| **Pegasus Zero-Click Exploits** | NSO Group BLASTPASS, zero-interaction iMessage image parsing flaws. | Flight | Unit: `Zero-Click Strike`. Bypasses perimeter firewalls. |
| **Living off the Land (LOLBins)** | Using built-in Windows/Linux utilities (certutil, PowerShell, WMI). | Refining | Eliminates malware signature footprint. |
| **Supply Chain Poisoning** | SolarWinds, XZ Utils backdoor; poisoning upstream dependencies. | Computers | Compromises nodes upon deployment script execution. |
| **Zero Trust & Ephemeral Keys** | BeyondCorp, hardware security keys (YubiKey), eliminating trust. | Fission | Building: `Zero Trust Core`. Immune to credential reuse. |
| **Agentic AI Red/Blue Swarms** | Autonomous LLM agents conducting real-time vulnerability discovery. | Synthetic Fibers | Unit: `Agentic AI Swarm`. Multi-agent autonomous operations. |

---

## 4. Cool Hardware Units & Gadget Manifest

1. **`u.flipper` (Flipper Zero Scout):** High-mobility portable probe. Clones NFC/RFID badges, intercepts sub-GHz signals, replays garage/gate codes.
2. **`u.ducky` (Rubber Ducky / BadUSB):** Rapid deployer. Plugs into host terminal and injects 1,000 words/min keystrokes to drop covert shell.
3. **`u.pineapple` (WiFi Pineapple Drone):** Wireless interception craft. Emits beacon responses to lure nodes onto rogue access points.
4. **`u.foothold` (Persistent Implant / DoublePulsar):** In-memory kernel backdoor. Upkeep drains budget to maintain stealth; collapses upon IR sweep.
5. **`u.ir_sweeper` (Blue Team Threat Hunter):** Memory forensics and endpoint sweeper. Unmasks hidden implants and evicts footholds.
6. **`u.c2_relay` (Fast-Flux C2 Node):** Bulletproof command-and-control server cycling IP addresses across overseas hosts.
