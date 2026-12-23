# Server-specific visual follow-up

Author: Neil Mitchell
Creator: Neil Mitchell
Last Modified By: Neil Mitchell

Reviewed against repository source and GitHub issue bodies, labels and comments
on 21 December 2026. No game files, textures, DBC records or published payloads
were changed by this work. No DBC edits.

## Evidence already available

| Issue | Established evidence | Remaining evidence |
| --- | --- | --- |
| [#33 Meteor Strike](https://github.com/CRSD-Lau/Lau-Setup/issues/33) | The `server:wow_circle` label and `patch-y/servers.json` identify the reported server family as WoW Circle. The body still says the server is unknown. | Exact realm/build, 10H or 25H, client edition/locale, selected spell visuals, `/pyversion`, and repeated impacts showing the warning edge and outcome. Normal-mode comparison determines whether the mismatch is heroic-only. |
| [#37 Twilight Cutter](https://github.com/CRSD-Lau/Lau-Setup/issues/37) | The same WoW Circle label and source profile record the reported faster cutter movement. There are no issue comments supplying measured timing. | The same realm/build and installation details, plus a complete warning/activation/rotation/end cycle and a control cycle without Patch-Y on that same realm. |
| [#38 Server selection](https://github.com/CRSD-Lau/Lau-Setup/issues/38) | Contributor tooling already filters hash-guarded operations by `warmane` or `wowcircle`, separately from all six historical editions. This change adds a reserved `generic` development target with zero operations and rejects attempts to assign it an override. | The installer supports catalog-driven selection and restore. Synthetic tests cover both paths. The current catalog has no validated dedicated server archives, so the selector stays hidden for this release. |
| [#53 Golden ground texture](https://github.com/CRSD-Lau/Lau-Setup/issues/53) | The issue already contains a reference screenshot. Its asset URL is preserved below; no replacement screenshot is required merely to restate the report. | Spell/effect name or reproducible encounter/cast, server/realm and installed patch/visual edition. These identify the model and texture before any sharpening. |

The existing [golden-effect screenshot](https://github.com/user-attachments/assets/a31d4815-53e9-4a3d-ae62-e21b80ea17ee)
was directly downloaded and rendered on December 23 (546 × 372 pixels). The gold runic outer ring and crack-like interior are visually consistent with the committed Consecration candidate `patch-y/raid-release/assets/Spells/LauPersonalConsecration/HolyGround.blp` (decoded 256 × 256 RGBA; SHA-256 `167848bb36cc9889e707d15e3b45afdc167e57c98b7bd106bb977a12d3085571`). The raid release specification maps `SpellVisualEffectName` 2542 to `Spells\LauPersonalConsecration\Consecration.mdx` at scale 1.0. This is a candidate asset narrowed by the pattern, not a confirmed match for the reported cast/build. The model, texture, and effect radius remain unchanged; confirm the triggering spell and installed edition before sharpening.

## What the source files establish

- `patch-y/baseline.json` is the immutable **3.0.9** contributor baseline. It lists
  `spells\pw_halionmeteor_ground.m2`, `spells\pw_halionmeteor_ring.m2` and their
  SKIN members with per-edition hashes. Those are investigation leads, not proof
  of the affected warning or the required scale on WoW Circle.
- The **3.1.0** DBC history identifies `SpellVisualKit` 90049, field 5,
  `BaseEffect` 9173 to 8154 as the Meteor Strike **trail** route. Shared kit
  12716 and landing kit 90050 were unchanged. Do not confuse the trail route
  with the impact warning in #33.
- There is no measured cutter period or approved WoW Circle radius in these
  issue reports. Do not invent a speed multiplier or apply a global scale.
- A `generic` source build retains the shared contributor baseline and its
  development label; it is not an assurance that the visuals match all realms.
  It does not provide the installer behavior requested by #38.

## One combined evidence handoff

For #33 and #37, one report can supply the WoW Circle **realm/build, 10H/25H,
locale, HD/Non-HD and spell-visual choice, Lau Setup version and `/pyversion`**.
Attach the meteor and full cutter-cycle clips to their existing issues, plus
the same-realm control cycle. Avoid asking again for the server family or for
information visible in those clips. Neil or a willing tester performs all
in-game recording and comparisons manually.

For #53, identify the spell/effect and installed configuration. Use the existing
reference first. If it does not identify the source unambiguously, a short
manual clip of the triggering cast is sufficient; do not edit every gold ring
or change geometry while searching. Compare any later candidate at matching
camera distance/settings and preserve radius, transparency and animation.

## How the installer handles server profiles

The default `generic` profile uses the shared release archive. The optional
`ServerProfiles` object in the embedded catalog maps a stable ID to its display
name. A validated dedicated profile needs six full, hash-pinned archives
named `Y-server-<id>-<edition>`. Each combines the shared files with that
server's verified changes. A profile cannot specify an install path.
Each edition must have distinct bytes across profiles so a switch produces
a real, reversible transaction.

When a dedicated profile exists, the visuals page offers a server dropdown
including Generic / Other. Review shows the choice and the selected archive.
Both the root and localized Patch-Y copies are replaced through the usual
backup transaction. Repair reuses the last installed profile. Restore follows
the existing journal stack. Older records default to Generic / Other. When a
previous profile is unavailable, Setup keeps Restore available and blocks
silent changes to another profile.

The six-edition fixtures use a synthetic realm. No dedicated profile has been
published or certified. Before adding one, validate the HD and Non-HD assets,
the affected encounter on the intended server, and the installed game files.
