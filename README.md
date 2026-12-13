<div align="center">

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
| Native Windows | — | — | — | — | Not supported by the current CLI |

✓ indicates an intended target, not certification of real builds. Each target needs its own Flutter toolchain and a configured platform directory. Native Windows needs a separate implementation of the Unix subprocess/logging helpers. WSL cannot produce native Windows or iOS builds.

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

Install the Linux Flutter SDK and target prerequisites separately. Set `ANDROID_HOME` and add `platform-tools` to PATH for Android devices. Linux desktop builds require the native Linux toolchain. The storage dashboard is not fully adapted to Linux SDK paths.

### Windows (WSL2 — experimental)

In an administrator PowerShell terminal:

```powershell
wsl --install -d Ubuntu
```

Restart if prompted. Open Ubuntu, install the **Linux** Flutter SDK inside WSL, and follow the Linux instructions above. Keep projects in the Linux filesystem for best performance. Android USB requires additional USB forwarding/ADB configuration; wireless devices need network reachability. Web server mode is an alternative when Chrome is unavailable inside WSL:

```bash
flutter-turbo web-server --web-hostname=0.0.0.0 --web-port=8080
```

Open `http://localhost:8080` in Windows. Use a trusted network; the development server is not for public hosting.

### Update or uninstall

From the cloned repository, review upstream changes and reinstall:

```bash
git pull --ff-only
install -m 755 flutter-turbo "$HOME/.local/bin/flutter-turbo"
flutter-turbo --version
```

If installed in `/usr/local/bin` instead, use `sudo install -m 755 flutter-turbo /usr/local/bin/flutter-turbo`. Remove the executable to uninstall (`rm "$HOME/.local/bin/flutter-turbo"`). Local history is retained. `flutter-turbo update` opens the releases page on macOS; it does not self-install.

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
| `flutter-turbo release` | Version overrides and release builds; no automatic publishing |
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
