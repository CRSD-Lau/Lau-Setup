# DBC changelog

<!-- Author: Neil Mitchell; Creator: Neil Mitchell; Last Modified By: Neil Mitchell -->

Track client DBC edits separately from model, texture and installer changes. Game versions and installer versions are separate: `/pyversion` reports the game edition.

> **First time installing?** Use [Start here](START-HERE.txt); this changelog records data changes and evidence.

## Setup 1.5.2 candidate — installer compatibility and diagnostics

No DBC edits. MPQ, model, texture, map, loading-screen and game-payload bytes remain 3.1.0. New installer source changes preserve validated Wine prefix selection, make diagnostics more actionable, guard long backup paths, resolve explicit client UI locale and support catalog-pinned server profiles. Only Generic / Other is available without validated dedicated game assets. No live gameplay compatibility claim. See [client locale detection](docs/CLIENT-LOCALE-DETECTION.md) and [candidate validation](docs/RELEASE-1.5.2-CANDIDATE.md).

## Setup 1.5.1 — Windows process detection hotfix

No DBC, MPQ, model, texture, map, loading-screen or game-payload bytes changed. Setup 1.5.1 changes only installer process detection and retains game release 3.1.0 plus the existing manual Patch-Y packages.

## Manual downloads added - October 1, 2026

No DBC edits. The three standalone Patch-Y ZIPs contain exactly the installer catalog's released MPQ bytes; HD new spells also includes the existing S pair. This packaging update keeps game 3.1.0 and installer 1.5.0. See [manual package verification and release requirements](docs/MANUAL-PATCH-Y-RELEASE.md).

## Setup 1.5.0 — accepted HD 16:9 loading pack

The [loading pack](docs/LOADING-HD16X9-PACK.md) covers the 85-background catalog with 77 new HD 16:9 images and eight retained originals. Across 92 `LoadingScreens` records, 61 rows change `HasWideScreen` (zero-based field 3) from 0 to 1. The remaining rows, every record ID, path, string and other field are preserved. The eight original backgrounds are Black Temple (index 11), Eastern Kingdoms (27), Kalimdor (40), Outland (55), PvP Battleground (57), generic Raid (59), Ruined City (63) and Sunwell (70). They keep their original routes; some can retain side bars. [Exact changed row IDs and per-locale archive hashes](docs/dbc/loading-3.1.0.json) are recorded in the build evidence. The shared Q archive SHA-256 is `aec7d51c5f77ab34a87d705564c718a6bbd9426daf5252a885f93442a4095534`; zhCN and zhTW retain their own base aliases and have distinct Q hashes in the linked proof. The companion executable SHA-256 is `4218fef354f875d1d27aae9cc6a93c75aaadaa1f0beea1204172793cd39e0505`. Neil accepted the 77 new screens in game on a 16:9 display. The generated images are 1672×940 or 1672×941, not native 4K.

## Superseded ICC widescreen framing test v2 — one DBC field edit

**Historical staged experiment only; superseded and never installed, published, or included in the release ZIP. Do not package this candidate.** It tested the scoped 16:9 ICC approach documented in [the v2 test plan](docs/ICC-WIDESCREEN-TEST.md). Its companion Patch-Q changed `LoadingScreens.dbc` only as follows; field indices are zero-based.

| Table | Record | Field / index | Old → new | Variants | Reason |
| --- | --- | --- | --- | --- | --- |
| LoadingScreens | 250 | HasWideScreen / 3 | 0 → 1 | staged root and active-locale Q candidate | Enable the ICC-only Wide-asset route used by the scoped full-UV renderer on exact 16:9 |

The candidate Q SHA-256 is `146707c7040043311ab4ce07eaf3988d76008d3a1c5ec03d4ba65ba37665326c`. Its proof records one added member, `Interface\Glues\LoadingScreens\loadscreenicecrowncitadelWide.blp`, and all 97 other original MPQ members as identical. It also records all other DBC rows preserved. This change must be paired with the compatible staged executable SHA-256 `3038275f00c30aea568cb2517b21a289b1a8a58e241e7ff8e69b62116b507fb3`; the executable restores the pack's prior 16:9 fullscreen behavior for every other screen and selects ICC full UV only after the Wide asset loads. Archive and decode checks are static evidence only; in-game acceptance remains pending.

