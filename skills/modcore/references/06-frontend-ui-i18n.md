# 06 — Frontend UI, Canvas, Media Serving & i18n

## 1. Browser Local File Security (`Not allowed to load local resource`)
- ❌ **Anti-Pattern 1:** Passing raw Windows paths (`C:\Users\...`) or `file:///...` URIs into `<img src>` / `<video src>` from a `http://localhost` web app. Modern Chromium/WebKit blocks `file://` requests from HTTP origins.
- ❌ **Anti-Pattern 2:** Saving machine-specific absolute paths (`C:\Users\<User>\...`) into default/demo project JSON state (breaks on every other machine).
- ✅ **Verified Pattern:**
  - Proxy local media through a backend HTTP endpoint (`/uploads/...` or `/api/media/stream?path=<encoded>`) supporting **HTTP 206 Range requests** for smooth audio/video seeking.
  - Use `URL.createObjectURL(file)` for instant browser previews on `<input type="file">`.
  - Store demo assets as relative paths (`test_assets/...`) resolved via backend fallback chains (absolute user path → project root → `public/`).

---

## 2. Visual Canvas (`@xyflow/react`), Resizing & Simulators
- ❌ **Anti-Pattern (`<NodeResizer />` Corner Clashes):** Default corner-dot resize handles visually clash with `rounded-2xl` node borders, and un-debounced store writes cause size snap-back resets during drag.
- ✅ **Verified Pattern:** Disable ugly corner dots in favor of edge-line resizing with explicit `minWidth`/`minHeight`, and commit resized dimensions to serialized store state only on drag end.
- ✅ **Simulator Fidelity:** Built-in simulators must behave like production (e.g., delay/timer steps need a **Silent Mode** rather than spamming debug lines into the chat window).
- ❌ **Anti-Pattern (HTML Formatting Preview):** Rendering raw markup literally (`<b>Hi</b>`) OR using `dangerouslySetInnerHTML` (XSS vector).
- ✅ **Verified Pattern:** Build a lightweight tag-whitelist parser (`<b>`, `<strong>`, `<i>`, `<em>`, `<code>`, `<pre>`, `<u>`, `<s>`, `<a>`) emitting safe native React DOM nodes.

---

## 3. Vanilla / SPA DOM & CSS Traps
- ❌ **Anti-Pattern 1 (Unclickable / Frozen Buttons):** Binding `addEventListener` inside dynamic re-render functions or overwriting `innerHTML` on containers holding closures—either duplicates listeners per render (freezing UI) or wipes them out.
- ✅ **Verified Pattern:** Register static listeners **strictly once** at startup (`initEventListeners()`); attach `btn.onclick = (e) => { e.stopPropagation(); ... }` directly on newly created dynamic nodes or delegate from a stable parent.
- ❌ **Anti-Pattern 2 (FontAwesome `<i>` `::before` Overlap):** Assigning `innerHTML` onto `<i class="fa-solid fa-microchip">` leaves the FontAwesome `::before` glyph rendering behind the injected HTML!
- ✅ **Verified Pattern:** Wrap icons inside a neutral `<span class="icon-slot">` and swap the entire inner element per mode.

---

## 4. Multi-Language i18n, Modal Layouts & Theme Hierarchy
- ❌ **Anti-Pattern 1 (Truncated Tabs & Touch Flicker):** Putting translated tab labels into rigid `grid-cols-3` + `truncate` (`"Secur..."`) or toggling tabs with `v-if` (destroys/recreates DOM mid-tap).
- ✅ **Verified Pattern:**
  - Use `v-show` for persistent DOM across tab switches.
  - Place tabs in a horizontally scrollable flex row (`flex overflow-x-auto whitespace-nowrap scroll-smooth`) with `min-w-max shrink-0` buttons and tap auto-centering (`scrollIntoView({ behavior: 'smooth', inline: 'center' })`).
  - Keep modal header titles concise with `whitespace-nowrap` so long translations never wrap and break flexbox alignment.
- ❌ **Anti-Pattern 2 (Hardcoded Strings & Native-Language Seeds):** Leaving untranslated labels in dynamic status indicators/toasts or seeding fresh databases in the developer's native language.
- ✅ **Verified Pattern:** Route **every** static and dynamic UI string through centralized locale dictionaries (`navigator.languages` detection) and seed initial sample data in neutral English.
- ✅ **Minimalist OLED Theme:** Pure `#000000` background, `#161616` card surfaces, `#333333` hairline borders, `#FFFFFF` text for high contrast and AMOLED battery savings.
