# 05 — Android Native, WebView & Mobile Engineering

## 1. WebView `ACTION_PROCESS_TEXT` & Tablet `FloatingToolbar` Glitch
- **Symptom:** Selecting text inside `<textarea>` or notes in Android WebViews (Capacitor/Cordova) spawns a floating overlay (often showing third-party app icons like DeepL/Translate) that inflates across 10"–12" tablet screens due to Chromium CSS-to-physical pixel coordinate miscalculations.
- ❌ **Failed Workarounds:**
  - Adding inline HTML "Copy / Select" helper bars above/below inputs (clutters UI, collides with virtual IME keyboard, stutters on resize).
  - Toggling CSS `user-select` (if text stays selectable, Chromium still invokes native `ActionMode`).
- ✅ **Verified Pattern:** Clear the `ActionMode` menu in `MainActivity.java` and handle copy/paste via native clipboard plugins (`@capacitor/clipboard`):
  ```java
  @Override
  public void onActionModeStarted(ActionMode mode) {
      Menu menu = mode.getMenu();
      if (menu != null) {
          menu.clear();
      }
      super.onActionModeStarted(mode);
  }
  ```

---

## 2. Android 12+ Splash Screen Aspect Ratio Distortion
- ❌ **Anti-Pattern:** Using legacy `android:windowBackground` bitmap drawables—Android 12+ stretches bitmaps to fill screen dimensions, squashing logos vertically/horizontally.
- ✅ **Verified Pattern:** Migrate to `androidx.core:core-splashscreen` with 1:1 circular/square adaptive vector drawables and `gravity="center"` in `styles.xml` and icon background XMLs.

---

## 3. Background Downloads, Storage Scans & Thermal Lifecycle
- ❌ **Anti-Pattern:** Downloading multi-hundred-MB files inside Dart/JS HTTP isolates—Android Doze and App Standby freeze or kill connections when the screen turns off or the app minimizes.
- ✅ **Verified Pattern:**
  - Bridge large downloads via `MethodChannel` to native `android.app.DownloadManager` so transfers continue reliably in the background with system notification progress.
  - Scan multiple directories before prompting downloads (internal app data, scoped external `Android/data/<pkg>/files/`, public `/storage/emulated/0/Download/`) so manually side-loaded files are detected automatically.
  - **RAM Telemetry & Grace Timer:** Query `ActivityManager.getMemoryInfo()` natively via `MethodChannel` for accurate device tiering. If the user backgrounds/locks the phone mid-generation, complete the active turn and unload heavy in-RAM models after a **15-second idle grace timer** to prevent thermal throttling and battery drain.

---

## 4. Offline-First Cryptography, Biometrics & APK Upgrades
- ✅ **Offline Security Stack:** Reactive IndexedDB (`Dexie.js`) + Web Crypto API (`AES-256-GCM` with `PBKDF2`, 100,000 iterations, SHA-256) + native `androidx.biometric:biometric` `BiometricPrompt` backed by TEE / StrongBox keystore.
- ✅ **In-Place APK Upgrades:** Maintain identical signing keystores, explicit package IDs, and monotonically incrementing `versionCode` / `build` numbers so upgrades preserve local databases and downloaded models without uninstalling.
- ✅ **Build Path Rule (Windows):** Isolate Android/Flutter/Gradle build trees under pure ASCII root paths (`C:\src\<app>`)—see [04-windows-os-automation.md](./04-windows-os-automation.md).
