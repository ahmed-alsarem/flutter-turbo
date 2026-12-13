<div align="center">

<img src="assets/banner.svg" alt="Flutter Turbo Global Edition" width="900" />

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

### Windows 10/11 — مباشرة (نسخة تجريبية)

ثبّت Python وGit وFlutter الخاص بويندوز، وAndroid Studio للبناء على Android، وVisual Studio مع Desktop development with C++ لبناء Windows.

```powershell
winget install -e --id Python.Python.3.12
winget install -e --id Git.Git
```

افتح PowerShell جديداً ثم نفّذ:

```powershell
git clone https://github.com/ahmed-alsarem/flutter-turbo.git
cd flutter-turbo
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1
```

راجع السكربت قبل تشغيله. افتح طرفية جديدة بعد التثبيت. لا تحتاج WSL أو صلاحية المسؤول. لإزالة الأداة استخدم `uninstall.ps1` بالطريقة نفسها. حسابات المتاجر المحفوظة غير مدعومة على Windows حالياً؛ يمكن استخدام PLAY_JSON_KEY للرفع بوضع المسودة عند توفر Fastlane. بناء iOS ورفع Apple يحتاج macOS.

على macOS وLinux يمكن استخدام `bash install.sh` للتثبيت و`bash uninstall.sh` للإزالة.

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

macOS هو النظام الأساسي للأداة. دعم Windows المباشر وLinux يحتاج اختبارات فعلية؛ لا يوجد ضمان لبناء فعلي على جميع الأجهزة. يجب إعداد SDK والتوقيع لكل منصة. التنظيف ليس تلقائياً حتى لا يضيع كاش البناء، والتحديثات تحتاج موافقة. لا يوجد تحديث ذاتي تلقائي أو استعادة تلقائية لإصدارات SDK. راجع [الدليل الإنجليزي الكامل](README.md) للتفاصيل وحل المشكلات.

