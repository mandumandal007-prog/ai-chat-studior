# AI Chat Studio

Apni API key aur apne connectors ke saath ek Android AI chat app (Kotlin + Jetpack Compose, Material 3).

## Features

- **Providers**: DeepSeek, OpenAI + apne kitne bhi OpenAI-compatible endpoints
- **Connectors**: MCP server (tools) + Website (page padhna) + Login (OAuth2 PKCE)
- **Attachments**: gallery photo, camera, koi bhi file — images/PDF pages vision model ko, text/code files inline
- Streaming replies, Stop button
- Markdown: code blocks + copy, bold, inline code, headings
- **Voice**: mic se bol ke message bhejo + AI ka jawab bol ke sunao (TTS)
- Chat history, auto title, timestamps, pin chats
- **Search**: chat history mein live search (home screen search bar)
- 19+ settings: accent color, font size, compact bubbles, temperature, top-p, max tokens,
  context limit, streaming, markdown, code copy, timestamps, auto scroll, haptics,
  auto title, delete confirmation, export format, theme
- Multiple accent colors + light/dark/AMOLED/neon themes
- Chat export `.md` / `.txt`
- Sab kuch phone me — koi beech ka server nahi

## Connectors

**MCP server**: `https://mcp.example.com/mcp` — Refresh par tools ki list, jo chahiye wahi on.

**Website**: bas page ka URL — model ke paas `read_<naam>` tool ban jata hai.

**Login (OAuth)**: authorize URL, token URL, client ID, scope, redirect URI.
Google ke liye dialog me "Google preset" button hai (Gmail + Drive scopes).

## Permissions

The app asks for several Android permissions so the in-app AI agent can act on
your own device when you enable it. None of this leaves your phone — there's
no backend server.

| Permission | Used for |
|---|---|
| Internet / network state | Talking to your chosen AI provider & connectors |
| Camera | Attaching photos, scanning |
| Microphone | Voice input |
| Contacts | Agent tools that need to look up a contact |
| Call phone / Send SMS | Agent tools that place calls or send texts you ask for |
| Calendar | Agent tools that read/create calendar events |
| Media images/video/audio | Attaching files from your gallery |
| Notifications (listener) | "Read notifications" agent feature |
| Accessibility service | "Agent" automation feature that can tap/scroll on your behalf |

Every one of these is optional for basic chat — you only need to grant the
ones for features you actually use (Settings → Connectors / Tools).

## Local build

Requirements: **JDK 17**, **Android SDK 35** (via Android Studio), minSdk 26.

```bash
git clone https://github.com/mandumandal007-prog/ai-chat-studior.git
cd ai-chat-studior
unzip ai-chat-studio-project.zip -d .   # source lives inside this zip
./gradlew assembleDebug
```

The debug APK lands in `app/build/outputs/apk/debug/`. Or just open the
unzipped folder in Android Studio and hit **Run**.

### Why is the source in a zip?

The CI workflow (`.github/workflows/build-apk.yml`) unzips
`ai-chat-studio-project.zip` before every build, so that's the single source
of truth committed to the repo. If you're editing locally, unzip it once,
make your changes inside, then re-zip and commit `ai-chat-studio-project.zip`.

## APK

Har push par GitHub Actions APK banata hai: **Actions → Build APK → Artifacts**, ya **Releases**.

Android 8.0 (API 26) aur upar.

## Contributing

Bug reports, feature requests and PRs are welcome — see
[CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