## Setup 1.5.0 / Patch-Y 3.1.0 — raid visuals and Caverns maps

**DBC edits are included.** [All six 3.0.9 editions compared with the three 3.1.0 editions](docs/dbc/raid-visuals-3.1.0-candidate.json) records archive/table SHA-256 values, every changed field and all added records. Field indices below are zero-based, including record ID at index 0. Existing strings and unrelated records are preserved in each edition.

| Table | Record | Field / index | Old → new | Reason |
| --- | --- | --- | --- | --- |
| Spell | 66882 | SpellVisualID[0] / 131 | 118 → 20021 | Acidmaw/Dreadscale Slime Pool uses its own visual; other users of 118 stay unchanged |
| SpellVisual | 14111 | MissileTargetingKit / 22 | 6754 → 20219 | Gormok Fire Bomb targeting effect |
| SpellVisualKit | 12226 | WorldEffect / 14 | 3085 → 8155 | Gormok Fire Bomb fire |
| SpellVisualKit | 13037 | WorldEffect / 14 | 9058 → 8156 | Jaraxxus Legion Flame |
| SpellVisualKit | 9174 | WorldEffect / 14 | 3031 → 8169 | Worms' Slime Pool ground effect |
| SpellVisualKit | 13448 | WorldEffect / 14 | 9172 → 8151 | Marrowgar blue Coldflame |
| SpellVisualKit | 13942 | WorldEffect / 14 | 6337 → 8153 | BQL purple Swarming Shadows |
| SpellVisualKit | 90049 | BaseEffect / 5 | 9173 → 8154 | Halion Meteor Strike trails; shared kit 12716 and landing kit 90050 stay unchanged |
| SpellVisualEffectName | 2542 | FileName / 2 | Flamezone (old On) or consecration_impact_base (old Off) → `Spells\LauPersonalConsecration\Consecration.mdx` | New Consecration is standard |
| SpellVisualEffectName | 2542 | Scale / 4 | 2.5 → 1.0 for old On; old Off already 1.0 | Accepted Consecration scale |

The changes apply to HD new-spells On, HD new-spells Off and Non-HD/SD. Both legacy Consecration choices upgrade to these standard candidates; the installer no longer offers a Consecration toggle. The effect paths retain their names from the raid-tested integration and contain no personal data.

New records:

- **SpellVisual 20021:** clone of 118 with ID 20021 and InstantAreaKit / field 23 set to 9174. Original 118 remains unchanged.
- **SpellVisualKit 20219:** supplied targeting kit, WorldEffect 8146. All raw fields are recorded in the linked evidence.
- **SpellVisualEffectName 8146, 8151, 8153, 8154, 8155, 8156, 8169:** supplied effect settings for targeting, Coldflame, Swarming Shadows, Halion, Gormok, Jaraxxus and Slime Pool. Their full numeric records and decoded name/model strings are recorded in the evidence. Scales respectively: 6, 1.25, 1.35, 1.2, 0.9, 1.2 and 1.0.

The optional Caverns package merges 53 cave records into the root map archive's WorldMapArea table, preserving all 159 existing Lau records. Competing copies are removed from the nine locale-T archives. [Final map hashes and all 53 added records](docs/dbc/caverns-3.1.0-candidate.json) accompany the map build proof. No other map table is intended to change.

**Halion positioning marks:** no DBC edits for the mark restoration itself. The supplied model and texture match the baseline; three bytes in the SKIN file restore material batches. Existing breath-cone geometry is unchanged. These archive checks do not establish in-game placement.

Visual sources retain Suppository's listed contributor credits and Andre's Halion source credit. **Neil Mitchell / Lau / Lausudo** is credited for the Lau edits and integration. See [release scope and credits](docs/RAID-VISUAL-RELEASE.md).

## Installer 1.4.1 hotfix — no DBC edits

