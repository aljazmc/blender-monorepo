# blender-monorepo

[![License: GPL v3 or later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Blender: 4.2+](https://img.shields.io/badge/Blender-4.2%2B-e87d0d?logo=blender&logoColor=white)](https://www.blender.org/)
[![Output: extension .zip](https://img.shields.io/badge/output-extension%20.zip-0a7bbb)](#usage)
[![Docker: aljazmc/blender-debian](https://img.shields.io/badge/Docker-aljazmc%2Fblender--debian-2496ed?logo=docker&logoColor=white)](https://hub.docker.com/r/aljazmc/blender-debian)
[![CI: local, act](https://img.shields.io/badge/CI-local%2C%20act-6b4fbb?logo=githubactions&logoColor=white)](#continuous-integration)

A monorepo of Blender extensions for [extensions.blender.org](https://extensions.blender.org/). Each extension has its own folder; a shared test runner and packer sit at the root.

## Repository layout

| Path | Purpose |
| --- | --- |
| `<extension>/` | One extension: `blender_manifest.toml` and an `__init__.py` with `register()` and `unregister()`, for example `starter/`. The folder name matches the `id` in the manifest. |
| `<extension>/tests/` | The extension's own tests, which the manifest's `paths_exclude_pattern` leaves out of its package. |
| `tests/` | The universal tests, which every extension passes. It is not an extension. |
| `test.py` | Registers an extension in Blender without installing it, runs the universal tests of `tests/` and then the extension's own tests, and unregisters it. A test is a function `test_<what>(module, folder)` in a file `test_<what>.py`. |
| `build.py` | Validates an extension and packs it with Blender's own builder into `build/<id>-<version>.zip`. |
| `.github/act/ci.yml` | The local continuous integration workflow. |
| `.github/packages.sh` | The packages, their versions and release tags, shared by the local CI and the release workflow. |
| `.github/workflows/publish.yml` | The release workflow. Only its `lint` job (ShellCheck and Ruff) is active until there is something to release. |

## Extensions

`starter/` adds **Add > Starter Cube** to the 3D viewport, which creates a cube with a blue material at the 3D cursor. It also serves as the template for new extensions:

1. Copy `starter/` to `<id>/`.
2. Change `id`, `name` and `tagline` in its manifest, and the operator in `__init__.py`.
3. Change the tests in its `tests/` folder.

The [manifest reference](https://docs.blender.org/manual/en/latest/advanced/extensions/getting_started.html) describes the remaining fields.

## Usage

Blender and Ruff run in Docker, in [`aljazmc/blender-debian`](https://hub.docker.com/r/aljazmc/blender-debian), the same image the CI uses, so nothing needs to be installed on the host:

```sh
./project.sh test starter     # run the extension's test in Blender
./project.sh build starter    # validate and pack it into build/starter-1.0.0.zip
./project.sh check [name]     # test and build every extension, or one, as the release workflow does
./project.sh lint             # lint with Ruff
./project.sh fix              # apply Ruff's fixes
./project.sh blender <args>   # run any Blender command, e.g. ./project.sh blender --version
./project.sh clean [-n]       # remove build/ and the caches (-n only lists them)
./project.sh shell            # open a shell in the container
```

`docker-compose.yml` runs every command as the host user on the repository, so the files it writes belong to that user. The image is pinned by tag and digest. `build/` is ignored by git. To try a package in Blender, use **Edit > Preferences > Get Extensions > Install from Disk**.

`clean` removes only files that git ignores and does not track, so it never touches a committed file or a secret. It works from any directory and prints nothing unless something fails.

## Continuous integration

The CI runs locally only, with [act](https://github.com/nektos/act), never on GitHub:

```sh
gh act --trust-project-actrc
```

act reads `.actrc`, which runs `.github/act/ci.yml` in `aljazmc/blender-debian`. Without `--trust-project-actrc`, act ignores the container options in `.actrc`, which mount the output volume. The workflow lints with Ruff, tests and packs every extension, and copies the packages to the `blender-monorepo-ci` Docker volume, under `build/`.

## Naming conventions

An extension's folder is named after the `id` in its `blender_manifest.toml`, the name it has on extensions.blender.org, and its `version` is a semantic version. A release is tagged `<id>-v<version>`, and its file is `<id>-<version>.zip`, as Blender's own `extension build` names it: for example, `starter-v1.0.0` and `starter-1.0.0.zip`.

## Releases

Each extension is a package of its own: it is tested, versioned and released independently, while the tooling at the root is shared. `.github/packages.sh` defines the packages, the folders with a `blender_manifest.toml`, for the local CI and the release workflow alike:

```sh
.github/packages.sh list                 # the packages
.github/packages.sh tag starter          # the release tag of one, starter-v1.0.0
.github/packages.sh unreleased           # the packages whose version has no release yet
```

`.github/workflows/publish.yml` releases on every push to `main`: each package whose version has no tag `<package>-v<version>` yet is tested and packed, released on GitHub with that tag, its `.zip`, and the commits since its previous release as notes, and uploaded to extensions.blender.org through its [API](https://developer.blender.org/docs/features/extensions/ci_cd/). Raising a package's version is therefore what releases it; a package that changed without a new version only produces a warning. A failed job can be rerun, as it keeps the release of its first run. To run the same checks locally, before raising a version or at any other time, use `./project.sh check`, or `./project.sh check <package>` for one package.

The workflow stays commented out until there is something to release, except for its `lint` job, which runs ShellCheck and Ruff on every push to `main`. To enable it, remove the `# ` at the start of the remaining lines; the header of the file lists what has to be set up before the first run. The workflow runs on GitHub's `ubuntu-latest` with the official build of Blender 5.2.3.

## License

Copyright (c) 2026 aljazmc. Licensed under the [GNU General Public License v3.0 or later](LICENSE), the license of Blender, which [extensions.blender.org](https://docs.blender.org/manual/en/dev/extensions/licenses.html) requires for add-ons.
