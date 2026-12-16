# FCEUX

This repository contains the FCEUX source code and a GitHub Actions build workflow.

## Source

The original source archive is a one-time bootstrap input. On the first workflow run, GitHub Actions extracts the complete `fceux-master/` tree into the repository root, commits the extracted source files, and removes `fceux-master.zip`. The upstream directory structure, resources, documentation, and licenses are preserved.

## Automated build

GitHub Actions builds the Qt/SDL version of FCEUX for **Linux x86_64** using CMake and Ninja.

- Runs on pushes and pull requests to `main`.
- Can also be started manually from **Actions → Build FCEUX → Run workflow**.
- The compiled executable and staged install package are uploaded as the `fceux-linux-x64` artifact.
- Artifacts are retained for 14 days.

Open the **Actions** tab to see build logs and download the result.

## Build locally (Ubuntu/Debian)

Install the dependencies listed in `.github/workflows/build.yml`, then run:

```bash
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr -DQT=5
cmake --build build --parallel
```

The executable is produced at `build/src/fceux`.

## Upstream

FCEUX is a cross-platform NES/Famicom emulator. See the upstream project at https://github.com/TASEmulators/fceux and https://fceux.com/.
