# Hogwarts Legacy — Finnish Translation (FIInsteadOfEN)

Suomenkielinen käännösmoduuli Hogwarts Legacy -peliin. Korvaa pelin englanninkielisen tekstin suomennoksella.

The mod replaces the game's English UI/dialogue/subtitle text with a Finnish translation. Distributed as a `.pak` file that drops into the game's mods folder.

- **MAIN-enUS.json** — 18,889 entries (UI, items, quests)
- **SUB-enUS.json** — 34,955 entries (dialogue, subtitles)

## Installing the mod

1. Obtain a `FIInsteadOfEN.v.*.pak` (prebuilt or built from source — see below).
2. Copy it to:
   ```
   <Hogwarts Legacy>/Phoenix/Content/Paks/~mods/
   ```
   (create the `~mods` folder if it doesn't exist).
3. Launch the game. UI/dialogue should now appear in Finnish.

To uninstall, delete the `.pak` file.

## How the translation was produced

Workflow follows the [Hogwarts Legacy localisation tutorial](https://modding.wiki/en/hogwartslegacy/developers/localisation):

1. Extract the original `MAIN-enUS.bin` / `SUB-enUS.bin` localisation files from the game using [**FModel**](https://github.com/4sval/FModel).
2. Convert the `.bin` files to JSON with [**Parseltongue**](https://github.com/lordvoldem0rt/parseltongue).
3. Machine-translate the JSON content with the Azure Translator API (en → fi).
4. LLM-assisted pass to fix formatting errors and extract untranslated words.
5. Manually review the untranslated word list; LLM-assisted pass to fill in missing translations using official Finnish Harry Potter terminology.
6. Convert the translated JSON back to `.bin` with Parseltongue, then pack as a `.pak` with [**UnrealPak**](https://www.fluffyquack.com/tools/unrealpak.rar).

Some Hogwarts Legacy–specific terms have no official Finnish translation and are intentionally left in English (character names, HL-exclusive locations, etc.).

## Building from source

### Required external tools

These are not bundled in the repo (licensing / file size). Place them in the project root before running the build:

| Tool | Purpose | Download |
|------|---------|----------|
| **Parseltongue** | Convert `.bin` ↔ `.json` localisation files | https://github.com/lordvoldem0rt/parseltongue |
| **UnrealPak** (FluffyQuack build) | Package files into a `.pak` mod | https://www.fluffyquack.com/tools/unrealpak.rar |
| **FModel** | *(only needed to extract originals from your own game install)* | https://github.com/4sval/FModel |

Extract `unrealpak.rar` into the project root — it provides both `UnrealPak.exe` and the `UnrealPak-*.bat` / `UnrealUnpak.bat` wrapper scripts that the build uses.

On Linux, `wine64` is needed to run the Windows `.exe` tools.

### Build a release `.pak`

```bash
python3 build-translations.py 0.4
```

This creates `FIInsteadOfEN.v.0.4/` (staged tree) and `FIInsteadOfEN.v.0.4.pak` (the mod). The script verifies Parseltongue and UnrealPak are present and prints download links if they're missing.

### Re-extracting original game files

The `Original/` directory (containing `MAIN-enUS.bin` / `SUB-enUS.bin` and their JSON form) is not shipped in this repo. To regenerate it:

1. Use FModel to export the localisation files from your own Hogwarts Legacy install.
2. Convert each `.bin` to JSON by running it through `parseltongue.exe` (via wine on Linux).

## Contributing translations

Translation files live in `Translated-fi/`:

- `MAIN-enUS.json` — UI / items / quests
- `SUB-enUS.json` — dialogue / subtitles

**Critical rules — violating these breaks the game:**

- JSON **keys** stay in English — they are game-engine identifiers.
- **`{Parameter}` placeholders** stay in English — they are variable names.
- **HTML tags** and `<img src="…"/>` asset references stay unchanged.

## Repository layout

```
.
├── Translated-fi/
│   ├── MAIN-enUS.json          # Finnish UI/game text
│   └── SUB-enUS.json           # Finnish dialogue/subtitles
└── build-translations.py       # Build script (json → bin → pak)
```

## Credits

- Original Harry Potter Finnish translations by Jaana Kapari-Jatta (Tammi).
- Localisation tutorial: https://modding.wiki/en/hogwartslegacy/developers/localisation
- Tools: [Parseltongue](https://github.com/lordvoldem0rt/parseltongue) (lordvoldem0rt), [UnrealPak workflow](https://www.fluffyquack.com/tools/unrealpak.rar) (FluffyQuack), [FModel](https://github.com/4sval/FModel) (4sval).