**المطور: [أحمد الصارم](https://github.com/ahmed-alsarem)**

## البحث عن المشاريع والتثبيت

- `flutter-turbo projects search ~/Downloads` للبحث وتسجيل المشاريع.
- بعد بناء APK تفاعلي ناجح، تظهر الأجهزة لاختيار التثبيت. استخدم `--no-install` للتجاوز.
- `flutter-turbo install-apk` لتثبيت ملف APK موجود دون إعادة البناء.
- عند تعارض التوقيع، يتحقق البرنامج من معرف التطبيق من ملف APK ويطلب كتابة المعرف قبل إلغاء التثبيت وإعادة المحاولة. **إلغاء التثبيت يمسح البيانات المحلية للتطبيق.**
- لا يدعم هذا المسار تثبيت AAB مباشرة. اختر Build & Install لتثبيت iOS مع التوقيع المناسب.


## 🚀 مركز النشر والإصدارات

```bash
flutter-turbo release
flutter-turbo archive --build-number=70
flutter-turbo testflight
flutter-turbo testflight --upload-only /path/to/app.ipa
flutter-turbo export-archive /path/to/Runner.xcarchive /path/to/ExportOptions.plist
flutter-turbo archives
flutter-turbo play internal /path/to/app.aab
```

بناء الأرشيف يستخدم بناء Flutter القياسي للأرشيف وIPA. يحتاج Apple إلى macOS وXcode والتوقيع الصحيح ومفتاح فريق App Store Connect. ضع ملف `AuthKey_<KEY_ID>.p8` خارج المستودع في `~/.appstoreconnect/private_keys/`، وأدخل Key ID وIssuer ID عند الطلب أو عبر `ASC_KEY_ID` و`ASC_ISSUER_ID`. لتصدير أرشيف موجود استخدم ملف ExportOptions.plist الخاص بتوزيع App Store من Xcode. نجاح الرفع لا يعني اكتمال معالجة Apple أو إتاحة التطبيق للمختبرين.

رفع Google Play يحتاج fastlane وحساب خدمة مصرحاً له. أدخل مسار JSON أو استخدم `PLAY_JSON_KEY`، ومعرف التطبيق والمسار الصحيح للاختبار. جميع عمليات الرفع تُنشئ مسودة فقط حتى للإنتاج. لا تُحفظ المفاتيح بواسطة الأداة ولا ترفعها إلى GitHub. اختبارات هذه النسخة بالمحاكاة وليست عمليات نشر حقيقية.

## حسابات المتاجر

افتح `flutter-turbo accounts` أو استخدم `flutter-turbo apple login` و`flutter-turbo play login`. ضع مفتاح Apple في `~/.appstoreconnect/private_keys/` باسم `AuthKey_<KEY_ID>.p8` وحدد مسار JSON لحساب Google. احم الملفات بصلاحية `600` وخارج مستودعات Git. استخدم `apple switch` أو `play switch` من داخل المشروع لربط الحساب، و`status` لعرض الحالة المحلية، و`test` للتحقق (Apple يتطلب IPA موجوداً). `logout` يفصل الربط و`remove` يزيل الملف التعريفي المحلي فقط. تبديل حساب Apple لا يغير توقيع Xcode؛ تحقق من Team ID يدوياً. لا تنسخ الأداة المفاتيح، وتطلب التأكيد قبل الرفع. رفع Google Play مسودة فقط.

البحث عن المشاريع عبر الأقراص: `flutter-turbo projects search --all`، مع تجاوز المجلدات المستثناة والمحمية. اختبارات GitHub Actions تشمل الأنظمة الثلاثة، لكنها لا تعادل اختبار بناء حقيقي.

## الإصدار العالمي — المراكز الجديدة

- `flutter-turbo firebase`: تسجيل الدخول والتبديل بين حسابات Google، تهيئة FlutterFire والاستضافة وتوزيع APK والمحاكيات.
- `flutter-turbo supabase`: الربط، معاينة migrations وتطبيقها بعد التأكيد، تصدير المخطط، إدارة Edge Functions والبيئة المحلية.
- `flutter-turbo git-center`: حسابات GitHub والفروع والرفع وتشغيل workflows الموجودة وتنزيل مخرجاتها.
- `flutter-turbo device-lab`: أخطاء Android والبطارية والتطبيقات ولقطة الشاشة وعرض الشاشة عبر scrcpy.
- `flutter-turbo security-scan`: فحص استدلالي للملفات المتتبعة دون عرض قيم الأسرار؛ لا يشمل تاريخ Git أو الثغرات.
- `flutter-turbo artifact-size app.apk`: تحليل أحجام عناصر الملف المضغوطة.
- `flutter-turbo profile set --flavor=production --no-pub` ثم `flutter-turbo profile build apk`: حفظ إعدادات البناء لكل مشروع.
- `flutter-turbo workspace-report` و`flutter-turbo search firebase` و`flutter-turbo error-help`.
- `flutter-turbo verify FILE SHA256`: التحقق من البصمة بمقارنتها بقيمة موثوقة مستقلة.

### الأدوات الاختيارية

ثبّت [Firebase CLI](https://firebase.google.com/docs/cli) باستخدام `npm install -g firebase-tools`، ثم `dart pub global activate flutterfire_cli` وأضف مسار Dart global bin إلى PATH. ثبّت [Supabase CLI](https://supabase.com/docs/guides/local-development/cli/getting-started) بالطريقة الرسمية لنظامك؛ الأوامر تستخدم صيغة `--remote` الحديثة وتتطلب تحديث الإصدارات القديمة. تحتاج البيئة المحلية Docker. ثبّت GitHub CLI وscrcpy حسب الحاجة. افحص الأدوات باستخدام `flutter-turbo cloud-tools`.

التوثيق الكامل وروابط التثبيت في README الإنجليزي. التسجيل يتم عبر الأدوات الرسمية. راجع مشروع Supabase المرتبط قبل التنفيذ؛ المعاينة لا تضمن التراجع، وتصدير المخطط ليس نسخة احتياطية كاملة للبيانات. قد تعرض الأدوات الخارجية مخرجاتها العادية.

يمكن التثبيت محلياً باستخدام `pipx install .` من المستودع بعد تثبيت pipx. لم تُنشر الحزمة على PyPI. التحديث الذاتي، تعدد حسابات Supabase، اللغات والثيمات، الإضافات، البناء عبر SSH، ونشر Vercel/Netlify والذكاء الاصطناعي الحقيقي ما زالت ضمن خارطة الطريق. لم يُختبر البناء الحقيقي على الأنظمة الثلاثة أو الاتصال الفعلي بالخدمات.

## إضافات Studio — 3.0.0

- `flutter-turbo preferences language ar`: عناوين الأقسام الرئيسية بالعربية فقط.
- `flutter-turbo preferences theme plain`: تعطيل الألوان؛ `classic` لون القائمة الأخضر.
- `flutter-turbo ai-help`: تحليل نص الخطأ الذي تدخله عبر Ollama المحلي.
- `flutter-turbo supabase-profile login work`: تسجيل حساب باسم مستقل، يتطلب CLI يدعم `--profile`.
- `flutter-turbo ssh-build user@host /srv/app web`: بناء مشروع موجود مسبقاً على خادم SSH موثوق، دون مزامنة الملفات أو تنزيل النتائج.
- `flutter-turbo vercel` و`flutter-turbo netlify`: نشر معاينة لمخرجات الويب الموجودة.
- `flutter-turbo gradle-mode low-memory`: بناء Gradle مباشر بعد التأكيد بعدد عاملين، وليس بديلاً كاملاً لبناء Flutter.
- `flutter-turbo self-update v3.0.0 SHA256`: تحديث السكربت المستقل بعد التحقق من البصمة الموثوقة؛ `rollback-cli` لاستعادة النسخة السابقة.
- `flutter-turbo plugin /absolute/path/to/executable`: تشغيل إضافة محلية موثوقة بصلاحيات المستخدم بعد التأكيد.

### إضافة VS Code
ثبّت الأداة أولاً، ثم أعد تشغيل VS Code وافتح مشروع Flutter موثوقاً. من مجلد `vscode` نفّذ `npx @vscode/vsce package` ثم ثبّت ملف VSIX عبر قائمة Extensions. تتضمن الإضافة 21 أمراً وشريطاً جانبياً، ولا تخزن مفاتيح المتاجر. لم تُنشر في Marketplace ولم تُختبر داخل محرر حقيقي بعد. التحديث الذاتي يحتاج أصل إصدار منشور وبصمة موثوقة. لم يكتمل محرك الكاش المتقدم أو الترجمة الشاملة أو النشر في سجلات الحزم.

## تحديث التوزيع والاختبارات

- ملف VSIX محلي: `python tools/package_vsix.py` ثم `code --install-extension flutter-turbo-3.0.0.vsix`. تم فحص بنية الحزمة وليس تشغيلها داخل المحرر. GitHub Actions يبني حزمة VSCE الرسمية ويختبر تفعيل الإضافة وتسجيل الأوامر.
- ترجمة عناوين أوامر VS Code إلى العربية والإنجليزية؛ ترجمة CLI لا تزال جزئية.
- كاش الويب الاختياري: `flutter-turbo cache-web` ثم `flutter-turbo cache-web --reuse`. يتحقق من بصمة الملفات والبيئة والمخرجات دون نسخ البناء. لا يتتبع كل تغيرات الأدوات والاعتماديات الخارجية؛ استخدم البناء العادي للنشر. لا يتجاوز البناء تلقائياً.
- قوالب Homebrew وScoop وتعليمات Winget وMarketplace في [packaging](packaging/README.md). لا تزال تحتاج نشر الحزم والتحقق منها.
- الاختبارات الحقيقية للخدمات السحابية والأنظمة والمحرر تحتاج بيئة وحسابات مناسبة.

### إعادة استخدام مخرجات البناء (تجريبية)

الأوامر `flutter-turbo cache web` و`flutter-turbo cache apk` و`flutter-turbo cache aab` تحفظ بصمات المدخلات والمخرجات. أضف `--reuse` لإعادة الاستخدام الاختيارية دون نسخ ملفات البناء. لا يضمن النظام اكتشاف تغييرات SDK والتوقيع والمكتبات الخارجية، لذلك استخدم البناء العادي للنشر. لا يدعم إعادة استخدام iOS الموقّع. لا تشغّل بناءين متزامنين للمشروع نفسه.

أضيف اختبار بناء Flutter حقيقي للويب وأندرويد عبر GitHub Actions على الأنظمة الثلاثة، ولم يُشغّل هنا. أداة `tools/distribution.py` تولد وصفات Homebrew وScoop من أرشيف إصدار محدد وبصمته، ولا تنشرها تلقائياً.
