# Homebrew tap

```sh
brew install amir-habibvand/tap/pst
brew install amir-habibvand/tap/klid
brew install amir-habibvand/tap/fnd
```

| Formula | Description |
|---|---|
| [pst](https://github.com/amir-habibvand/pst) | A private, keyboard-first clipboard manager for macOS |
| [klid](https://github.com/amir-habibvand/klid) | A keyboard-first password manager for macOS |
| [fnd](https://github.com/amir-habibvand/fnd) | A keyboard-first file search for macOS |

On Macs with Apple silicon and macOS 15 or later, Homebrew installs a ready-made build of releases that have one. Otherwise it builds the app from source, which takes a few minutes. To always build from source, add `--build-from-source`.

## Releases

The apps share the [release workflow](.github/workflows/release.yml) in this repository. It tests the app, raises its version, publishes a GitHub release with the notes from `CHANGELOG.md`, updates the formula here, and moves the app's `release` branch, from which its website is published. Then it builds the app with Homebrew on macOS 26 and macOS 15, attaches these builds ("bottles") to the release, and adds them to the formula. If that part fails, people can still install the app from source: choose **Re-run failed jobs** to try again. Each app starts it from its own **Release** workflow.

A new app needs a `CHANGELOG.md`, a copy of another app's `.github/workflows/release.yml`, `Formula/<name>.rb` here and `packaging/<name>.rb` there, and the secret `TAP_KEY`: a deploy key that can write to this repository.
