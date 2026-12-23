# Lau Setup 1.5.2 installer-only candidate / Game 3.1.0

<!-- Author: Neil Mitchell; Creator: Neil Mitchell; Last Modified By: Neil Mitchell -->

This unpublished candidate includes the merged installer changes since 1.5.1:

- Preserve the validated, expanded Wine prefix when launching and reject ambiguous Steam compatibility contexts rather than switching prefixes. Steam/Proton support remains unverified.
- Retain a privacy-safe failure stage, exception category, HRESULT and network status in copied diagnostics.
- Preflight Windows transaction paths and shorten new transaction IDs, preserving existing backup layout.
- Resolve an explicit `localeUI` before server `locale` without rewriting client settings. Existing visual-asset fallback is not a Portuguese game translation.
- Support catalog-pinned server-profile selection, repair, switch and rollback. The current catalog has no validated dedicated server archives, so the selector stays hidden and the generic shared visual behavior remains unchanged.
- Add focused Windows CI and Wine host checks.

Game release 3.1.0, all game executable, DBC, MPQ, models, textures, maps, loading screens and manual Patch-Y assets are unchanged. No DBC edits. No dedicated WoW Circle timing, radius, texture enhancement or Portuguese-language payload has been certified. The affected OneDrive/Fedora/Steam reports remain unreproduced.

## Validation and publication boundary

- 94/94 full Windows installer cases passed with the fresh, SHA-verified released executable fixture; the game executable was never executed.
- 50/50 exact packaged Windows candidate UI previews passed across ten languages, with no clipped text or preference changes.
- 97 platform-neutral Python tests ran: 96 passed and one optional archive integration test was skipped. Translation parity covers 234 keys in ten languages.
- All three manual Patch-Y ZIP digests and sizes, manifest and checksum digests match the previously validated 3.1.0 release.
- The latest verified Wine host CI had 25/25 passing tests. Normal-user packaged Wine runtime validation is still pending; local Docker was offline and WSL unavailable. This does not establish the affected Fedora/Steam runtime.

Candidate evidence: [VALIDATION-1.5.2-CANDIDATE.json](VALIDATION-1.5.2-CANDIDATE.json). No public release, upload or website update is implied. Before publication, complete the remaining supported Wine runtime check, merge reviewed version/docs, rebuild exact merged source and verify package/source hashes and public download readback. Use the verified 1.5.1 release if a candidate regression is discovered, and preserve recovery data under LauSetupBackups; use Restore previous install when needed before changing profile or reinstalling.

The installer is unsigned. Only isolated fixture and package verification is authorized here; game data and production settings remain untouched.
