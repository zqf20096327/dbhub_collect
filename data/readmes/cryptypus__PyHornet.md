<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/branding/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/branding/banner-light.svg" />
    <img alt="PyHornet" src="assets/branding/banner-dark.svg" width="100%" />
  </picture>

  <br />

  <img alt="PyHornet Icon" src="assets/icons/pyhornet.svg" width="84" />

  <h1>PyHornet</h1>

  <p><strong>Windows-native Python runtime inspection, injection, and debugging.</strong></p>

  <p>
    <a href="https://github.com/cryptypus/PyHornet/releases"><img alt="Release" src="https://img.shields.io/badge/RELEASE-V0.2.0-10b981?style=for-the-badge&labelColor=2b313a" /></a>
    <img alt="Platform" src="https://img.shields.io/badge/PLATFORM-WINDOWS%20X64-2563eb?style=for-the-badge&labelColor=2b313a" />
    <a href="https://github.com/cryptypus/PyHornet-SDK"><img alt="Python SDK" src="https://img.shields.io/badge/PYTHON%20SDK-PYHORNET--SDK-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=2b313a" /></a>
    <a href="https://github.com/cryptypus/PyHornetMCP"><img alt="MCP Server" src="https://img.shields.io/badge/MCP-PYHORNETMCP-7c3aed?style=for-the-badge&labelColor=2b313a" /></a>
    <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/LICENSE-MIT-64748b?style=for-the-badge&labelColor=2b313a" /></a>
  </p>

  <p>
    <img alt="Rust" src="https://img.shields.io/badge/Rust-2024-b7410e?style=flat-square&logo=rust&logoColor=white&labelColor=1c2026" />
    <img alt="Python" src="https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white&labelColor=1c2026" />
    <img alt="Tauri" src="https://img.shields.io/badge/Tauri-2-24C8D8?style=flat-square&logo=tauri&logoColor=24C8D8&labelColor=1c2026" />
    <img alt="React" src="https://img.shields.io/badge/React-19-087ea4?style=flat-square&logo=react&logoColor=61DAFB&labelColor=1c2026" />
    <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-5-3178C6?style=flat-square&logo=typescript&logoColor=white&labelColor=1c2026" />
    <img alt="SQLite" src="https://img.shields.io/badge/SQLite-bundled-003B57?style=flat-square&logo=sqlite&logoColor=white&labelColor=1c2026" />
  </p>

  <p>
    <a href="#install">Install</a> ·
    <a href="#screenshots">Screenshots</a> ·
    <a href="#quick-start">Quick Start</a> ·
    <a href="#docs">Docs</a> ·
    <a href="#build">Build</a> ·
    <a href="https://github.com/cryptypus/PyHornet-SDK">Python SDK</a> ·
    <a href="https://github.com/cryptypus/PyHornetMCP">MCP Server</a>
  </p>
</div>

---

## Install

1. Download `PyHornet-Setup.exe` from [Releases](https://github.com/cryptypus/PyHornet/releases).
2. Run the installer.

```powershell
# Silent per-user install
.\PyHornet-Setup.exe --install-dir "C:\Tools\PyHornet" --silent --scope user
```

## Screenshots

### Runtime Inspector
![Runtime Inspector](assets/screenshots/studio-inspector.png)

### Live Memory Scanner
![Live Memory Scanner](assets/screenshots/studio-memory.png)

### Runtime Injection
![Runtime Injection](assets/screenshots/studio-injection.png)

### Debugger
![Debugger](assets/screenshots/studio-debugger.png)

### Process Discovery
![Process Discovery](assets/screenshots/studio-processes.png)

### File Analyzer
![File Analyzer](assets/screenshots/studio-analyzer.png)

## Quick Start

```powershell
pyhornet scan
pyhornet detect .\dist\MyApp.exe
pyhornet inject run --pid 4820 --code "import sys; print(sys.version)"
pyhornet debug launch .\examples\sample_app\app.py --stop-on-entry --bp 18
```

## Docs

[Index](docs/README.md) · [Runtime Injection](docs/runtime-injection.md) · [Debugging](docs/debugging.md) · [CLI Reference](docs/cli-reference.md) · [Use Cases](docs/use-cases.md) · [Architecture](docs/architecture.md) · [Examples](examples/)

## Build

Requires Windows 10/11 (x64), Rust (MSVC + Windows SDK), Node.js 20+, `pnpm`, WebView2, and Python 3.9+.

```powershell
Push-Location studio; pnpm install; pnpm run build; Pop-Location
cargo build --release -p pyhornet-cli
cargo build --manifest-path studio\src-tauri\Cargo.toml --release
cargo build --release -p pyhornet-setup
```

```powershell
cargo test --workspace
```

## License

[MIT](LICENSE)
