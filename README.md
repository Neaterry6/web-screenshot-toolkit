# 📸 Web Screenshot Toolkit

[![CI](https://github.com/Neaterry6/web-screenshot-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/web-screenshot-toolkit/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Screenshot and screen-record websites at any angle — mobile, tablet, PC, landscape or portrait — powered by Playwright.

Part of the open-source toolkit by [Neaterry6](https://github.com/Neaterry6) — see the profile for the full suite (scrapers, builders, security, screenshot and media tools).

## ✨ Features

- Presets: `mobile`, `mobile-large`, `tablet`, `laptop`, `desktop`, `ultrawide`
- Orientation flip: `--orientation landscape|portrait` for every preset
- Full-page screenshots, dark mode, device scale factor (retina)
- Video recording of the page session (WebM) with `--video`
- Wait for load/network idle, custom delay, hide scrollbars
- Batch mode: many URLs × many presets in one run

## 📦 Install

Requires Python 3.10+.

```bash
pip install git+https://github.com/Neaterry6/web-screenshot-toolkit
```

Or from a clone (editable, for development):

```bash
git clone https://github.com/Neaterry6/web-screenshot-toolkit
cd web-screenshot-toolkit
pip install -e .
```

> **Note:** screenshots/recording need Playwright's Chromium: `pip install playwright && playwright install chromium` (one-time, ~150 MB). The CLI itself installs with pip as usual.

## 🚀 Usage

```bash
pip install playwright && playwright install chromium
web-screenshot https://example.com --preset mobile -o shot.png
web-screenshot https://example.com --preset desktop --orientation portrait --fullpage --dark
web-screenshot https://example.com --preset tablet --video ./recordings --wait 2000
web-screenshot --list-presets
```

Run `web-screenshot --help` for every option.

## ⚖️ Responsible use

Only use this tool on sites, media, devices and files you own or have explicit permission to work with. No DRM, paywall or access-control bypass. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
pip install -e .
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).
