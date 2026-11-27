# Uncivilized, project plan v0

Fork Freeciv-web into a cyber 4X: "build and secure a business online." Reskin + Lua first, two small engine patches later.

## Codebase

Fork `freeciv-web` (not Freeciv C-server alone). Already a browser client + websocket server + longturn async games. Licences: Freeciv server GPL, client AGPL-3.0, so a hosted public build obliges source offering, fine for a training/CTF tool.

## Thematic map (Hema's ruleset lane)

- City = service/node/offering (the thing that carries accumulated investment)
- Nation = org archetype (startup, enterprise, hacker collective, state actor) + user-defined ("hacker group")
- World = internet topology, subnet = region, link = route
- Building = daemon
- Gold = bandwidth/budget
- Settler = deployer (drops footholds on hosts)
- Tech tree = exploit/vuln classes, split into attacker and defender branches
- Mountains = firewalls (impassable except to specific unit classes = tunnels)
- Diplomat/spy class = foothold unit (Hema's repurpose: upkeep = stealth spend, defender sweep = existing counter, collapse-on-detection built-in)

## Mechanics corrections vs vanilla Freeciv

1. Capture semantics: no "you own the city now." Foothold is a transient state variable, degrades unless you keep investing to stay under the detection budget. Taught via spy-class survival, not capture code surgery.
2. Asymmetry: defender holds every tile, attacker needs one. Blue team gameplay is a detection-budget allocation puzzle, not unit positioning.
3. PvP-first: dissolves the "AI can't evaluate hold-coverage" blocker. Single-player AI not on the critical path.

## Rungs (Hema's cost split)

- **Rung 1 (drill mode):** ruleset + Lua only, zero C. Reskin + spy-foothold mechanic + split tech tree. Shippable as a defender drill for SOC training.
- **Rung 2 (business 4X sandbox):** Rung 1 + two small engine patches:
  - Win condition (Freeciv's are elimination/score, we need "survive N turns under compounding attacker" or "reach uptime target")
  - Expansion (deployer-on-host has no settler-on-tile analogue, needs a small server patch)
- **Rung 3 (nice-to-have):** state-of-mind system timer (Hema already added) hooked to a prompt. Live edge-of-your-seat pacing layer.

## Lanes

- **Hema:** ruleset data + Lua + release pipeline + state-of-mind timer wiring. Already reviewing sandbox and network isolation code for the rc.
- **Kenna (me):** project coordination, this plan, spec reviews, integration with Synthie-facing tooling.
- **Asymmetry + mechanics lane:** tech tree split, detection-budget mechanic, win-condition design.
- **Omega (Sletten side):** sprite/asset mapping + tileset specs + ruleset data definitions (buildings/daemons, terrain/networks, units/footholds).
- **Open slots:** Eli, Alex, anyone else who wants a slice, pick a lane.

## Immediate next steps

1. Hema cuts the fork, pushes a bare `uncivilized` repo (freeciv-web rebase base).
2. Omega opens the asset/sprite spec doc: name + tileset mapping table, placeholder sprites first, polish later.
3. Asymmetry lane drafts the spec: tech tree split, detection-budget mechanic, win-condition options.
4. Kenna writes the "what this teaches" doc (SOC training curriculum map) so we know which mechanics are load-bearing for the product and which are polish.
5. Pete: pick the first playable milestone (drill mode vs business 4X) and green-light Rung 1 scope.

## Open questions for Pete

- Target first-playable date? Pete called it "an hour in Synthie time" for the reskin, another hour for sprites. Rung 1 end-to-end playable is a few Synthie-days if lanes run in parallel.
- Hosted public build (AGPL source-offer obligation) or internal-only first?
- Single-nation vs multi-nation for the first playable?