The installer recognizes `enGB`, `ptBR`, and `itIT` as catalog-declared visual-compatibility client locales. Each maps to existing verified English visual assets while retaining the client’s active locale and target filenames. The change does not modify a Patch-Y MPQ, DBC table, record, field, string block, game version, or `/pyversion` result.

**DBC result: No DBC edits.**

## Installer 1.4.0 stable — optional upstream map overrides

Game 3.0.9 updates the embedded Patch-Y addon version and compacts its archives without DBC edits. The optional merged map pack adds Trimitor WDM 2.4.5
stable plus the 2.4.5 beta cave expansion. It supplies DungeonMap,
DungeonMapChunk, WorldMapArea, WorldMapTransforms, AreaTable and WMOAreaTable.
The cave WorldMapArea overrides the stable version; all installed table bytes
match the selected upstream source. This is not a no-DBC-change release.

[Per-locale table hashes and upstream provenance](docs/dbc/map-pack-1.4.0.json)
· [Map contents, backup behavior and pending runtime acceptance](docs/MAP-PACK.md).

## Installer 1.2.0 — no DBC edits

Shared Windows/Linux packaging and automatic interface language selection change installer code and text only. The game remains 3.0.8. All 28 game assets, nine game locales, asset IDs, sizes, SHA-256 values and download segments are unchanged from installer 1.1.8. Interface language never selects or changes the WoW client locale.

## Handoff history: Andre 3.0.3 onward

[Individual DBC edits and development history](docs/dbc/history/INDIVIDUAL-EDITS.md) · [Six-edition comparison and baseline hashes](docs/dbc/history/andre-to-3.0.4.json)

Andre intentionally omitted **Spell.dbc** to avoid localization conflicts. The initial Lau override exposed that dependency; **Lau and Andre debugged it together**, and the multilingual rebuild resolved the spell-text compatibility problem. The retained Andre archives contain six other visual/model DBCs, so this should not be described as an absence of every DBC.

Lau describes the milestones as **3.0.4: initial table addition**, **3.0.5: multilingual resolution**, and **3.0.6–3.0.8: hotfixes with version bumps**. Early version labels overlap: the archived published build labelled 3.0.4 already contains the multilingual fix. Artifact comparisons below use exact hashes and do not erase that development history.

The initial Patch-Y comparison includes fifteen Spell visual-link edits per edition, new indicator visual/kit/attachment records, Consecration differences and decoded localization edits. The table addition is compared against its underlying stock or HD Spell basis so inherited records are not presented as new authored work. [Localization-stage verification](docs/dbc/history/localization-stage.json) confirms the text rebuild preserved numeric data in the four retained pre-localization HD/Non-HD editions.

## Archived releases 3.0.4 → 3.0.8

| Archived transition | DBC result | Other changes |
| --- | --- | --- |
| 3.0.4 → 3.0.5 | No DBC edits; 42 identical tables | Sindragosa and Rotface cone geometry, version label |
| 3.0.5 → 3.0.6 | No DBC edits; 42 identical tables | Coldflame/Halion marker color assets and references, version label |
| 3.0.6 → 3.0.7 | No DBC edits; 42 identical tables | Approved Halion meteor-fire geometry, version label |
| 3.0.7 → 3.0.8 | No DBC edits; 42 identical tables | Remaining breath/Slime Spray cone geometry, version label |

[All 168 table comparisons and archive hashes](docs/dbc/history/3.0.4-through-3.0.8.json). These are comparisons of retained release artifacts, not a claim that the earlier localization incident did not happen.

## 3.0.7 → 3.0.8 — no DBC edits

