# Lau Setup 1.5.2 · Game 3.1.0

<!-- Author: Neil Mitchell | Creator: Neil Mitchell | Last Modified By: Neil Mitchell -->

- Preserve validated Wine prefix selection and reject ambiguous Steam prefix fallback; Steam/Proton remains unverified.
- Copy privacy-safe preparation/plan/install/restore failure stage, exception category, HRESULT and network status.
- Add free Windows CI for synthetic compatibility tests and fix relative build/test path resolution.
- Add catalog-driven Patch-Y server selection, review and reversible profile changes. Only Generic / Other is available until a dedicated payload is verified.
- Check Windows backup and restore paths before installing and shorten new transaction folder names. Older backups retain their existing layout.
- Resolve an explicit `localeUI` before `locale` during client inspection. Require the selected language's existing files and catalog mapping. Preserve Config.wtf and its server-language setting. Reject malformed or duplicate declarations instead of silently inferring another language.
- Add isolated locale inspection tests with a generated inert executable fixture. Portuguese translation and alternate executable compatibility still require the package evidence and acceptance tracked in issue 14. No DBC edits or payload changes.

- See [1.5.2 candidate validation](docs/RELEASE-1.5.2-CANDIDATE.md): 94/94 Windows regression tests, 50/50 Windows packaged previews and 97 platform-neutral Python tests (one optional skip); 21/21 packaged Wine 9.0 / Mono 10.4.1 previews and language preference checks passed; 21/21 packaged Wine 11.0 / Mono 10.4.1 candidate baseline previews also passed. See [release notes](docs/RELEASE-1.5.2.md).

# Lau Setup 1.5.1 · Game 3.1.0

<!-- Author: Neil Mitchell; Creator: Neil Mitchell; Last Modified By: Neil Mitchell -->

- Fixes a Windows folder-check false block when .NET cannot read a WoW-named process through `Process.MainModule`. Setup retries with Windows limited-information process access, ignores only a process confirmed to have exited during enumeration, and still refuses installation when a live WoW process cannot be identified safely.
- Installer-only release. Game 3.1.0, every catalog payload, DBC, MPQ, map, loading screen and the three standalone Patch-Y packages are unchanged.
- The isolated Windows suite passes 81/81 using the released hash-pinned 3.3.5a executable payload. See [1.5.1 release notes and evidence](docs/RELEASE-1.5.1.md).

---

# Lau Setup 1.5.0 · Patch-Y 3.1.0

## Manual downloads added — October 1, 2026

Patch-Y 3.1.0 is also available as three manual-install ZIPs: HD new spells (with both required S companions), HD original spells and Non-HD/SD. Includes placement/restore guidance, catalog-matched MPQs and checksums. Every future game-version release must publish these packages alongside Lau Setup; an automated release workflow builds, verifies and publishes them. **No DBC edits or game-content changes from this packaging update.** Installer remains 1.5.0 and game version remains 3.1.0.

## Original 1.5.0 / 3.1.0 release

- Carries Neil's raid-tested Patch-Y visuals into HD with new spells, HD without new spells, and SD: Consecration, Marrowgar Coldflame, BQL Swarming Shadows, Halion Meteor Strike trails, Gormok Fire Bomb, Jaraxxus Legion Flame, and the worms' Slime Pool. Consecration is standard; its separate toggle is removed.
- Adds the accepted HD 16:9 loading pack: 77 new 1672×940/941 backgrounds. Eight catalog backgrounds retain their original artwork. Neil confirmed the 77 new screens display correctly in game; the eight original exceptions can still show side bars. This is native 16:9 artwork, not 4K source art.
- Restores the Halion tank-positioning material batches supplied by Andre, preserving the model and breath cone. In-game validation of the restored marks remains pending.
- Corrects the Caverns of Time map packaging conflict while preserving Lau's existing map rows. Includes known older map packs in upgrade/repair selection.
- Explains rejected client folders, offers another folder selection and copies a redacted diagnostics report only when requested. Review shows which selected components are current or need installation, update or repair.
- Links to contributor visual examples in the HD Discord and explicitly credits Neil Mitchell / Lausudo for his edits and integration alongside the original contributors.
- **DBC edits are included** in Patch-Y, the optional maps, and the HD loading pack. See [DBC-CHANGELOG.md](DBC-CHANGELOG.md) and its hash-backed evidence. The accepted loading-screen check does not establish every raid visual in every edition.

