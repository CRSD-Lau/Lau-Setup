# Compatibility and support evidence: December 21, 2026

Author: Neil Mitchell
Creator: Neil Mitchell
Last Modified By: Neil Mitchell

This handoff covers issues [#10](https://github.com/CRSD-Lau/Lau-Setup/issues/10), [#14](https://github.com/CRSD-Lau/Lau-Setup/issues/14), [#46](https://github.com/CRSD-Lau/Lau-Setup/issues/46), [#49](https://github.com/CRSD-Lau/Lau-Setup/issues/49) and [#50](https://github.com/CRSD-Lau/Lau-Setup/issues/50). Source inspection started at `5ed8522`. No game/client was accessed, no installer was run on a client, and no release or compatibility certification was made.

## Automated Windows regression gate

Run `tools/test.ps1 -CompatibilityOnly` in a Windows checkout. If TEMP is deeply
nested, pass `-FixtureDirectory <new-short-temporary-path>` (maximum 70
characters). CI uses a new runner-temporary folder independent of checkout depth.
The focused mode
uses one generated inert build-12340 x86 fixture (never launched), and exercises
long paths and interruption/rollback, redacted failure diagnostics, client locale
selection, and generic/dedicated catalog profile switching. The public-repository
Windows CI runs this gate for installer and fixture changes, without using or
downloading game assets, private files, releases or account data. Results do not
replace real affected OneDrive, Fedora/Steam, or live gameplay acceptance.

## Project Reforged: #50

The upstream [module/download page](https://projectreforged.github.io/wotlk/downloads/) and [current release page](https://projectreforged.github.io/wotlk/) were checked on December 21, 2026. The release page identifies v1.7.2. The module names overlap with Lau's files.

| Component | Project Reforged | Lau Setup assumption |
| --- | --- | --- |
| Model recognition | Patch-A has HD and SD choices | `Client.Inspect` identifies HD through the legacy root/localized Patch-F pair |
| Patch-S | Audio; standard variant needs Patch-M, standalone variant does not | New-spell assets; disabled when those visuals are off |
| Patch-M | Maps and loading artwork | Lau-managed optional map payload |
| Patch-P | Spell effects | Cannot infer compatibility from its filename |
| Executable | Upstream requires its patcher configuration | Optional Lau executable replacement needs a separate compatibility comparison |

Lau's name-only ownership assumptions explain why adding `patch-A.mpq` to HD detection would be insufficient. In particular, A also has an SD variant; S and M have different meanings. No speculative detection rule, archive rename or replacement was added.

**Already available:** the requested manual-download alternative exists in the [3.1.0 release](https://github.com/CRSD-Lau/Lau-Setup/releases/tag/payload-3.1.0), with three standalone Patch-Y ZIPs and checksums. The asset listing was checked live. This is not proof that any edition works with Reforged. Do not use the generic manual guide's Patch-S steps on a Reforged audio patch, or assume its legacy HD model requirement is met.

To evaluate a combination, provide the exact Reforged version, selected modules (especially A HD/SD and S standard/standalone), locale and intended Lau options. A compatible plan needs isolated archive-member comparison, explicit file ownership, executable preservation, install/restore tests and manual gameplay checks. Upstream [public-use terms](https://projectreforged.github.io/wotlk/terms.html) require contact before public use and exclude certain contributor models from redistribution outside the official page. No upstream assets were downloaded, bundled or republished here.

## Portuguese game support: #14

Portuguese support has three separate parts.

1. Brazilian Portuguese installer/documentation text already exists.
2. Since Setup 1.4.1, installed `ptBR` clients can receive the verified English visual layer while retaining their configured client locale. `build/catalog.json` maps `ptBR` to `enUS`; see [the 1.4.1 scope and validation boundary](RELEASE-1.4.1.md).
3. The [installer source](CLIENT-LOCALE-DETECTION.md) now resolves an explicit `localeUI` first and leaves the server locale unchanged. Portuguese game translation and compatibility with Trimitor’s alternate executable still need validation. The release catalog has no Portuguese visual-text payload.

The [public multi-locale proxy README at commit 8779c9d](https://github.com/Mapache-Warmane2077/WoW335aMultiLocaleProxy/blob/8779c9d0870fe463ef3a4db638185db2c1661e35/README_EN.md) describes a `dinput8.dll` approach using `SET locale` and explicitly supplies no translations or language packs. It is not evidence that Trimitor's `localeUI`/`wow_experimental.exe` package is compatible. No proxy was installed or adopted.

The next input is a direct download link to the exact original Trimitor package and its version, or a permitted copy for isolated inspection. Keep the original release attribution and distinguish the community HD conversion. Then record hashes/layout, whether locale and localeUI differ, executable compatibility, asset/DBC differences and exact rollback. A fluent Portuguese reader and a representative Windows/Wine client are still needed for gameplay acceptance. Do not enable Portuguese game assets by merely changing the catalog mapping.

## Fedora/Steam first screen: #46

Merged source changes preserve the validated expanded Wine prefix, reject ambiguous Steam-prefix fallback, and retain safe exception metadata in copied diagnostics. These are source changes, not evidence that the affected Fedora failure is reproduced or that a published ZIP includes them. Record the exact installer version used.

The following details will help reproduce the failure.

```text
Fedora version:
Steam compatibility tool / Proton version:
Lau Setup version that fails:
Older version that works:
Which button/control fails, and is the rest of the window responsive?
Copy diagnostics text (review before sharing):
Launcher terminal error lines, with private paths redacted:
Does the launch explicitly select the existing game prefix? yes / no / unsure
```

Do not request an environment dump, account folder, credentials or the entire game. The acceptance gate remains a reproduced Fedora/Steam run progressing through the normal installer flow while retaining its existing prefix. Windows compilation and host-unit tests do not certify Proton support.

## OneDrive preparation failure: #49

An isolated long-path test exposed a Windows backup failure. The old installer could exceed the path limit during staging and hit it again during cleanup. The updated source shortens new transaction names and checks the required path lengths before installing. Existing backup records retain their original layout. This reproduces a separate path-length fault. It does not identify the cause of the reported folder-selection failure.

The [issue](https://github.com/CRSD-Lau/Lau-Setup/issues/49) already records a successful synthetic install, verify and restore in a OneDrive-managed Windows folder. Thus OneDrive alone is not an established cause. Reparse-point checks, cloud availability, permissions and path length remain hypotheses. New diagnostic fields preserve the failure stage, category, HRESULT and network status without changing file protections; older published versions may not include them.

The following details will help reproduce the failure.

```text
Windows version/build:
Lau Setup version:
Copy diagnostics text (review before sharing):
Are the game files fully available locally? yes / no / unsure
Is Desktop redirected through OneDrive? yes / no / unsure
Did the same client files work outside OneDrive with the same Setup version?
```

The reported move-to-drive-root workaround is not a verified fix. Do not remove link protections or label every OneDrive folder unsupported. A controlled affected-versus-local comparison remains necessary.

## Native-language review: #10

Run `python tools/prepare_translation_review.py` to prepare nine offline comparison packets covering the three primary guides (27 document pairs). Open `reports/native-review/index.html`. The manifest records the source revision, input-change status, exact source/translation hashes and automatic-integrity status. Packets escape embedded markup and make no provider requests. They do not edit translations or mark human reviews complete.

At the initial check, all 27 primary translated documents failed the current automatic-integrity freshness comparison. This does not prove every sentence is wrong; it means current-source coverage cannot be certified. The existing localized notices must not be confused with freshly regenerated full bodies. Review against current English and record the exact snapshot.

Use the [review matrix and correction template](TRANSLATION-REVIEW.md). One fluent reviewer can start with one language/document; all nine languages remain explicitly unreviewed until named reviewers provide scoped results. Accepted wording belongs in the English source or the existing `tools/translation-locales.json` glossary/translation workflow so regeneration preserves it. Do not silently overwrite generated pages or manufacture native-reader sign-off.
