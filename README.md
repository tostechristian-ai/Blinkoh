# Blinkoh

![Blinkoh game artwork](www/banner.png)

Blinkoh is a neon sci-fi brick-breaker with an adventure stage loop. Clear rooms, choose encounters, and play with touch or desktop controls.

## Play

[Open the GitHub Pages demo](https://tostechristian-ai.github.io/Blinkoh/)

The Pages workflow deploys `www/` from `main`. A repository owner must first enable GitHub Pages with **Settings → Pages → Build and deployment → Source: GitHub Actions**; the demo link will work after a successful deployment.

## Android APK

Download the latest **Blinkoh-Android-APK** artifact from the repository's [Actions](https://github.com/tostechristian-ai/Blinkoh/actions) page. Version-tag builds also attach the APK to their [GitHub Release](https://github.com/tostechristian-ai/Blinkoh/releases).

The APK built by CI is a debug/sideloadable build and is not Play Store signed. For a signed release later, add the keystore as a protected GitHub Actions secret (for example, base64-encoded `ANDROID_KEYSTORE_BASE64`) and add `ANDROID_KEY_ALIAS`, `ANDROID_KEYSTORE_PASSWORD`, and `ANDROID_KEY_PASSWORD` secrets. Decode the keystore in the workflow, configure Gradle signing properties from those secrets, and build with `./gradlew assembleRelease`; never commit a keystore or passwords.

## Run locally

Python 3 can serve the static game without installing dependencies:

```sh
python -m http.server 8000 --directory www
```

Then open <http://localhost:8000>.

To build the Android app locally, install Node.js 20, Java 17, and the Android SDK, then run:

```sh
npm install
python -m pip install Pillow
python scripts/prepare-android-assets.py
npx cap add android
npx @capacitor/assets generate --android --assetPath assets \
  --iconBackgroundColor "#020617" \
  --iconBackgroundColorDark "#020617" \
  --splashBackgroundColor "#020617" \
  --splashBackgroundColorDark "#020617"
npx cap sync android
python scripts/configure-android.py
cd android
./gradlew assembleDebug
```

The Android launcher icon is generated from the provided square `www/icon.png`. The splash artwork is generated from `www/banner.png`.