[Full 1.5.0 notes](docs/RELEASE-1.5.0.md) · [Scope, credits and validation](docs/RAID-VISUAL-RELEASE.md). Download the current release from [GitHub Releases](https://github.com/CRSD-Lau/Lau-Setup/releases/latest).

---

# Setup 1.4.2 Wine launcher compatibility hotfix · Game 3.0.9

- Resolves [#36](https://github.com/CRSD-Lau/Lau-Setup/issues/36): the Linux launcher now accepts any parseable Wine and Wine Mono version rather than hard-blocking every version other than the exact tested pair.
- Wine 11.0 / Wine Mono 10.4.1 remains the validated baseline. Older or newer stable, development, distribution, and staging version strings continue with a terminal warning that reports both detected versions.
- A Wine Mono runtime installed in an older prefix but lacking registry version metadata warns and proceeds; only missing Mono or malformed Wine information stops before Lau Setup starts. Existing 64-bit-prefix, normal-user, path, process, storage, lock, and transaction checks are unchanged.
- Installer-only change. Game version remains `3.0.9`; **no DBC edits.**

See [1.4.2 hotfix notes](docs/RELEASE-1.4.2.md).

---

# Setup 1.4.1 installer-only hotfix · Game 3.0.9

- Supports installed `enGB`, `ptBR`, and `itIT` clients without editing `Config.wtf`, renaming client archives, or treating them as `enUS` clients.
- The catalog explicitly maps those three client locales to the tested English **visual** assets while retaining their own Patch-Q and optional map target paths. This is compatibility support only: it does not supply Portuguese or Italian translated game text.
- Existing nine localized game locales, all Patch-Y editions, game version `3.0.9`, and `/pyversion` remain unchanged.
- Installer-only change. **No DBC edits.**

See [1.4.1 hotfix notes](docs/RELEASE-1.4.1.md).

---

# Unreleased contributor infrastructure — Patch-Y source workflow

<!-- Author: Neil Mitchell; Creator: Neil Mitchell; Last Modified By: Neil Mitchell -->

- Added a public, hash-pinned manifest for every member in all six Patch-Y 3.0.9 editions.
- Added reviewable common/edition overlays and structured record-level DBC operations.
- Added required server targeting with distinct Warmane and WoW Circle profiles, realm-name evidence and explicit server-specific validation limits.
- Added fetch, inspect, build, verify and diff commands plus secret-free CI and a visual-change PR checklist.
- Generated baselines and candidate MPQs remain outside Git. Stable game payloads, installer behavior and DBC data are unchanged.

# Lau Setup 1.4.0 — September 14, 2026

<!-- Author: Neil Mitchell; Creator: Neil Mitchell; Last Modified By: Neil Mitchell -->

The stable release uses one [LauSetup.zip](https://github.com/CRSD-Lau/Lau-Setup/releases/latest/download/LauSetup.zip) for Windows and supported Linux/Wine. Extract the whole ZIP before starting. Windows opens LauSetup.exe; Linux uses LauSetup.sh with the existing supported Wine prefix.

## Your existing game, your choice of visuals

1. Close WoW. Click **Browse...** and choose the folder containing **WoW.exe**, not Data.
2. Click **Next**. Setup detects the game language and HD/Non-HD client. Interface language remains available on every step.
3. Choose your extras. Patch-Y is selected for the detected client. All extras start off: **Compatible WoW.exe + loading screens**, **Enhanced Consecration**, **New spell visuals** (existing HD models required), and **Upgrade maps and minimap**. Installed map upgrades are kept.
4. Click **Next**, review the folder, choices, Install/Keep existing states and download size, then click **Install upgrade**.
5. Wait for **Finished**, start WoW and use `/pyversion` to confirm **3.0.9 Lau**.

## What changed since stable 1.3.0

- Four-step wizard, manual/automatic language selection, clearer review and progress through download, staging, installation and verification.
- Approved dark layout with aligned controls, numbered steps and dividers, rounded folder field, placeholder and Browse button. Neil and Andre approved the visual candidate.
- Optional executable and loading screens share one checkbox. Off keeps both unchanged. Maps work independently.
- Maps combine Lau world/minimap textures with Trimitor WDM 2.4.5 dungeon/raid maps and its beta cave expansion, including required WDM/!Astrolabe support files.
- Unrelated and renamed duplicate patches remain in place. Empty Patch-V is backed up; nonempty Patch-V stays with a nonblocking compatibility warning.
- All six Patch-Y editions report 3.0.9 and are compacted for distribution, saving 58,774,086 bytes in total compared with 3.0.8. Setup does not compact player files or backups.


See [full release notes and validation](docs/RELEASE-1.4.0.md). No Patch-Y DBC edits; optional upstream map overrides are documented in DBC-CHANGELOG.md.

# Lau Setup 1.4.0-test4 — combined EXE and loading screens

One optional checkbox, off by default, now installs the compatible WoW.exe
and loading screens together. Off preserves both. Maps remain independent.
The review still explicitly lists whether each component is installed or kept.

# Lau Setup 1.4.0-test3 — map download correction

Test2 rejected the new map payload with “Unexpected download destination.”
The catalog and downloader now share one approved release-tag list. This
fix retains the restricted GitHub/CDN destinations and hash verification.
A real download through the application downloader is part of regression testing.
Extract the entire shared LauSetup.zip before starting. Extraction alone does
not fix the test2 bug. Game payloads and wizard options are unchanged.

# Historical 1.4.0 development scope (superseded by stable release)

- Restore 1.1.7-style handling of unrelated patches: no broad MPQ scan or automatic renamed-copy cleanup.
- Keep the Next/Back wizard, automatic and manual interface language, case-insensitive game locale detection, and separate installer/game version labels.
- Independent optional Consecration, WoW.exe, maps/minimaps, loading screens, and HD spell visuals.
- Merge Trimitor WDM dungeon/raid and cave maps into Lau's maps option, with required support addons. Loading screens are independent.
- Back up replaced files. Preserve unrelated patches, addons and personal settings; empty Patch-V is backed up, nonempty V stays with a warning.
- Keep one Windows/Linux LauSetup.zip. Patch-Y is now 3.0.9; the optional map pack adds upstream map DBC overrides. Cave maps are upstream beta.

This historical plan was superseded by stable 1.4.0. See [scope and validation](docs/RELEASE-1.4.0.md).

# Lau Setup 1.3.0 — automatic extra-patch backups

- Click Install upgrade as usual: recognized extra upgrade patches are backed up automatically and setup continues.
- Restore previous install returns those extra files as well as the managed files.
- Unknown readable patches stay in place. Unreadable archives, protected stock files and changed backups retain their safety checks.
- Game release remains 3.0.8. No DBC edits.

Player confirmation: an identical `patch-y.mpq` renamed to `patch-lau.mpq` was backed up automatically and Setup installed `patch-y.mpq` without errors or hard stops. This confirms install behavior on a real client; it is not a new game-payload change.

See [beginner steps](START-HERE.txt) and [1.3.0 release notes](docs/RELEASE-1.3.0.md).

# Lau Setup 1.2.1 — large MPQ compatibility fix

<!-- Author: Neil Mitchell; Creator: Neil Mitchell; Last Modified By: Neil Mitchell -->

Download and extract the latest **LauSetup.zip**. Windows opens **LauSetup.exe**; Linux/Wine uses **LauSetup.sh** with the existing supported environment. The game remains **3.0.8 Lau**. No DBC edits.

- Fixes the false unsupported-layout rejection of large classic MPQ hash tables, including the 524,288-entry archive supplied by Andre. Tables now stream in bounded chunks instead of using an arbitrary entry-count cap.
- Preserves bounds, malformed-entry, cancellation, timeout and known-patch conflict checks.
- Clarifies the warning to **Possible extra upgrade patch** in all ten interface languages. A file with its original download name can trigger this warning too; it is separate from the large-table bug.
- Installer update only: all 28 game assets and their hashes are unchanged.

See [beginner steps](START-HERE.txt) and [1.2.1 release notes](docs/RELEASE-1.2.1.md).

---

# Lau Setup 1.2.0 — shared download and interface languages

<!-- Author: Neil Mitchell; Creator: Neil Mitchell; Last Modified By: Neil Mitchell -->

> **First time installing?** Use [Start here](START-HERE.txt). Older entries below retain their original release instructions.

One `LauSetup.zip` includes the Windows executable, Linux/Wine safety launcher and bundled translations. The interface detects the system language, offers ten languages including Brazilian Portuguese, and remembers a manual selection. Changing interface language preserves the selected client and options. WoW's detected locale still controls game patch selection.

The current release publishes only `LauSetup.zip` as an installer download; the duplicate Wine ZIP and standalone EXE assets were removed. Primary guides now begin with exact numbered Windows and separate Linux/Wine steps, folder selection, option meanings and recovery help. All 27 localized primary guides include current beginner steps.

Documentation follow-up: the website now has one shared download card. Current guides include plain-language setup and recovery FAQs; historical hotfix details remain below. This documentation update does not change the installer binary or game files.

Linux prerequisites remain unchanged. Game release 3.0.8, its nine game locales, all 28 game assets and their hashes remain unchanged; no DBC edits. Validation passed 62 Windows and 62 Wine regression groups, 50 Windows and 21 normal-user Wine interface states, 185 translation keys across ten languages, and 31 package, translation, and host tests. See [1.2.0 release notes](docs/RELEASE-1.2.0.md) and [shared-package guide](docs/UNIVERSAL-INSTALLER.md).

---

# Lau Setup 1.1.8 Hotfix — renamed-patch checks

Setup 1.1.8 Hotfix checks active root and client-locale MPQs for renamed Patch-Y markers and exact copies of catalog patches before downloading and again before installation. A possible conflict or unreadable/unsupported archive stops installation with its filename; setup does not delete it. Keep a backup and resolve the named archive outside Data before retrying. Expected Q/M/S/Y placements and disabled files are excluded. Game files remain 3.0.8; no DBC edits.

Windows and Wine each passed 60 regression groups, including 108 locale/edition/map plans, renamed/malformed archives, cancellation, a conflict introduced during staging, interrupted operations and exact rollback. Fresh release payloads passed on/off/on and stacked rollback on both platforms. The raw Patch-Y ZIP, game executable and DBC bytes are unchanged. See [scan coverage and limits](docs/MPQ-SCANNING.md).

---

# Lau Setup 1.1.7 Hotfix - Patch-S re-enable cleanup

- Re-enabling New spell visuals reuses a disabled Patch-S when its SHA-256 and size match the selected release, avoiding that download.
- The plain disabled copy moves into the verified transaction backup outside Data, even if active Patch-S already matches. Different disabled files remain recoverable through Restore previous install.
- Applies to root and active-locale Patch-S. Off still uses the plain `.mpq.disabled` filename. Existing hash-suffixed archives are left intact.
- Game payloads remain 3.0.8 Lau. Windows and Wine each passed 50 regression groups, real-file on/off/on switching and exact rollback.

---

# Lau Setup 1.1.6 Hotfix - Switch options with existing disabled Patch-S

Fixes the 1.1.5 message "A different disabled Patch-S already exists" when turning New spell visuals off after an earlier install.

Setup keeps both files automatically. The current S file always becomes `.mpq.disabled`. If a different older disabled copy is already there, Setup first preserves that older copy as `.mpq.disabled.<12-character hash>`. An identical saved copy is reused. Both versions are retained. A hash-named copy whose contents do not match the older file being preserved still stops the operation for inspection.

This applies to root and active-locale S files, including the sequence **all three flags on -> New spell visuals off**, repeated switches and rollback. The map choice is retained.

Download the new EXE or Wine ZIP and retry your selection. You do not need to delete or rename the existing disabled copy to resolve the ordinary collision shown by 1.1.5.

To undo the full install, use **Restore previous install**. To manually re-enable a saved S file, close WoW and remove `.disabled` and any following hash, restoring its original `.mpq` filename. Never overwrite a different active file. Manual changes can stop managed rollback on file drift; keep your backups. Files removed by installers before 1.1.5 still need recovery through their backups.

Game release remains **3.0.8 Lau** and every game payload is unchanged. All 90-degree cones, meteor-fire radius and Coldflame are preserved.

Windows and Wine checks include 46 regression groups, all nine locales, existing disabled files, repeated on/off switches, tampered-copy protection, interruption recovery and exact rollback. Fresh public downloads are tested with real On/Off release files and an older disabled copy present. This is installer validation, not new in-game encounter validation.

[Raw six-edition Patch-Y ZIP](https://github.com/CRSD-Lau/Lau-Setup/releases/download/v1.1.4/Lau-Patch-Y-3.0.8-All-Editions.zip)

[Installation help and changelog](https://wrath-multilingual-hd.vercel.app/#changelog)

Author / Creator / Last Modified By: Neil Mitchell

---

# Lau Setup 1.1.5 Hotfix - Keep disabled Patch-S files

Turning off **New spell visuals** now preserves the root and active-locale Patch-S files beside their original locations as `.mpq.disabled`, rather than leaving them only in installer backups. Their bytes are verified before and after the change. WoW does not load the disabled filename.

- A different existing `.disabled` copy blocks the install; it is never overwritten.
- An identical disabled copy is reused and preserved.
- Turning the option on installs the selected release's active S files and keeps disabled copies.
- Repeat installs, rollback and interruption recovery cover both active and disabled paths.

To re-enable a disabled file manually, close WoW and remove only the `.disabled` suffix. Do not overwrite a different active file. To undo the complete Lau installation, use **Restore previous install**; deleting only Patch-Y does not undo Q/M/executable or other changes. Manual file changes can cause managed rollback to stop on drift, so keep the backups.

**Already affected by an older installer?** This update does not automatically extract old backups. Use Restore previous install to recover those files, working backwards through any stacked installs, before reinstalling with the new setup. Keep LauSetupBackups.

Game release remains **3.0.8 Lau**. All MPQs are unchanged: 90-degree breaths/Slime Spray, approved +50% Halion meteor-fire radius and Coldflame are preserved. Download the new EXE or Wine ZIP for the installer fix.

Windows and Wine validation is included in VALIDATION.json. Tests cover all nine locales, disabled-copy collisions, on/off transitions, repeated installation, interruption at every move/restore step, file drift and exact rollback. The fix does not claim new in-game encounter validation.

[Raw six-edition Patch-Y ZIP (unchanged 3.0.8)](https://github.com/CRSD-Lau/Lau-Setup/releases/download/v1.1.4/Lau-Patch-Y-3.0.8-All-Editions.zip)

[Installation help and changelog](https://wrath-multilingual-hd.vercel.app/#changelog)

Author / Creator / Last Modified By: Neil Mitchell

---

# Lau Setup 1.1.4 · Game release 3.0.8 Lau

## All breath and Slime Spray warnings are now 90°

Following Warmane tester confirmation, Halion (both realms), Saviana Ragefire, Sartharion, ICC Rimefang and Rotface Slime Spray now use **90° total cones**, matching Sindragosa's existing 90° warning. This applies to all six editions and nine client languages, including the existing normal/heroic spell mappings.

Only cone width changes. Range, animation timing, native spell effects and spell tables are preserved. The approved 50% larger Halion meteor-fire radius, light blue Coldflame, colors and Consecration are unchanged. These are visual warning buffers; server damage and mechanics are unchanged. Uneven terrain can still clip flat cones.

## Updating

Download **LauSetup.exe** or **LauSetup-Wine.zip** from this release first. Close WoW, select the same client and visuals, then click **Install upgrade**. Old installers retain their old catalogs. Check `/pyversion` for **3.0.8 Lau**.

Setup verifies actual SHA-256 hashes, so previous releases and even one-byte changes with unchanged size and timestamp are detected. Only exact current files count as already installed. Backups and Restore previous install remain available.

Windows requires .NET Framework 4.8. Wine users extract all four files and run `LauSetup.sh` as a normal user with the supported existing Wine/Mono prefix. Runtime installers are not bundled.

## Validation

See VALIDATION.json for Windows and Wine regression, six-edition upgrades from 3.0.7, repeat detection, one-byte checks, rollback and public-download checks. Geometry checks verify 90° cones, preserved range, valid bounds and triangle winding in every edition. Exactly eleven existing archive members change: five models, their five skins and the version TOC. All other members are byte-identical to 3.0.7.

The width decision follows reported Warmane testing. This release is not an every-encounter or exact server-boundary certification.

[Website changelog and installation help](https://wrath-multilingual-hd.vercel.app/#changelog)

Author / Creator / Last Modified By: Neil Mitchell

---

# Lau Setup 1.1.3 · Game release 3.0.7 Lau

## Larger Halion meteor-fire warnings

Promotes tester-approved **test v2**: Halion's red ground-marker radius is **50% larger than release 3.0.6**, around trails and landing fire. Test v3 is not included. Coldflame, colors, animation tracks, native flames, Consecration and the Sindragosa/Rotface cones are unchanged. All six editions and nine client languages are supported.

The tester confirmed v2 after correcting an unupdated patch. This is a visual warning buffer, not a change to server damage or a certification of every position or encounter.

## Update with the new installer

Download **LauSetup.exe** or **LauSetup-Wine.zip** from this release first. Close WoW, select the same client and visuals, then click **Install upgrade**. Old installers retain old catalogs. `/pyversion` reports **3.0.7 Lau**.

Existing 3.0.6 and test v2 users receive the update. Setup compares actual file hashes, including one-byte changes with unchanged size and timestamp; only exact current files count as already installed. Backups and Restore previous install remain available.

Windows requires .NET Framework 4.8. Wine users extract all four files and run `LauSetup.sh` as a normal user with the supported existing Wine/Mono prefix. No runtime installers are bundled.

## Validation

Windows and Wine installer regression, six-edition upgrades, repeat detection, one-byte checks, rollback and public-download checks are recorded in VALIDATION.json. The Halion models and skins are byte-identical to test v2. Only their geometry/bounds and the version TOC differ from 3.0.6; Coldflame and other archive members are unchanged.

[Website changelog and installation help](https://wrath-multilingual-hd.vercel.app/#changelog)

Author / Creator / Last Modified By: Neil Mitchell

---

# Lau Setup 1.1.2 · Game release 3.0.6 Lau

## Blue Coldflame, red meteor fire

- **Marrowgar Coldflame:** light blue circles with the existing inward glow and clockwise animation, including heroic.
- **Halion meteor fire:** fire red circles around trails and landing fire with the existing clockwise animation.
- All six HD/Non-HD editions and nine client languages. Native flames, durations, Consecration choices and the 90° Sindragosa / 60° Rotface cones are unchanged.

[Animated color previews and full changelog](https://wrath-multilingual-hd.vercel.app/#changelog). The previews are illustrative mockups, not in-game recordings. Server damage and mechanics are unchanged; warning edges remain visual buffers.

## Already installed? Download the new installer first

Download **LauSetup.exe** or **LauSetup-Wine.zip** from this release. Close WoW, choose the same folder and visual settings, then click **Install upgrade**. Old downloaded installers keep their old embedded catalog.

Setup hashes the actual files. Older 3.0.5 files are replaced; even a one-byte change with identical file size and timestamp is detected. Only exact new files are treated as already installed. `/pyversion` reports **3.0.6 Lau**. Backups and Restore previous install remain available.

Wine users: extract all four files together and run `LauSetup.sh` as your normal user with your existing 64-bit Wine 11.0 / Mono 10.4.1 prefix. Python 3.9+ and local Linux storage are required. Windows needs .NET Framework 4.8. Runtimes are not bundled.

## Fresh verification on Windows and Wine

- 38 regression groups per platform, including 108 locale/edition/map plans each.
- All six actual 3.0.5-to-3.0.6 upgrades, repeat no-op installs and exact rollback on both platforms.
- One-byte same-size/same-timestamp changes detected and repaired independently in root and locale Y on both platforms.
- Anonymous GitHub payload downloads, actual core installations and rollback on Windows and Wine.
- 15 Linux host-safety tests and the exact four-file Wine launcher under a normal user; Windows form render checked.
- Three marker M2 texture references and the version TOC changed per edition; two color textures added. All other members preserved byte for byte.

These installer checks do not certify every Linux distribution or every in-game encounter. The executable remains unsigned. Detailed evidence, checksums and source are attached.

Author / Creator / Last Modified By: Neil Mitchell

---

# Lau Setup 1.1.1 · Game release 3.0.5 Lau

## Wider raid warnings

- Sindragosa Frost Breath: **75° → 90° total** (7.5° extra per side).
- Rotface Slime Spray: **25° → 60° total** (17.5° extra per side).
- Applied to all six HD/Non-HD editions and available with all nine client locales. Other indicators, Consecration settings, localized tables and artwork are unchanged.

These are buffered visual warnings informed by Warmane raid footage and spell-hit logs. They do not change server damage or mechanics, or claim an exact damage boundary.

## Updating an existing installation

Download the new **LauSetup.exe** or **LauSetup-Wine.zip** first. Close WoW, select the same folder and visual choices, then click **Install upgrade**. The installer compares actual file hashes: older 3.0.4 patches are replaced, while an exact 3.0.5 install is reported as already installed. `/pyversion` reports **3.0.5 Lau** after updating. Old downloaded installers retain their old catalog.

Windows and Wine downloads include the same rebuilt setup executable. For Wine, extract all four files together and use `LauSetup.sh` as described in the included README. Existing runtime requirements are unchanged.

## Verification

All 38 Windows regression groups passed, including 108 locale/edition/map plans. All six editions passed actual 3.0.4-to-3.0.5 upgrade, repeat-install and exact rollback checks. New payloads passed anonymous download/hash checks; an isolated core installation from GitHub and rollback passed. Each edition preserves every member except four model/geometry files and the version TOC.

Wine launcher code is unchanged and the ZIP contains the exact rebuilt EXE. Earlier Wine 11.0 / Mono 10.4.1 runtime evidence is retained; fresh Wine execution was unavailable because the Docker engine did not start. New cone geometry is statically verified, not newly certified in-game.

Download checksums, source and the detailed validation report are attached. Keep `LauSetupBackups` for recovery.

Author / Creator / Last Modified By: Neil Mitchell