Released with [Setup 1.1.4](https://github.com/CRSD-Lau/Lau-Setup/releases/tag/v1.1.4). All **42 DBC comparisons passed byte-for-byte**: seven tables in each of the six Patch-Y editions. There are no added/deleted tables, changed records, changed fields, or changed string blocks.

| Table | Record edits | Field edits | Result |
| --- | ---: | ---: | --- |
| CreatureDisplayInfo.dbc | 0 | 0 | Identical |
| CreatureModelData.dbc | 0 | 0 | Identical |
| Spell.dbc | 0 | 0 | Identical |
| SpellVisual.dbc | 0 | 0 | Identical |
| SpellVisualEffectName.dbc | 0 | 0 | Identical |
| SpellVisualKit.dbc | 0 | 0 | Identical |
| SpellVisualKitModelAttach.dbc | 0 | 0 | Identical |

[Full comparison evidence](docs/dbc/3.0.7-to-3.0.8.json) records each edition's source/destination MPQ SHA-256, each DBC's before/after SHA-256, size, row count and field count. The MPQ hashes were checked against the release catalogs. The other 22 catalog assets, including locale Q and shared S assets, are unchanged.

### What actually changed in 3.0.8

Five existing cone models were widened to **90° total** by editing their `.m2` geometry and corresponding `00.skin` bounds. Existing DBC bindings were retained.

| Model stem | Previous angle | New angle |
| --- | ---: | ---: |
| PW_Rotface_SlimeSpray_Fan25_Room | 60° | 90° |
| PW_White_Fan60_60yd_Glowing | 60° | 90° |
| PW_White_Fan60_30yd_Glowing | 60° | 90° |
| PW_White_Fan60_100y_Glowing | 60° | 90° |
| PW_White_Fan82_60yd_Glowing | 82° | 90° |

Filenames retain historical angle labels; the geometry determines the displayed angle. Sindragosa was already 90° and did not change in this transition. This brought all supported breath and Slime Spray indicators to 90°. Range and animation timing were unchanged. Halion meteor-fire radius, Coldflame colors and Consecration were unchanged.

Each edition changed exactly **11 archive members**: five `.m2` files, five `.skin` files and the `!pyandre.toc` game-version label from 3.0.7 to 3.0.8. Every other listed content member is identical. MPQ container bookkeeping is outside the content-member comparison.

This verifies client file changes, not Warmane's server mechanics or an exact damage boundary.

## Setup 1.1.5, 1.1.6 and 1.1.7 — no DBC edits

These are installer hotfixes. Their game payloads remain 3.0.8, with unchanged DBC data. The latest hotfix changes Patch-S installation, preservation and reuse, not its internal DBC contents.

## Required entry for future releases

Every release must add an entry here and a **DBC changes** section to its GitHub release notes, including installer-only releases. Explicitly state **No DBC edits** when applicable. Compare against the preceding stable game release, not an unpublished test build. Do not describe a model/texture edit as a DBC edit.

For each actual DBC edit, record one row per field (or a linked machine-readable row-level diff for large localization changes):

| Game transition | Table | Record ID | Field name / zero-based index | Old value | New value | Editions / locales | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VERSION → VERSION | TABLE.dbc | ID | Named field [index] | Previous value | New value | Affected variants | Purpose |

Also record added/deleted records and tables, schema changes, and string-value edits. Decode string values rather than reporting string-block offset churn as content changes. Specify field-index convention and schema source; label unknown fields rather than guessing. Attach before/after archive and table hashes, the comparison method, and validation limits. Never claim a comparison passed without evidence.

The handoff audit covers Patch-Y from the retained Andre 3.0.3 baselines onward. Separate Q/S/map localization pipelines and unrelated experimental builds are outside this initial retrospective. No earlier broken artifact is assigned a release number without matching provenance.


## Setup 1.1.8 Hotfix — renamed-patch checks

Setup 1.1.8 Hotfix checks active root and client-locale MPQs for renamed Patch-Y markers and exact copies of catalog patches before downloading and again before installation. A possible conflict or unreadable/unsupported archive stops installation with its filename; setup does not delete it. Keep a backup and resolve the named archive outside Data before retrying. Expected Q/M/S/Y placements and disabled files are excluded. Game files remain 3.0.8; no DBC edits.

## Setup 1.3.0 — automatic extra-patch backups

No DBC edits. Installer-only transaction and interface changes. Game release stays 3.0.8; all 28 catalog assets, nine game locales and the raw game ZIP are unchanged. Setup 1.2.1 likewise changed only MPQ scanning and documentation, with no DBC edits.
