<div align="center">

# ⚡ Flutter Turbo 3.0

**أداة إدارة وبناء مشاريع Flutter من الطرفية**

[English](README.md) · [GitHub](https://github.com/ahmed-alsarem/flutter-turbo)

</div>

## التثبيت

تحتاج إلى Git وPython 3.9 أو أحدث وFlutter مثبتاً في PATH. لا تحتاج إلى مكتبات Python إضافية.

### macOS

```bash
brew install git python
git clone https://github.com/ahmed-alsarem/flutter-turbo.git
cd flutter-turbo
mkdir -p ~/.local/bin
install -m 755 flutter-turbo ~/.local/bin/flutter-turbo
```

أضف السطر التالي مرة واحدة إلى `~/.zshrc` ثم نفّذ `source ~/.zshrc`:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

### Linux (Ubuntu / Debian) — تجريبي

```bash
sudo apt update
sudo apt install -y git python3
git clone https://github.com/ahmed-alsarem/flutter-turbo.git
cd flutter-turbo
mkdir -p ~/.local/bin
install -m 755 flutter-turbo ~/.local/bin/flutter-turbo
```

أضف سطر PATH السابق إلى `~/.bashrc` ثم نفّذ `source ~/.bashrc` (أو استخدم ملف Zsh إذا كنت تستخدمه).

### Windows — عبر WSL2 فقط (تجريبي)

افتح PowerShell بصلاحية المسؤول:

```powershell
wsl --install -d Ubuntu
```

أعد التشغيل إذا طلب النظام ذلك. افتح Ubuntu وثبّت Flutter الخاص بلينكس واتبع خطوات Linux. لا تدعم النسخة الحالية Windows مباشرة، ولا يمكن بناء iOS أو تطبيق Windows أصلي عبر WSL. اتصال USB يحتاج إعداداً إضافياً.

## الاستخدام

من داخل مجلد مشروع Flutter:

```bash
flutter-turbo --version
flutter-turbo doctor
flutter-turbo
```

| الأمر | الوظيفة |
|---|---|
| `flutter-turbo apk` | بناء Android APK |
| `flutter-turbo aab` | بناء Google Play |
| `flutter-turbo ipa` | بناء iOS على macOS |
| `flutter-turbo web` | بناء الويب |
| `flutter-turbo desktop` | بناء سطح المكتب للنظام المضيف المدعوم |
| `flutter-turbo devices` | عرض الأجهزة |
| `flutter-turbo wifi` | اقتران Android لاسلكياً |
| `flutter-turbo install` | بناء وتثبيت التطبيق |
| `flutter-turbo sdk` | مركز إدارة SDK |
| `flutter-turbo upgrade flutter` | تحديث Flutter وDart |
| `flutter-turbo upgrade android` | تحديث Android SDK |
| `flutter-turbo clean` | تنظيف المشروع بعد الموافقة |
| `flutter-turbo history` | سجل البناء |
| `flutter-turbo --help` | جميع الأوامر |

## التحديث

من داخل مستودع الأداة المحلي:

```bash
git pull --ff-only
install -m 755 flutter-turbo ~/.local/bin/flutter-turbo
```

إذا كان التثبيت السابق في `/usr/local/bin` فاستعمل `sudo install -m 755 flutter-turbo /usr/local/bin/flutter-turbo` بدلاً من ذلك.

## ملاحظات

macOS هو النظام الأساسي للأداة. Linux وWSL تجريبيان؛ لا يوجد ضمان لبناء فعلي على جميع الأجهزة. يجب إعداد SDK والتوقيع لكل منصة. التنظيف ليس تلقائياً حتى لا يضيع كاش البناء، والتحديثات تحتاج موافقة. لا يوجد تحديث ذاتي تلقائي أو استعادة تلقائية لإصدارات SDK. راجع [الدليل الإنجليزي الكامل](README.md) للتفاصيل وحل المشكلات.

**المطور: [أحمد الصارم](https://github.com/ahmed-alsarem)**
