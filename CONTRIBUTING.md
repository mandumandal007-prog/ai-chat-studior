# Contributing to AI Chat Studio

Thanks for your interest in improving AI Chat Studio! This is a personal Android
project, but contributions, bug reports and ideas are welcome.

## Getting started

1. Fork the repo and clone your fork.
2. Open the project folder (`ai-chat-studio-project.zip` extracted, or use
   the already-unzipped source) in Android Studio (Giraffe or newer).
3. Make sure you have JDK 17 and Android SDK 35 installed.
4. Run `./gradlew assembleDebug` to build a debug APK, or run the app
   directly from Android Studio.

See the [README](README.md#local-build) for full build instructions.

## Making changes

- Keep pull requests focused — one feature or fix per PR.
- Match the existing code style (Kotlin + Jetpack Compose, Material 3).
- If you change or add a permission in `AndroidManifest.xml`, explain why in
  your PR description.
- Test your change on a real device or emulator before opening a PR.

## Reporting bugs / requesting features

Please use the issue templates under **Issues → New issue**. Include:

- Android version and device model (for bugs)
- Steps to reproduce
- Screenshots or logs if relevant

## Code of conduct

Be respectful and constructive. No harassment, spam, or off-topic content.

## License

By contributing, you agree that your contributions will be licensed under the
project's [MIT License](LICENSE).
