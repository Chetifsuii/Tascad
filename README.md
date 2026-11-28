<p align="center"><img src="site/icon-192.png" width="96" alt="Tascad"></p>
<h1 align="center">Tascad</h1>
<p align="center">A free, open-source 2D/3D CAD — opens and saves DWG and DXF. Bright, simple, fast. Built in Rust with GPU rendering.</p>

## Features
- Open / save **DWG** and **DXF** (AutoCAD 2018+ compatible)
- 2D drafting: lines, polylines, arcs, circles, hatches, dimensions, blocks, layers, xrefs
- 3D solids, surfaces, visual styles
- Bright **Tascad Light** theme by default (dark themes still available: `COLORSCHEME`)
- Runs on Windows, Linux, macOS and in the browser (WebAssembly)
- Command line like AutoCAD (`L`, `PL`, `C`, `TR`, `O`, ...)

## Build from source
```bash
# 1. Install Rust: https://rustup.rs
# 2. Build
git clone https://github.com/TASCAD_GITHUB_USER/Tascad
cd Tascad
cargo build --release
# binary: target/release/Tascad(.exe)
```

## License
Tascad is free software under the **GNU GPL v3** — see [LICENSE](LICENSE).

Tascad is a fork of [OpenCADStudio](https://github.com/HakanSeven12/OpenCADStudio),
Copyright (C) Hakan Seven and contributors. Modifications Copyright (C) 2026 the Tascad authors.
Third-party components are listed in [THIRD_PARTY.md](THIRD_PARTY.md).
