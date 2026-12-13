# ⚡ Flutter Turbo CLI 3.0

A colorful, local Flutter build and device management assistant by Ahmed Al-Sarem. No third-party Python packages or telemetry. Requires Python 3.9+ and Flutter on PATH. Designed for macOS; Android/Web on other Unix platforms are not fully tested.

## Install

From a downloaded release or repository clone:

```sh
mkdir -p ~/.local/bin
install -m 755 flutter-turbo ~/.local/bin/flutter-turbo
export PATH="$HOME/.local/bin:$PATH"
flutter-turbo --version
```

Add the PATH export to `~/.zshrc` for future terminals. Run `flutter-turbo` inside your Flutter project for the interactive menu.

| Command | Purpose |
|---|---|
| `apk`, `aab`, `ipa`, `web` | Release builds; APK defaults to ARM64 |
| `all` | Sequential builds for available platform folders |
| `install`, `devices`, `wifi`, `dev` | Mobile discovery, installation, Android wireless pairing, interactive Flutter run |
| `web-dev` | Interactive Chrome development |
| `history` | Last 30 recorded builds, durations and outcomes |
| `doctor` | Tool discovery and Flutter doctor diagnostics |
| `size`, `cleanup`, `clean`, `smart-clean` | Storage analysis, APK/AAB cleanup, Flutter clean, selective artifact cleanup |
| `optimize` | Add missing Gradle optimization settings with backup |
| `projects add /path/to/app`, `projects` | Register and switch project in CLI |
| `release` | Choose patch/minor/major version and build with version overrides (does not change pubspec or publish) |
| `test`, `analyze` | Quiet Flutter test/analyze with failure diagnostics |

Pass Flutter flags directly, e.g. `flutter-turbo aab --no-pub --flavor production`. Only use shared flags with `all` that are accepted by every target. Use `TURBO_NOTIFY=1 flutter-turbo aab` for optional macOS notification. History is stored locally in `~/.local/share/flutter-turbo/turbo.sqlite3` (override via `FLUTTER_TURBO_HOME`).

Build progress is elapsed time and detected phase, not a fabricated percentage. Successful build logs are hidden; failures display diagnostic context. Interactive dev/doctor commands retain normal Flutter output. Cache is preserved unless explicitly cleaned. No guarantees of speed gains; comparisons can vary with flags, dependencies and cache state. iOS requires Xcode/signing, wireless iOS must be configured beforehand. Android Wi-Fi pairing requires ADB and Android wireless debugging. No automatic publishing, cache wiping, source version editing or cloud service. Review the source before installing.

## Verification

`python3 -m py_compile flutter-turbo` and `python3 tests.py` (mock Flutter; no SDK required). Real-device testing is still needed.

## SDK & Update Center

The main menu groups commands in ten colored sections. `flutter-turbo sdk` opens the SDK submenu. `sdk-check` prints tool versions, Homebrew outdated packages, project dependency audit and Android SDK inventory. `upgrade flutter` updates Flutter and bundled Dart; `upgrade android` updates installed Android SDK packages; `android-install`, `ndk`, and `android-remove` accept exact SDK package IDs. `channels stable` changes channel, `fvm` lists SDKs if installed, `brew-upgrade cocoapods` upgrades an installed formula, `xcode` displays Apple tool and runtime inventory, and `ios-runtime` downloads an iOS runtime. `upgrade all` is a guided sequence with individual confirmations, not a compatibility guarantee. `update` opens GitHub releases on macOS for manual installation. Gradle/Kotlin versions must be managed per project; no automatic compatibility repair or rollback is implemented. Xcode itself is updated through Apple. SDK manager operations may need interactive license acceptance. Do not remove SDK versions required by any project.

Other new commands: `build web`, `desktop` (host target), `web-server`, `pub-get`, `project-add`, and `packages`.
