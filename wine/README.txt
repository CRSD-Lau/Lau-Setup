Lau Setup 1.5.2 / Game 3.1.0 Lau
Author / Creator / Last Modified By: Neil Mitchell

Patch-Y 3.1.0 includes the approved raid effects and standard Consecration; optional maps correct the Caverns table conflict. This package contains one LauSetup folder with
exactly LauSetup.exe, LauSetup.sh, lau_wine.py, lau-languages.json and this
README.txt. Keep those five files together after extraction.
The small shared installer downloads only the selected game assets and verifies their hashes.
This release includes raid-tested Patch-Y visuals, the confirmed Caverns of Time map correction, and 77 new HD 16:9 loading backgrounds. Eight loading scenes retain their original artwork and may show side bars. Restored Halion tank marks and every HD original-spells/SD encounter combination still need targeted in-game checks. Automated installer tests use disposable fixtures and do not replace gameplay validation. See the published release notes and VALIDATION.json for the exact tested environments.

## Start here on Windows

You need Windows 10/11 and your existing WoW 3.3.5a game (build 12340).
This ZIP is an upgrade, not the complete game.

1. Close WoW completely.
2. If you have not already done so, right-click LauSetup.zip, choose Extract
   All, and open the extracted LauSetup folder.
3. Double-click LauSetup.exe. Its File Explorer type is Application.
4. Click Browse... and select the game folder containing WoW.exe,
   then click Next. Do not select Data or a launcher folder.
5. Your visuals shows a fixed Patch-Y HD or Patch-Y Non-HD selection based
   on your client. Enhanced Consecration is included as standard. Optional extras start off. Choose New spell visuals for upgraded spells (HD only),
   or Upgrade maps and minimap for Lau maps plus Trimitor dungeon, raid and
   cave maps (cave expansion is upstream beta). WDM support addons are included.
   Compatible WoW.exe + loading screens is one checkbox, off by default.
   Maps do not require this checkbox. Recognized Lau map packs stay selected for update or repair.
   Click Next.
6. Review Your choices: Patch-Y (Lau’s version), followed by each enabled
   extra. The review also lists WoW.exe, Patch-Q artwork, matching language
   patches, download size and automatic backups. Back lets you make changes.
7. Click Install upgrade and wait for Finished, then click Finish. Start WoW
   and type /pyversion to check 3.1.0 Lau. If your selection is already
   installed, click Finish; no game-file changes are needed.

Interface language stays at the top of every step. Choose your language if
Automatic detects it incorrectly. Your manual choice is remembered; choose
Automatic to follow your system again. This changes setup text, not the game.
Next does not download or change game files. Install upgrade performs the update.

Already installed means your selected files match this release; no game update
is needed. To undo an installation, close WoW, reopen Lau Setup, choose the
same game folder and click Restore previous install. Keep LauSetupBackups.

Cannot find the app? Open the extracted folder, not the ZIP. If setup rejects
a folder, find the one containing WoW.exe. If .NET is missing, use the Microsoft
.NET Framework 4.8 prompt and then reopen setup.

Setup follows your system language. Interface language lets you select and
save another language; Automatic follows your computer again. This changes
setup text only, not your game's language or files.

## Start here on Linux / Wine

1. Download `LauSetup.zip` and extract it. Keep the five files in its
   `LauSetup/` folder together.
2. Before starting, use an existing WoW 3.3.5a build 12340 client on local
   Linux storage, and close every WoW instance in every Wine prefix.
3. Your existing environment must have a parseable Wine version, installed
   Wine Mono, a 64-bit prefix, Python 3.9+, and the fonts listed below. Wine
   11.0 / Wine Mono 10.4.1 is the validated baseline; any other parseable
   Wine or Mono version starts with a warning. Lau Setup does not create or
   repair these prerequisites.
4. In the extracted `LauSetup` folder, run:

   WINEPREFIX="/absolute/path/to/your/existing/prefix" sh LauSetup.sh

   Replace the example path with your existing Wine prefix path.
   If Steam supplies STEAM_COMPAT_DATA_PATH, WINEPREFIX must still be set
   explicitly to the existing game prefix. Setup stops rather than silently
   falling back to ~/.wine. This does not certify Steam/Proton support.
   Setup passes the validated, expanded prefix path to its Wine child.

5. Follow the same Game folder → Your visuals → Review → Finished wizard
   above. Use Next between steps; Install upgrade begins the update.
6. Start WoW and type `/pyversion`. To undo an installation, close WoW, reopen
   setup with the same game folder, and choose **Restore previous install**.

Linux requirements and limits
- A parseable Wine version, an existing 64-bit prefix, and installed Wine
  Mono. Wine 11.0 / Wine Mono 10.4.1 is the tested baseline; other versions
  are allowed but not yet certified and print a warning. If an older prefix
  exposes Mono without a version, setup warns and continues; a missing Mono or
  unreadable Wine version stops before Lau Setup starts.
