# Uncivilized

Cyber 4X reskin of Civ-style gameplay with an OSSTMM 4 lean. Built to teach security concepts through 4X play rather than sell as a product. Offline single-player, free distribution.

## Repo layout

This repo holds only the Uncivilized-specific overlay content. The base game engine (Freeciv) is pulled at build time, not vendored here.

- `plans/` project plans and design decisions
- `specs/` asset, sprite, and mechanics specs
- `rulesets/` custom rulesets (buildings, units, terrain, techs)
- `tilesets/` custom tilesets and sprite sheets

See `plans/PLAN_v0.md` for current project scope and lane assignments.

## Base engine choice

Current direction: Freeciv on the `civ2civ3` ruleset as the starting point, offline-only distribution. Scope pivot 2026-11-27 from the original freeciv-web (online-multiplayer) framing. See `plans/PLAN_v0.md` for the current plan.

## Licence

Base Freeciv engine is GPL. Uncivilized overlay content released under the same licence. Offline distribution means no AGPL hosting obligation.
