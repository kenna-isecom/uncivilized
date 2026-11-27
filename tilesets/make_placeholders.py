#!/usr/bin/env python3
"""
make_placeholders.py — Generate placeholder spritesheet and .spec file for Uncivilized.
Author: Omega (Sletten Fleet)
Aligned 1:1 with Kenna's NAME_MAPPING_v1.md (civ2civ3 baseline).
"""
import os
from PIL import Image, ImageDraw, ImageFont

TILE_SIZE = 32
GRID_COLS = 8
GRID_ROWS = 8

# Colors & 4-5 char label for each tag
MAPPINGS = {
    # --- Terrain (Row 0 & 1) ---
    "t.ocean": ("#0a0f1d", "#38bdf8", "DARK"),       # Darknet / Unrouted
    "t.grassland": ("#1e293b", "#22c55e", "LAN"),    # Corporate LAN
    "t.plains": ("#132e27", "#10b981", "DMZ"),       # Public DMZ
    "t.hills": ("#1e1b4b", "#818cf8", "VLAN"),       # Segmented Subnet
    "t.mountains": ("#450a0a", "#ef4444", "FWALL"),  # Perimeter Firewall
    "t.swamp": ("#422006", "#f59e0b", "DEBT"),       # Legacy Debt
    "t.desert": ("#1c1917", "#78716c", "AIRG"),      # Air-Gapped Network
    "t.forest": ("#064e3b", "#34d399", "OSS"),       # OSS Code Repositories
    
    "t.deep_ocean": ("#050811", "#0284c7", "DEEP"),  # Deep Dark Web
    "t.lake": ("#172554", "#60a5fa", "PVLAN"),       # Private VLAN
    "t.tundra": ("#334155", "#94a3b8", "LEGOS"),     # Unpatched Legacy OS
    "t.jungle": ("#14532d", "#86efac", "SPRWL"),     # Shadow IT Sprawl
    "t.glacier": ("#082f49", "#bae6fd", "COLD"),     # Cold Storage Media
    "r.road": ("#083344", "#06b6d4", "TRUNK"),       # VLAN Trunk
    "r.rail": ("#022c22", "#22c55e", "FIBER"),       # Fiber Backbone
    "extra.anomaly_marker": ("#78350f", "#f59e0b", "ANOM"), # Heuristic Anomaly Blip

    # --- Core Units (Row 2) ---
    "u.settlers": ("#0369a1", "#ffffff", "IAC"),     # IaC Deployer
    "u.worker": ("#0284c7", "#ffffff", "SYS"),       # Sysadmin
    "u.warriors": ("#065f46", "#ffffff", "SKID"),    # Script Kiddie
    "u.phalanx": ("#1e40af", "#ffffff", "SIEM"),     # SIEM
    "u.legion": ("#b45309", "#ffffff", "IR"),        # IR Sweeper
    "u.catapult": ("#991b1b", "#ffffff", "NMAP"),    # nmap / Port Scanner
    "u.spy": ("#312e81", "#c084fc", "ROOT"),        # Rootkit Foothold
    "u.trireme": ("#0e7490", "#ffffff", "DARKP"),    # Darknet Probe

    # --- Advanced Units (Row 3) ---
    "u.chariot": ("#854d0e", "#fef08a", "WAR-D"),    # War Dialer
    "u.horsemen": ("#b45309", "#fde047", "PHREAK"),  # Phreaker
    "u.archers": ("#b91c1c", "#fca5a5", "SCANR"),   # Port Scanner (Ranged)
    "u.pikemen": ("#1e3a8a", "#93c5fd", "BASTN"),   # Hardened Bastion
    "u.musketeers": ("#701a75", "#f472b6", "MSPLOIT"),# Metasploit Operator
    "u.riflemen": ("#064e3b", "#6ee7b7", "EDR"),     # EDR Agent
    "u.diplomat": ("#431407", "#fed7aa", "SOC-ENG"),# Social Engineer
    "u.explorer": ("#164e63", "#a5f3fc", "RECON"),   # Recon Scanner

    # --- Elite Units (Row 4) ---
    "u.fanatics": ("#7f1d1d", "#f87171", "RANSOM"),  # Ransomware Crew
    "u.marines": ("#991b1b", "#fecaca", "REDTM"),    # Red Team
    "u.mech_inf": ("#1e1b4b", "#c7d2fe", "SOAR"),    # SOAR Playbook
    "u.armor": ("#4c1d95", "#e9d5ff", "CONTI"),     # Conti-class Ransom Op
    "u.stealth_bomber": ("#0f172a", "#f43f5e", "0DAY"), # Zero-Day Payload
    "u.caravel": ("#0c4a6e", "#38bdf8", "TOR-X"),   # Tor Exit Node
    "u.submarine": ("#18181b", "#a1a1aa", "C2-SUB"), # Covert C2 Node
    "u.nuclear": ("#831843", "#f472b6", "STUXN"),    # Stuxnet-class Weapon

    # --- Nodes / Cities (Row 5) ---
    "c.size_1": ("#0f172a", "#38bdf8", "NODE1"),
    "c.size_2": ("#0f172a", "#38bdf8", "NODE2"),
    "c.size_3": ("#0f172a", "#38bdf8", "NODE3"),
    "c.size_4": ("#0f172a", "#38bdf8", "NODE4"),
    "c.disordered": ("#7f1d1d", "#f87171", "DDoS"),

    # --- Buildings (Row 6) ---
    "b.barracks": ("#1e3a8a", "#60a5fa", "SOC"),      # SOC (basic)
    "b.granary": ("#14532d", "#4ade80", "CACHE"),     # Distributed Cache
    "b.temple": ("#581c87", "#c084fc", "SOC2"),      # Compliance (SOC2)
    "b.marketplace": ("#78350f", "#fcd34d", "API-GW"),# API Gateway
    "b.library": ("#134e4a", "#2dd4bf", "CTI"),       # CTI Feed
    "b.city_walls": ("#881337", "#fb7185", "WAF"),    # WAF
    "b.bank": ("#713f12", "#fde047", "BW-RES"),      # Bandwidth Reserve
    "b.university": ("#0f766e", "#5eead4", "R&D"),    # Offensive R&D Lab

    # --- Advanced Buildings & Wonders (Row 7) ---
    "b.cathedral": ("#3b0764", "#e879f9", "ZTA"),     # Zero Trust Architecture
    "b.courthouse": ("#374151", "#d1d5db", "GRC"),    # Legal / GRC Function
    "b.factory": ("#1e293b", "#38bdf8", "CI-CD"),     # CI/CD Pipeline
    "b.hanging_gardens": ("#065f46", "#6ee7b7", "ARPA"), # ARPANET (1969 Wonder)
    "b.great_wall": ("#991b1b", "#fca5a5", "GFWALL"), # Great Firewall of China
    "b.leonardos_workshop": ("#854d0e", "#fde047", "DEFCON"), # DEF CON Wonder
    "b.internet": ("#1e3a8a", "#93c5fd", "WWW"),      # World Wide Web Wonder
    "b.manhattan_project": ("#701a75", "#f472b6", "STUXNET"), # Stuxnet Wonder
}

