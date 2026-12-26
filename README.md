# Hlídač termínů

Android aplikace, která hlídá důležitá data a včas upozorní: technická kontrola,
výměna oleje, narozeniny a svátky, platby, konec záruky, revize. Ke každému
termínu jde přiložit fotka dokladu. Bez přihlašování, zdarma, funguje offline,
data zůstávají v telefonu (localStorage).

- appId: `cz.straka.hlidac`
- Celá aplikace je v `www/index.html` (inline CSS/JS, čeština).
- Upozornění: Capacitor LocalNotifications (`@capacitor/local-notifications`),
  plánují se při startu a po každé změně; v prohlížeči se tiše přeskočí.
- Ikona: kalendář se zvonkem kreslený v `scripts/make-icons.py` (PIL).

## Struktura

```
www/index.html                  celá aplikace
capacitor.config.json           appId cz.straka.hlidac, webDir www
package.json                    @capacitor/core, cli, android v7, local-notifications
scripts/make-icons.py           generuje mipmap ikony + adaptive foreground
.github/workflows/build-aab.yml GitHub Actions build AAB (artefakt hlidac-aab)
```

## Build

Lokálně (potřeba Node 20, Java 21, Android SDK):

```sh
npm install
npx cap add android   # jen poprvé
npx cap sync android
python3 scripts/make-icons.py   # vyžaduje pillow
cd android && ./gradlew bundleRelease
```

Přes GitHub Actions: push do `main` (nebo ruční spuštění workflow „Build AAB“)
sestaví AAB s compile/target SDK 36, minSdk 24, versionCode 1, versionName 1.0
a nahraje artefakt `hlidac-aab` včetně vygenerovaného `upload-keystore.jks`.

**Pozor na podpis:** workflow generuje nový keystore při každém běhu. Pro první
nahrání do Google Play je to v pořádku, ale keystore z artefaktu je nutné
uschovat a všechny další verze podepisovat stejným klíčem (jinak Play aktualizaci
odmítne). Před dalšími verzemi také zvýšit versionCode ve workflow.
