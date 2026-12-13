# ⚡ Flutter Turbo CLI

A lightweight, colorful Flutter build assistant for macOS. Build APK, AAB and IPA files, discover mobile devices, pair Android over Wi-Fi, install builds and inspect storage. No third-party Python dependencies.

## Install

Requires macOS, Python 3 and Flutter in PATH. Android requires the Android SDK; iOS requires Xcode and signing configured.

```sh
mkdir -p ~/.local/bin
curl -fsSL https://raw.githubusercontent.com/ahmed-alsarem/flutter-turbo/main/flutter-turbo -o ~/.local/bin/flutter-turbo
chmod +x ~/.local/bin/flutter-turbo
export PATH="$HOME/.local/bin:$PATH"
```

Add the export line to `~/.zshrc` to keep it across sessions. Review the source before executing downloaded scripts.

## Usage

Run from a Flutter project:

```sh
flutter-turbo
flutter-turbo devices
flutter-turbo install
flutter-turbo wifi
flutter-turbo aab --no-pub
```

| Command | Purpose |
|---|---|
| apk | ARM64 release APK |
| aab | Google Play bundle |
| ipa | iOS archive/IPA |
| install | Select device, build and install |
| devices | List supported mobile devices |
| wifi | ADB wireless pairing and connection |
| dev | Flutter run with hot reload |
| size | Storage report |
| optimize | Add missing global Gradle settings, with backup |
| cleanup | Confirm removal of APK/AAB outputs |

The build indicator shows elapsed time and detected stages, not a fabricated percentage. Failed builds display diagnostic context. Temporary build logs are removed automatically. Build caches still occupy disk space; no speed improvement is guaranteed. iOS wireless connections must be configured in Xcode. Device transport may be unknown if Flutter does not report it.

## Status

Python syntax and CLI help checked. Real-device builds, signing and performance have not yet been validated. Use at your own discretion.

## Author

Ahmed Al-Sarem — https://github.com/ahmed-alsarem

## License

No license has been selected yet. Public visibility alone does not grant permission to redistribute or modify the source.