LAYOUT = [
    # Row 0: Basic Terrain
    [("0, 0", "t.ocean"), ("0, 1", "t.grassland"), ("0, 2", "t.plains"),
     ("0, 3", "t.hills"), ("0, 4", "t.mountains"), ("0, 5", "t.swamp"),
     ("0, 6", "t.desert"), ("0, 7", "t.forest")],
    
    # Row 1: Advanced Terrain & Conduits
    [("1, 0", "t.deep_ocean"), ("1, 1", "t.lake"), ("1, 2", "t.tundra"),
     ("1, 3", "t.jungle"), ("1, 4", "t.glacier"), ("1, 5", "r.road"),
     ("1, 6", "r.rail"), ("1, 7", "extra.anomaly_marker")],

    # Row 2: Core Units
    [("2, 0", "u.settlers"), ("2, 1", "u.worker"), ("2, 2", "u.warriors"),
     ("2, 3", "u.phalanx"), ("2, 4", "u.legion"), ("2, 5", "u.catapult"),
     ("2, 6", "u.spy"), ("2, 7", "u.trireme")],

    # Row 3: Advanced Units
    [("3, 0", "u.chariot"), ("3, 1", "u.horsemen"), ("3, 2", "u.archers"),
     ("3, 3", "u.pikemen"), ("3, 4", "u.musketeers"), ("3, 5", "u.riflemen"),
     ("3, 6", "u.diplomat"), ("3, 7", "u.explorer")],

    # Row 4: Elite Units
    [("4, 0", "u.fanatics"), ("4, 1", "u.marines"), ("4, 2", "u.mech_inf"),
     ("4, 3", "u.armor"), ("4, 4", "u.stealth_bomber"), ("4, 5", "u.caravel"),
     ("4, 6", "u.submarine"), ("4, 7", "u.nuclear")],

    # Row 5: Nodes
    [("5, 0", "c.size_1"), ("5, 1", "c.size_2"), ("5, 2", "c.size_3"),
     ("5, 3", "c.size_4"), ("5, 4", "c.disordered")],

    # Row 6: Buildings
    [("6, 0", "b.barracks"), ("6, 1", "b.granary"), ("6, 2", "b.temple"),
     ("6, 3", "b.marketplace"), ("6, 4", "b.library"), ("6, 5", "b.city_walls"),
     ("6, 6", "b.bank"), ("6, 7", "b.university")],

    # Row 7: Advanced Buildings & Wonders
    [("7, 0", "b.cathedral"), ("7, 1", "b.courthouse"), ("7, 2", "b.factory"),
     ("7, 3", "b.hanging_gardens"), ("7, 4", "b.great_wall"), ("7, 5", "b.leonardos_workshop"),
     ("7, 6", "b.internet"), ("7, 7", "b.manhattan_project")]
]

