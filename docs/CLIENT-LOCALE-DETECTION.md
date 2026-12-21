<!-- Author: Neil Mitchell | Creator: Neil Mitchell | Last Modified By: Neil Mitchell -->
# Client locale detection

`Client.Inspect` reads the existing client's `WTF/Config.wtf`. An explicit
`localeUI` selects the active client language. Otherwise the existing `locale`
setting selects it. If neither setting is present, inspection still requires
exactly one supported on-disk language archive before inferring a language.

Inspection canonicalizes the selected locale through `Catalog.ClientLocales`.
It requires that locale's `Data/<locale>/locale-<locale>.mpq` file. A declared
catalog visual fallback selects the existing visual assets while installation
paths retain the active client locale. HD detection checks the model companion
for that same active locale.

Duplicate `locale` or `localeUI` declarations are rejected, including repeated
identical values. Malformed declarations are rejected even when another valid
setting exists. An unsupported or missing explicit UI locale fails inspection.
It cannot silently fall back to the server locale or another installed folder.

Inspection leaves Config.wtf and every client file unchanged. The separate
server-language value is preserved. This change adds no translations, catalog
locales, payloads, DBC edits or executable support.

## Isolated verification

Run `tools/test.ps1 -ClientLocaleOnly` on Windows. It compiles an inert x86
executable with synthetic version metadata and copies it into isolated fixture
folders. The executable is never launched. This focused mode does not create
windows or invoke the installer UI, use a real game client or contact a server.

The five test groups cover all nine legacy asset locales, different client and
server languages, setting order and casing, UI-only configuration, declared
visual fallback mappings, duplicate/malformed/unsupported settings, missing and
ambiguous files, correct HD companion selection and unchanged file hashes.
The ordinary full test suite also includes these groups. Test reports include
Neil Mitchell author, creator and modifier metadata.

## Remaining Portuguese game-support work

This resolves the configuration-selection subtask in
[issue 14](https://github.com/CRSD-Lau/Lau-Setup/issues/14).
It does not establish that Trimitor's package uses this exact file layout or
that its alternate executable is compatible with Lau's executable changes.
The existing version and PE checks remain in place and provide no new
compatibility proof for `wow_experimental.exe` or any DLL.

The original upstream package, version, hashes, credits and dependencies still
need isolated inspection. Portuguese payload reconciliation, supported executable
hashes, exact rollback, Windows and Wine acceptance, and Portuguese-reader review
remain required before claiming Portuguese game-language support.
