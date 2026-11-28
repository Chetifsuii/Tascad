# Tascad — build it on your PC and publish to GitHub

## 0. One-time setup (Windows)
1. Install Rust: https://rustup.rs  (run rustup-init.exe, defaults are fine)
2. Install "Visual Studio Build Tools 2022" -> tick "Desktop development with C++"
3. Install Git: https://git-scm.com
4. Reboot once.

(Linux: `sudo apt install build-essential pkg-config libssl-dev libgtk-3-dev libxkbcommon-dev libwayland-dev` then rustup.)

## 1. Put your GitHub username in
Open a terminal in this folder and run (replace the name):
    bash rebrand.sh YOUR_GITHUB_USERNAME
(Windows: use "Git Bash". It only replaces the placeholder TASCAD_GITHUB_USER.)

## 2. Build
    cargo build --release
First build: 15–40 minutes on an i5 13th gen (it compiles ~1000 crates). Later builds: 1–3 minutes.
Result: target\release\Tascad.exe   -> double-click it.

## 3. Publish to GitHub
    git remote remove origin
    git remote add origin https://github.com/YOUR_GITHUB_USERNAME/Tascad.git
    git add -A
    git commit -m "Tascad: rebrand of OpenCADStudio, bright theme, new logo"
    git push -u origin main
Create the empty repo "Tascad" on github.com first (Public, no README).

## 4. Get installers automatically (optional)
The repo already contains GitHub Actions workflows in .github/workflows that build
Windows / Linux / macOS packages. Push a tag and GitHub builds them for you:
    git tag v2026.47.0
    git push origin v2026.47.0

## Must-keep (GPL v3)
Keep LICENSE and THIRD_PARTY.md, and keep the "fork of OpenCADStudio" line in README.
Everything else is yours to change.
