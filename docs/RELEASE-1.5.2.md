# Lau Setup 1.5.2 / Game 3.1.0

<!-- Author: Neil Mitchell; Creator: Neil Mitchell; Last Modified By: Neil Mitchell -->

This installer-only update improves compatibility and diagnostics while retaining the released Patch-Y 3.1.0 game files.

- Use the validated Wine prefix directly and reject ambiguous Steam compatibility contexts instead of silently switching prefixes. Steam/Proton itself remains unverified.
- Include the privacy-safe failure stage, exception category, HRESULT and network status when copying diagnostics.
- Check Windows transaction paths before installing and shorten new transaction IDs; existing backups keep their layout.
- Resolve explicit client `localeUI` before `locale` without modifying `Config.wtf` or the server language. This is not a new Portuguese game translation.
- Add catalog-pinned server-profile selection, repair, switch and rollback. There are no validated dedicated profiles in the public catalog, so the selector stays hidden and generic visual behavior remains unchanged.

## DBC changes

**No DBC edits.** Game 3.1.0, all game executable, MPQ, model, texture, map, loading-screen and addon bytes are unchanged. The [three standalone Patch-Y ZIPs, manifest and checksums](https://github.com/CRSD-Lau/Lau-Setup/releases/tag/payload-3.1.0) stay the same. See [DBC-CHANGELOG.md](../DBC-CHANGELOG.md).

## Validation and limitations

The installer candidate passed 94/94 Windows transaction and safety tests, 50/50 Windows UI previews (ten languages), 96/97 platform-neutral Python tests (one optional archive integration skip), 25/25 Linux-native host tests and 21 normal-user packaged previews each on Wine 9.0 and the documented Wine 11.0 / Mono 10.4.1 baseline. Exact CI package hashes and localization preference checks are recorded in the [candidate validation evidence](VALIDATION-1.5.2-CANDIDATE.json). The final release's exact artifact hashes and final-source checks belong in `VALIDATION.json` and `SHA256SUMS.txt` alongside the GitHub release.

The installer is unsigned. The affected-user OneDrive and Fedora/Steam reports remain unreproduced. Dedicated server visual assets, the reported Consecration appearance, Portuguese-language gameplay and native-speaker language review remain open where evidence is missing. These tests do not certify every Wine configuration or game encounter.

Download and extract the complete `LauSetup.zip`, close WoW, select the directory containing `WoW.exe`, and follow the prompts. Wine users should use the included `LauSetup.sh` and an existing local 64-bit prefix. Keep `LauSetupBackups` for exact restore. See [the start guide](../START-HERE.txt), [Wine requirements](../wine/README.txt) and [known limitations](../KNOWN-LIMITATIONS.md).

If an installer regression is discovered, the previous [1.5.1 installer](https://github.com/CRSD-Lau/Lau-Setup/releases/tag/v1.5.1) remains available. Preserve recovery data and use Restore previous install when needed before reinstalling.

Community visual credits: Neil Mitchell / Lau / Lausudo for the Lau edits and integration; Suppository and the listed source contributors for original visuals; Andre for the Halion restoration.
