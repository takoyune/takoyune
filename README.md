<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <img src="./assets/hero-light.svg" alt="Mizutani Yume (@takoyune)" width="100%">
</picture>

I build preservation tools, local private servers, offline-first Android apps, and async media utilities.
Most projects focus on keeping software, archives, and reading workflows running locally without external dependencies.

### Core Ecosystems

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/ecosystems-dark.svg">
  <img src="./assets/ecosystems-light.svg" alt="Core ecosystems overview" width="100%">
</picture>

```mermaid
flowchart LR
    Scenes["GardenSandbox-Scenes (Community .bin Repo)"]
    PC["GardenSandbox (PC · BepInEx + Server)"]
    Android["GardenSandbox-Android (Android · Local Server APK)"]
    Scenes --> PC
    Scenes --> Android
```

### Projects

#### Preservation & Reverse Engineering

| Project | Description | Details |
| :--- | :--- | :--- |
| [GardenSandbox](https://github.com/takoyune/GardenSandbox) | Local sandbox server, dual-source `.bin` scene sync, and BepInEx redirect plugin | `C#` · `23 releases` |
| [GardenSandbox-Android](https://github.com/takoyune/GardenSandbox-Android) | Standalone local private server APK, API spec, and embedded Java server | `Java` · `13★` |
| [GardenSandbox-Scenes](https://github.com/takoyune/GardenSandbox-Scenes) | Community episode `.bin` scene repository | `9★` · `3 forks` |
| [GarEx](https://github.com/takoyune/GarEx) | Modern visual novel resource library and CLI inspired by GARbro | `Python / C#` · `5 releases` |

#### Media, Reading & Offline Utilities

| Project | Description | Details |
| :--- | :--- | :--- |
| [asmr.one-downloader](https://github.com/takoyune/asmr.one-downloader) | Async CLI/TUI downloader with resumable chunks, tagging, and built-in player | `Python / TS` · `31★` |
| [Hashimon](https://github.com/takoyune/Hashimon) | Offline Android APK installer powered by Shizuku; zero root, internet, or storage perms | `Kotlin` |
| [TeleVault](https://github.com/takoyune/TeleVault) | Self-hosted zero-trust private cloud using Telegram as backend | `JS / Python` |
| [NarrativeOS](https://github.com/takoyune/NarrativeOS) | Local toolkit for managing, scraping, and compiling Light Novels into EPUBs | `JS / Python` |
| [Rawlazy-DL](https://github.com/takoyune/Rawlazy-DL) | Manga downloader with Rich UI and headless Chrome fallback | `Python` · `3★` |
| [Chrome-Extensions](https://github.com/takoyune/Chrome-Extensions) | Manifest V3 extensions and desktop utilities | `JS / Python` |

### Stack

`Python` · `C#` · `Java` · `Kotlin` · `JavaScript / TypeScript` · `FastAPI` · `Jetpack Compose` · `BepInEx`

### Support

If any of these tools save you time, you can help fund ongoing maintenance and server costs.

[![GitHub Sponsors](https://img.shields.io/badge/GitHub%20Sponsors-takoyune-5b6b7f?style=flat-square&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/takoyune)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-takoyune-6f7d8c?style=flat-square&logo=kofi&logoColor=white)](https://ko-fi.com/takoyune)
[![Saweria](https://img.shields.io/badge/Saweria-takoyune-7a8a78?style=flat-square)](https://saweria.co/takoyune)
<!-- Note: Double-check the Ko-fi and Saweria handles if different from `takoyune`. -->

---

Contact: [takoyune@gmail.com](mailto:takoyune@gmail.com)