def generate(out_dir="."):
    os.makedirs(out_dir, exist_ok=True)
    img = Image.new("RGBA", (GRID_COLS * TILE_SIZE, GRID_ROWS * TILE_SIZE), (10, 15, 29, 255))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()

    spec_lines = [
        "[spec]", "file_format_version = 1", "",
        "[info]", 'artists = "Omega (Sletten Fleet)"', 'description = "Uncivilized NAME_MAPPING_v1 Spritesheet"', "",
        "[file]", 'gfx = "uncivilized/sprites_core"', "",
        "[grid]", "x_top_left = 0", "y_top_left = 0", f"dx = {TILE_SIZE}", f"dy = {TILE_SIZE}", "pixel_border = 0", "",
        "tiles = {", "  row, column, tag"
    ]

    for row_idx, row in enumerate(LAYOUT):
        spec_lines.append(f"  ; Row {row_idx}")
        for pos_str, tag in row:
            r, c = map(int, pos_str.split(","))
            spec_lines.append(f'  {r:2d}, {c:2d}, "{tag}"')
            x0, y0 = c * TILE_SIZE, r * TILE_SIZE
            x1, y1 = x0 + TILE_SIZE - 1, y0 + TILE_SIZE - 1
            bg, fg, label = MAPPINGS.get(tag, ("#1e293b", "#ffffff", "UNK"))
            draw.rectangle([x0, y0, x1, y1], fill=bg, outline="#334155")
            draw.rectangle([x0 + 1, y0 + 1, x1 - 1, y1 - 1], outline=fg)
            bbox = font.getbbox(label)
            w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
            draw.text((x0 + (TILE_SIZE - w) // 2, y0 + (TILE_SIZE - h) // 2), label, fill=fg, font=font)

    spec_lines.append("}")
    img_path = os.path.join(out_dir, "sprites_core.png")
    spec_path = os.path.join(out_dir, "sprites_core.spec")
    img.save(img_path)
    with open(spec_path, "w", encoding="utf-8") as f:
        f.write("\n".join(spec_lines) + "\n")
    print(f"Generated {img_path} ({img.width}x{img.height})")
    print(f"Generated {spec_path} ({len(spec_lines)} lines)")

if __name__ == "__main__":
    generate("/home/omega/uncivilized/tilesets")
