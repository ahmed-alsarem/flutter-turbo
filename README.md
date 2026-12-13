<div align="center">

<img src="assets/banner.svg" alt="Flutter Turbo Global Edition" width="900" />

# ⚡ Flutter Turbo

### Build faster. Develop smarter.

**A lightweight terminal toolkit for Flutter builds, devices, SDKs and storage.**

[![Version](https://img.shields.io/badge/version-3.0.0-06B6D4?style=flat-square)](https://github.com/ahmed-alsarem/flutter-turbo/releases) ![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white) ![Flutter](https://img.shields.io/badge/Flutter-SDK-02569B?style=flat-square&logo=flutter) ![Dependencies](https://img.shields.io/badge/Python_dependencies-0-22C55E?style=flat-square)

[Quick start](#quick-start) · [Installation](#installation) · [Commands](#command-reference) · [Troubleshooting](#troubleshooting) · [العربية](README.ar.md)

</div>

---

## Why Flutter Turbo?

Spend less time typing repetitive commands and more time shipping apps. Turbo wraps your existing Flutter SDK in a colorful, local CLI, preserves useful build caches and keeps routine build output out of your way. Actual build speed depends on your SDK, project, cache and hardware.

| ⚡ Build | 📱 Deploy | 🛠 Maintain |
| :--- | :--- | :--- |
| APK, AAB, IPA, Web | USB / Wi-Fi device discovery | SDK and dependency updates |
| Host desktop builds | Android wireless pairing | Selective cleanup and diagnostics |
| Local build history | Hot reload and Chrome | Gradle optimization with backup |

## Terminal preview

<!-- Illustrative menu, not a captured screenshot. -->
```text
╔══════════════════════════════════════╗
   ⚡ FLUTTER TURBO / ULTIMATE v3.0
╚══════════════════════════════════════╝
  [01] Build Center
  [02] Devices & Deployment
  [03] Development Tools
  [04] SDK & Update Center
  [05] Storage & Cleanup
  [06] Performance & Optimization
  [07] Doctor & Repair
  [08] Project Workspace
  [09] Release Manager
  [10] Settings & About
  [00] Exit
  ❯ Select:
```

The actual terminal uses ANSI colors when connected to a TTY. During builds, an animated status line reports the detected phase and elapsed time, rather than an invented percentage. Failure output includes diagnostic context.

## Quick start

1. Install [Flutter](https://docs.flutter.dev/install) and Python 3.9 or newer.
2. Follow your operating system's installation steps below.
3. Open a Flutter project and run:

```bash
flutter-turbo --version
flutter-turbo doctor
flutter-turbo
```

## Platform support

| Host | Android | Web | iOS | Desktop | Status |
| :--- | :---: | :---: | :---: | :--- | :--- |
| macOS (Apple Silicon / Intel) | ✓ | ✓ | ✓ | macOS | Primary target |
| Linux | ✓ | ✓ | — | Linux | Experimental; Unix-compatible core |
| Windows via WSL2 | Conditional | ✓ | — | Linux only | Experimental; device setup required |
| Native Windows 10/11 | ✓ | ✓ | — | Windows | Preview; native CLI and installer, CI pending |

✓ indicates an intended target, not certification of real builds. Each target needs its own Flutter toolchain and a configured platform directory. Native Windows has a portable subprocess implementation; real Windows builds and device tests are pending. Saved account profiles are disabled on Windows until ACL verification is implemented; use PLAY_JSON_KEY for draft uploads. WSL cannot produce native Windows or iOS builds.

## Installation

### macOS

Requires Git, Python 3.9+, and Flutter on PATH. With Homebrew, if needed:

```bash
brew install git python
```

Clone and install without administrator privileges:

```bash
git clone https://github.com/ahmed-alsarem/flutter-turbo.git
cd flutter-turbo
mkdir -p "$HOME/.local/bin"
install -m 755 flutter-turbo "$HOME/.local/bin/flutter-turbo"
```

For the default macOS Zsh shell, add the following line once to `~/.zshrc`:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

Reload with `source ~/.zshrc`, then run `flutter-turbo --version`.

For iOS/macOS builds, install Xcode and configure signing. For Android, install Android Studio/SDK tools. For Web, install Chrome if using Chrome development.

### Linux (Ubuntu / Debian)

```bash
sudo apt update
sudo apt install -y git python3
python3 --version
git clone https://github.com/ahmed-alsarem/flutter-turbo.git
cd flutter-turbo
mkdir -p "$HOME/.local/bin"
install -m 755 flutter-turbo "$HOME/.local/bin/flutter-turbo"
```

Add `export PATH="$HOME/.local/bin:$PATH"` once to `~/.bashrc` (or `~/.zshrc` for Zsh), then run:

```bash
source ~/.bashrc
flutter-turbo --version
```

Install the Linux Flutter SDK and target prerequisites separately. Set `ANDROID_HOME` and add `platform-tools` to PATH for Android devices. Linux desktop builds require the native Linux toolchain. The storage dashboard uses platform-specific SDK locations and Python-based sizing.

### Windows 10/11 — native (preview)

Install Python 3.9+, Git, and the native Windows Flutter SDK. Install Android Studio for Android and Visual Studio with Desktop development with C++ for Windows desktop. No WSL is required.

```powershell
winget install -e --id Python.Python.3.12
winget install -e --id Git.Git
```

Open a new PowerShell window, then:

```powershell
git clone https://github.com/ahmed-alsarem/flutter-turbo.git
cd flutter-turbo
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1
```

Review the installer before running it. Open a new terminal to pick up the user PATH; no administrator rights are required. Run `flutter-turbo --version`, `flutter-turbo doctor` and `flutter-turbo`. Use `flutter-turbo desktop` in a configured Windows Flutter project. Uninstall with `powershell -NoProfile -ExecutionPolicy Bypass -File .\uninstall.ps1`. For updates, pull the repository and rerun the installer. Apple build and upload tools require macOS. Saved store account profiles are not supported on Windows yet.

On macOS/Linux, `bash install.sh` and `bash uninstall.sh` are available as alternatives to manual installation.

### Update or uninstall

From the cloned repository, review upstream changes and reinstall:

```bash
git pull --ff-only
install -m 755 flutter-turbo "$HOME/.local/bin/flutter-turbo"
flutter-turbo --version
```

If installed in `/usr/local/bin` instead, use `sudo install -m 755 flutter-turbo /usr/local/bin/flutter-turbo`. Remove the executable to uninstall (`rm "$HOME/.local/bin/flutter-turbo"`). Local history is retained. `flutter-turbo update` opens the releases page in the default browser; it does not self-install.

## Command reference

| Command | Action |
| :--- | :--- |
| `flutter-turbo apk` | ARM64 release APK |
| `flutter-turbo aab` | Google Play app bundle |
| `flutter-turbo ipa` | iOS archive/export on macOS |
| `flutter-turbo web` | Web release |
| `flutter-turbo desktop` | Configured host desktop target |
| `flutter-turbo all` | Sequential mobile/web builds (APK, AAB, IPA on macOS, Web where configured) |
| `flutter-turbo install` | Select a mobile device, build and install |
| `flutter-turbo devices` / `wifi` | Discover devices / Android wireless pairing |
| `flutter-turbo dev` / `web-dev` | Hot reload / Chrome development |
| `flutter-turbo pub-get` / `test` / `analyze` | Dependencies, tests and analysis |
| `flutter-turbo packages` | Dependency audit |
| `flutter-turbo clean` / `cleanup` / `smart-clean` | Full Flutter clean / APK+AAB outputs / selective cleanup |
| `flutter-turbo size` | Storage report |
| `flutter-turbo optimize` / `history` | Gradle optimization / local build history |
| `flutter-turbo doctor` | Environment diagnostics |
| `flutter-turbo projects add .` / `projects` | Register / select projects |
| `flutter-turbo release` | Apple, Google Play and release utilities menu |
| `flutter-turbo --help` | Full command reference |

### Build examples

```bash
flutter-turbo aab --no-pub --flavor production
flutter-turbo build web --base-href=/app/
flutter-turbo web --wasm
flutter-turbo web-dev --web-port=8080
```

Use `--no-pub` only when dependencies are already resolved. Flags must be supported by your installed Flutter version; with `all`, pass only flags accepted by every selected build target.

## SDK & Update Center

Run `flutter-turbo sdk` to open the dedicated submenu.

| Command | Action |
| :--- | :--- |
| `sdk-check` | Tool versions, available package updates and Android inventory |
| `upgrade flutter` | Upgrade Flutter and bundled Dart |
| `channels stable` / `fvm` | Change channel / list FVM installations |
| `android-list` / `upgrade android` | List SDK packages / update installed packages |
| `android-install` / `ndk` / `android-remove` | Install or remove an exact package ID |
| `licenses` | Android license acceptance |
| `brew-update` / `brew-upgrade cocoapods` | Refresh Homebrew / upgrade a selected installed formula |
| `xcode` / `ios-runtime` | Apple SDK inventory / runtime download (macOS) |
| `upgrade packages` | Upgrade project dependencies |
| `upgrade all` | Guided Flutter, Android and Homebrew update sequence |

Prefix these commands with `flutter-turbo`. Updates require confirmation; compatibility is not guaranteed. Gradle/Kotlin and AGP must be managed per project. Xcode updates are managed by Apple. No automatic rollback or compatibility repair.

## Devices & deployment

**Android USB:** enable developer options and USB debugging, connect and authorize the computer. **Android Wi-Fi:** on Android 11+, enable Wireless debugging, select Pair device with pairing code, and run `flutter-turbo wifi`. Enter the pairing endpoint followed by the separate connection endpoint. **iOS:** configure device trust, signing and network pairing in Xcode before selecting the device.

```bash
flutter-turbo devices
flutter-turbo install
```

Device commands require a Flutter project. Connection type is shown when Flutter reports it.

## Storage, safety & privacy

Turbo preserves caches by default. `flutter-turbo clean` runs Flutter's project clean after confirmation; it can make the next build slower. Selective cleanup asks before deleting artifacts. Gradle optimization backs up existing settings and preserves existing values. Local history uses SQLite at `~/.local/share/flutter-turbo/turbo.sqlite3` (override with `FLUTTER_TURBO_HOME`). The CLI has no built-in telemetry; underlying SDKs and update tools may access the network. Build logs are temporary, not permanent archives. Optional macOS notifications: `TURBO_NOTIFY=1 flutter-turbo aab`.

## Troubleshooting

| Symptom | What to check |
| :--- | :--- |
| `command not found` | Add the install directory to PATH; reopen terminal |
| `flutter not found` | Install Flutter and run `flutter --version` |
| `pubspec.yaml missing` | Change into the project root |
| No colors | Run in an interactive terminal; unset `NO_COLOR` |
| No devices | Run `flutter devices`; verify USB authorization or wireless pairing |
| SDK manager missing | Install Android SDK Command-line Tools in Android Studio |
| iOS signing failure | Open Xcode and verify team, certificates and provisioning |

## Development & verification

```bash
python3 -m py_compile flutter-turbo
python3 tests.py
```

The included smoke tests use a mock Flutter executable. They do not certify real-device builds, SDK upgrades or every operating system. Contributions and reproducible bug reports are welcome through [GitHub Issues](https://github.com/ahmed-alsarem/flutter-turbo/issues). Please remove secrets from logs before sharing.

## Author & licensing

Developed by **[Ahmed Al-Sarem](https://github.com/ahmed-alsarem)**. No license is declared here; consult the repository for applicable licensing terms.

<div align="center">

**Build. Deploy. Optimize. Update.**

[Repository](https://github.com/ahmed-alsarem/flutter-turbo) · [Releases](https://github.com/ahmed-alsarem/flutter-turbo/releases) · [Report a bug](https://github.com/ahmed-alsarem/flutter-turbo/issues)

</div>

## Workspace discovery and APK deployment

- `flutter-turbo projects search ~/Downloads` recursively discovers Flutter projects, optionally filters by name, and registers selected projects.
- Interactive `flutter-turbo apk` offers device and APK selection after a successful build. Use `--no-install` to skip. Non-interactive builds do not prompt.
- `flutter-turbo install-apk` installs an existing APK without rebuilding. Verify the flavor and CPU architecture before selecting an artifact.
- When ADB reports `INSTALL_FAILED_UPDATE_INCOMPATIBLE`, Turbo reads the exact application ID from the APK using Android Build Tools and offers uninstall and retry. This requires typing the exact package ID. **Uninstalling erases local app data.** Other errors are reported without automatic uninstall.
- AAB files are not directly installable by this flow. iOS deployment remains available through Build & Install with appropriate signing.


## 🚀 Release & Deployment Center

```bash
flutter-turbo release
flutter-turbo archive --build-name=1.2.25 --build-number=70
flutter-turbo testflight
flutter-turbo testflight --upload-only /path/to/app.ipa
flutter-turbo export-archive /path/to/Runner.xcarchive /path/to/ExportOptions.plist
flutter-turbo archives
```

Apple requires macOS, Xcode, valid distribution signing and an App Store Connect team API key with upload permission. Place `AuthKey_<KEY_ID>.p8` in `~/.appstoreconnect/private_keys/` (outside the repository). Set `ASC_KEY_ID` and `ASC_ISSUER_ID` or enter them when prompted. The `archive` command uses Flutter's standard archive + IPA build; archives are in `build/ios/archive/`. Export an existing archive using an App Store ExportOptions.plist generated by Xcode, with destination `export`. Open an archive in Xcode for manual distribution or use `upload-ipa` after export. Upload acceptance does not imply processing completion or tester distribution.

```bash
flutter-turbo aab
flutter-turbo play internal /path/to/app.aab
flutter-turbo play closed /path/to/app.aab
flutter-turbo play production /path/to/app.aab
```

Google Play uploads require fastlane (`brew install fastlane` on macOS), an existing Play Console app and authorized service account JSON outside the repository. Set `PLAY_JSON_KEY` to its path or enter the path when prompted. Enter the exact application ID and closed track ID. All uploads create **draft** releases only, including production; review and publish manually. Store metadata and screenshots are skipped. Explicit `UPLOAD` confirmation is required. Archive deletion requires exact confirmation and is restricted to the project archive directory. No credentials are stored by Turbo.

Tests: `python3 -m unittest tests test_release -v`. These are mocked CLI checks, not live store uploads. Native Windows is a preview pending CI and real toolchain/device tests.

Official references: [Flutter iOS deployment](https://docs.flutter.dev/deployment/ios), [Apple upload builds](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/), [fastlane supply](https://docs.fastlane.tools/actions/supply/).

## Store accounts (3.0.0)

Saved account profiles are currently Unix-only. On Windows, use a service-account key outside the project and set `PLAY_JSON_KEY`; install Fastlane separately if supported by your environment.

Open `flutter-turbo accounts`, or use `flutter-turbo apple login` / `flutter-turbo play login`. For Apple team keys, place `AuthKey_<KEY_ID>.p8` in `~/.appstoreconnect/private_keys/` first. For Google Play provide the service account JSON path. Set key file permissions to `600` and keep keys outside Git repositories. Use `apple switch` or `play switch` from a Flutter project to bind a profile. `status` lists local profiles; `test` validates Google credentials or validates an existing Apple IPA remotely. `logout` unbinds the project; `remove` removes local profile metadata only. Uploads require confirmation. Profile metadata is stored at `~/.config/flutter-turbo/accounts.json`; secret files are not copied. Switching Apple API accounts does not change Xcode signing; verify Team ID manually before building. Google Play remains draft-only.

## Cross-platform verification

The workflow `.github/workflows/check.yml` runs mocked CLI and installer checks on Windows, macOS and Linux with Python 3.9/3.12. CI is not a real Flutter build or store upload certification. `flutter-turbo projects search --all` scans fixed/removable Windows drives or the home directory and common mount locations on Unix; inaccessible and excluded directories are skipped.

## Global Edition — new command centers

| Center | Commands |
|---|---|
| Firebase | `flutter-turbo firebase` — login, switch Google account, list projects, FlutterFire configure, local signing fingerprints, hosting, distribution, emulators |
| Supabase | `flutter-turbo supabase` — login, link, migrations, schema dump, functions, local stack |
| GitHub | `flutter-turbo git-center` — authentication, status, branches, push, workflows, artifacts |
| Device Lab | `flutter-turbo device-lab` — Android error logs, battery, apps, screenshot, scrcpy |
| Security | `flutter-turbo security-scan` — heuristic scan of tracked working-tree files, not history or dependency vulnerabilities |
| Artifact analysis | `flutter-turbo artifact-size path/to/app.apk` — compressed ZIP entries by top-level directory |
| Profiles | `flutter-turbo profile set --flavor=production --no-pub`; `flutter-turbo profile build apk` |
| Workspace | `flutter-turbo workspace-report` — version, configured targets, path validation |
| Diagnostics | `flutter-turbo error-help` — local rule-based suggestions |
| Search | `flutter-turbo search firebase` |
| Integrity | `flutter-turbo verify FILE EXPECTED_SHA256` — compare against a separately trusted hash |

### Optional tools

Install only the tools you need. Follow the official instructions for your OS:

- [Firebase CLI](https://firebase.google.com/docs/cli): `npm install -g firebase-tools` (Node.js required).
- [FlutterFire](https://firebase.google.com/docs/flutter/setup): `dart pub global activate flutterfire_cli`; add the Dart global bin directory to PATH.
- [Supabase CLI](https://supabase.com/docs/guides/local-development/cli/getting-started): use the supported installation method for your OS; the local stack requires Docker. Database adapters use the explicit `--remote` syntax of current CLI versions; older CLIs may require an update.
- [GitHub CLI](https://cli.github.com/), [FVM](https://fvm.app/), [scrcpy](https://github.com/Genymobile/scrcpy).

Run `flutter-turbo cloud-tools` to inspect installed executables. Authentication is handled by the official CLIs, not by Turbo. Firebase project IDs are explicitly requested for hosting/configuration. Supabase remote commands use the linked project: review its identity before confirming. Migration push first runs a dry run; it is not a rollback guarantee. Schema dump is **not** a complete data backup. Never commit exported schema or credentials without review. External CLI commands may display their own normal output or prompts.

### Install as a local Python package (optional)

From this repository, with pipx installed: `pipx install .`. The distribution is not published to PyPI. The standalone installers remain supported.

### Scope and verification

GitHub remote build dispatch requires an existing workflow with `workflow_dispatch`; no runner provisioning or SSH orchestration is included. Rule-based diagnosis is not AI. Supabase multi-account profiles, automatic self-update, language/theme switching, plugin loading, automatic dependency vulnerability scanning, Vercel/Netlify deployment and advanced build fingerprint/cache policies remain roadmap items. Windows/macOS CI and real cloud/device tests must still be run. Do not advertise full support until verified.

## Studio integrations (3.0.0)

| Command | Purpose |
|---|---|
| `flutter-turbo preferences language ar` | Arabic main section titles (not full translation) |
| `flutter-turbo preferences theme classic` | Green main menu; `plain` disables color |
| `flutter-turbo ai-help` | Optional local Ollama error explanation; only pasted text is sent |
| `flutter-turbo supabase-profile login work` | Named CLI profile; requires a Supabase CLI supporting `--profile` |
| `flutter-turbo supabase-profile projects work` | List projects with that profile |
| `flutter-turbo ssh-build user@host /srv/app web` | Build an existing remote checkout; SSH host key must already be trusted |
| `flutter-turbo vercel` / `flutter-turbo netlify` | Deploy existing `build/web` as preview/draft; verify target first |
| `flutter-turbo gradle-mode low-memory` | Direct Gradle assembleRelease with two workers; not a Flutter build replacement |
| `flutter-turbo self-update v3.0.0 SHA256` | Replace standalone CLI from a trusted release asset after explicit confirmation and checksum verification |
| `flutter-turbo rollback-cli` | Restore previous standalone CLI backup |
| `flutter-turbo plugin /absolute/path/to/executable` | Explicit trusted local command, not a sandbox |

### VS Code
Install the CLI first, then restart VS Code. The extension exposes 21 commands and an Activity Bar tree. Open a trusted Flutter workspace. Set the user-level `flutterTurbo.executable` if the CLI is not on PATH. To package, run `npx @vscode/vsce package` in `vscode/`, then use Extensions → Install from VSIX. No Marketplace publication has been performed. The extension uses an interactive terminal; it does not duplicate signing keys or store credentials.

### Limitations
Named Supabase profiles, SSH, hosting, Ollama and remote updates require external tools/accounts and have not been exercised against live services. SSH does not synchronize or download artifacts. Advanced automatic cache fingerprinting and adaptive resource monitoring are not implemented. Package manager registry publication, full translations, and native platform integration tests are outstanding.

## Distribution completion update

- Offline VSIX: `python tools/package_vsix.py`. Install with `code --install-extension flutter-turbo-3.0.0.vsix`. The ZIP/XML structure is checked; runtime installation is not yet verified. CI builds the official VSCE package and runs an extension activation/command registration test using VS Code Electron.
- VS Code command titles are localized in English and Arabic. CLI translations remain partial; other languages are not claimed.
- Optional local web artifact reuse: `flutter-turbo cache-web` records a successful standard web release; `flutter-turbo cache-web --reuse` checks project content, Flutter version, environment and output content before reusing. No duplicate artifacts are created. Path dependencies are rejected. External dependency or toolchain mutations may not be tracked; use ordinary `flutter-turbo web` for release/deployment or whenever uncertain. Never bypass normal builds automatically.
- Distribution recipes and publishing instructions: [packaging](packaging/README.md). Homebrew and Scoop templates need actual release URLs and hashes. Winget requires a supported installer. None is published yet.
- Live cloud credentials, real Windows/macOS builds and VS Code integration results still require external tests. No production resources are modified by the unit tests.

### Experimental artifact reuse (local only)

`flutter-turbo cache web`, `flutter-turbo cache apk`, and `flutter-turbo cache aab` build the standard release and record input/output hashes. Add `--reuse` to explicitly allow reusing existing verified local outputs. No second artifact copy is created. Not a hermetic cache: external packages, SDK and signing changes may be missed; use normal builds for publication. iOS is deliberately excluded. A failed rebuild invalidates the previous record. Do not run concurrent builds on the same project.

Run **Real Flutter smoke builds** in GitHub Actions to test real Android and Web builds on all three systems. These tests are not yet executed here. Generate Homebrew and Scoop recipes for an immutable release archive with `python tools/distribution.py ARCHIVE.zip --tag TAG --output dist-recipes`. Recipes still require publication and clean-machine testing.
