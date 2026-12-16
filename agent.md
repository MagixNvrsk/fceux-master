# AGENT.md — FCEUX repository

## Project

This repository hosts the FCEUX source code, a cross-platform NES/Famicom emulator. The source is supplied in the initial `fceux-master.zip` archive.

Upstream project: https://github.com/TASEmulators/fceux

## Required repository setup

- Extract the complete contents of `fceux-master.zip` into the repository root.
- Preserve the upstream directory structure, source files, resources, documentation, and licenses.
- Remove the ZIP archive after extraction so the repository contains the usable source tree rather than a duplicate 26 MB archive.
- Keep this file and the repository-specific GitHub Actions workflow.

The first run of `.github/workflows/build.yml` performs this extraction and commits the resulting source tree back to the `main` branch using the workflow token.

## Build system

- Language: C and C++.
- Build system: CMake (minimum 3.16).
- Generator in CI: Ninja.
- GUI/backend: Qt 5 + SDL2.
- CI platform currently configured: Ubuntu 24.04, x86_64.
- Build type: Release.
- Expected executable: `build/src/fceux`.

## GitHub Actions

Workflow: `.github/workflows/build.yml`

Triggers:
- Push to `main`.
- Pull request targeting `main`.
- Manual run via `workflow_dispatch`.

The workflow:
1. Checks out the repository.
2. Extracts the source archive if it is still present.
3. Commits the extracted source tree and removes the archive.
4. Installs Linux build dependencies.
5. Configures and builds FCEUX with CMake/Ninja.
6. Installs into a staging directory.
7. Uploads `fceux-linux-x64.tar.gz` and the executable as the `fceux-linux-x64` Actions artifact.

## Development rules

- Do not replace or delete upstream source files without a clear reason.
- Keep source changes separate from CI/build configuration changes.
- Do not commit generated build directories, binaries, ROMs, or temporary packages.
- Keep the upstream license and copyright notices intact.
- When changing build flags or dependencies, update `README.md` and this file.
- Verify builds from GitHub Actions logs; a workflow file being committed does not mean the build has passed.

## Remaining verification

- Run the workflow and confirm that archive extraction is committed to `main`.
- Confirm the CMake configure and compile stages succeed.
- Download and test the Linux x86_64 artifact.
- Add Windows and macOS build jobs only after their toolchain/dependency setup is validated.
