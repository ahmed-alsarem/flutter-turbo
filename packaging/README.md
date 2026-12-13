# Distribution and verification

Version 3.0.0. These distribution recipes are staging templates, not published packages.

1. Run CI on Windows, macOS and Linux. Run VS Code integration checks.
2. Create a GitHub release with `flutter-turbo`, the source ZIP, VSIX and SHA256SUMS. If v3.0.0 already exists, do not silently replace its assets: use a separately identified release/tag and adjust the recipes.
3. Fill the URL and SHA256 placeholders in each recipe using the exact published asset. Validate on clean systems before submitting.
4. Homebrew: put the formula in `ahmed-alsarem/homebrew-tap/Formula/flutter-turbo.rb`; test with `brew install ahmed-alsarem/tap/flutter-turbo`.
5. Scoop: put the manifest in a bucket's `bucket/flutter-turbo.json`; install with `scoop bucket add` and `scoop install flutter-turbo` after publishing.
6. Winget: publish a tested Windows installer (MSIX/MSI/EXE or supported portable archive), then use `wingetcreate new` for its manifests and submit to microsoft/winget-pkgs. A PowerShell script alone is not a Winget installer. No unsupported manifest is shipped.
7. Marketplace: create the publisher `ahmed-alsarem` if available, authenticate with `npx @vscode/vsce login ahmed-alsarem`, then run `npx @vscode/vsce publish` in `vscode/` after reviewing the official VSCE package. Do not store the publishing token in source.

The offline VSIX is structurally validated but unsigned and not tested in a running editor. Use the CI-generated official VSCE artifact for Marketplace publication.