- Python 3.9+ for the standard-library host safety helper.
- Liberation Sans or DejaVu Sans and Wine's complete font package for controls.
- Korean and Chinese interface text needs Wine-visible Noto Sans CJK fonts
  (`fonts-noto-cjk` on typical Debian/Ubuntu systems). Lau Setup auto-selects
  them when available and never installs fonts or other prerequisites.
- Local Linux storage, ordinary host process visibility, and a normal user;
  never sudo/root. Network shares, Windows-mounted drives, symlinked paths,
  hardlinks, ambiguous casing, and process-hiding sandboxes are rejected.
- The prefix may contain the 32-bit game client. Lau Setup never creates,
  converts, or upgrades the prefix; changes its Wine/Mono/DXVK runtime or
  registry configuration; or changes a game launcher. The application stores
  its saved interface-language choice only in that Wine user's app data.
  Proton, Lutris and macOS are not supported.

Always use LauSetup.sh on Linux. Starting LauSetup.exe directly under Wine
refuses client operations because it lacks the host path, process, and
cross-prefix lock guard. Keep WoW closed until Setup completes. The guard
reduces races but cannot stop another program launched afterward.

If the launcher cannot start, confirm that `LauSetup.exe`, `lau_wine.py`, and
`lau-languages.json` are still in the extracted `LauSetup` folder. If it says
WoW is running, close every WoW instance in every prefix and retry. If it
rejects your game folder, select the folder that directly contains `WoW.exe`.
If it reports missing matching language files, use the fully installed locale
already active in that client; changing configuration does not add a game
language pack. If an interrupted install needs restoring, choose the same
client folder and select **Restore previous install**. Keep
`LauSetupBackups`; if restore stops because another update changed a named game
file, keep all files and backups. Report the exact message, filename, and a
screenshot at https://github.com/CRSD-Lau/Lau-Setup/issues/new/choose; do not
delete or force-replace files to bypass the check.

Before Setup replaces or moves an existing game file, it preserves the
original automatically. Keep LauSetupBackups; Restore previous install
puts the originals back. Unrelated files stay in place.

Setup leaves unrelated MPQs alone and does not parse them for conflicts. If you rename patch-y.mpq to patch-lau.mpq, that copy stays in place; manage renamed duplicates yourself. Setup backs up files it replaces. Empty Data\patch-v.mpq is the only additional automatic cleanup; nonempty V stays with a warning.

Cannot safely check patch? Download the latest setup; 1.2.1 fixed the old
large-table restriction. If it still stops, keep the archive and backups and
report the exact message and filename through the link above.

Interface language
The interface has ten languages: English (US), German, French, Spanish
(Spain), Spanish (Mexico), Portuguese (Brazil), Korean, Russian, Simplified
Chinese and Traditional Chinese. On Linux it follows LC_ALL, then LC_MESSAGES,
then LANG; GNU LANGUAGE supplies a preferred list only when that category is
not C or POSIX. A missing category is treated as C. Use
`sh LauSetup.sh --language fr-FR` to select and save that manual choice. Use
`sh LauSetup.sh --language auto` to save Automatic and return to the host/system
language. The launcher passes only validated argv and does not
write Wine registry settings; LauSetup.exe owns the saved preference in Wine
user app data.
All ten interface languages are bundled, but fluent human review remains the
limit for translation quality.

Interface language is separate from game locale. The nine unchanged supported
game locales are enUS, deDE, frFR, esES, esMX, koKR, ruRU, zhCN and zhTW.

Historical Setup 1.3.0 passed all 76 Wine regression groups, including large MPQ tables,
conflict detection and rollback. See VALIDATION.json on the release for the
packaged interface checks.

Historical 1.2.0 validation passed 62 Wine regression groups. Thirty-five groups ran before the
busy-state completion fix; the affected GUI group and remaining 26 ran after
it, followed by final localization and packaged-window checks. Twenty-one
normal-user Wine interface states and all ten bundled interface languages were
checked. This is not certification for every Linux distribution, filesystem,
display scale, Wine version, translation nuance, or game encounter.

EXTRA UPGRADE FILES
Setup leaves other patches alone without parsing them. Manage renamed
duplicate patches yourself. Files Setup replaces are backed up.

PATCH-V: Empty Data\patch-v.mpq is backed up. Nonempty V remains unchanged with a nonblocking warning; its contents are not parsed.

YOUR CHOICE: Compatible WoW.exe + loading screens is one checkbox on Your visuals. It starts off. Review says Install or Keep existing for each. Patch-Y and its matching language patch remain included.

Maps and loading screens are independent options. Maps include Lau’s maps/minimaps plus Trimitor WDM dungeon, raid and cave maps and their required support addons. Selected map-support files are backed up before replacement; personal settings and unrelated addons remain untouched.
Release packaging compacts only new Patch-Y downloads. Setup does not compact your existing files or backups. LauSetupBackups keeps the exact original files for Restore previous install.

RAID VISUAL CREDITS
Lau / Lausudo (Neil Mitchell): Lau visual edits, integration, HD/SD adaptations, installer and release work.
Source patch: Suppository and its credited contributors; Halion mark restoration: Andre. Existing contributors retain their credits.
Examples (Discord access required): https://discord.com/channels/858041817043042364/1352616642491842580
