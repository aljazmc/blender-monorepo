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
| `test.py` | Registers an extension in Blender without installing it, runs its `test_<extension>()` function and unregisters it. |
| `build.py` | Validates an extension and packs it with Blender's own builder into `build/<id>-<version>.zip`. |
| `.github/act/ci.yml` | The local continuous integration workflow. |
| `.github/workflows/publish.yml` | The publishing workflow. Only its `lint` job (ShellCheck and Ruff) is active until there is something to publish. |

## Extensions

`starter/` adds **Add > Starter Cube** to the 3D viewport, which creates a cube with a blue material at the 3D cursor. It also serves as the template for new extensions:

1. Copy `starter/` to `<id>/`.
2. Change `id`, `name` and `tagline` in its manifest, and the operator in `__init__.py`.
3. Add a `test_<id>()` function to `test.py`.

The [manifest reference](https://docs.blender.org/manual/en/latest/advanced/extensions/getting_started.html) describes the remaining fields.

## Usage

Blender and Ruff run in Docker, in [`aljazmc/blender-debian`](https://hub.docker.com/r/aljazmc/blender-debian), the same image the CI uses, so nothing needs to be installed on the host:

```sh
./project.sh test starter     # run the extension's test in Blender
./project.sh build starter    # validate and pack it into build/starter-1.0.0.zip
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

## Publishing

`.github/workflows/publish.yml` stays commented out until there is something to publish, except for its `lint` job, which runs ShellCheck and Ruff on a tag or when started manually. To enable publishing, remove the `# ` at the start of the remaining lines; the publishing job then runs after `lint`.

Once enabled, the workflow runs on GitHub's `ubuntu-latest` with the official build of Blender 5.2.3. Started manually, it tests and packs an extension. On a tag `<extension>-v<version>`, for example `starter-v1.0.0`, it also uploads the package to extensions.blender.org through its [API](https://developer.blender.org/docs/features/extensions/ci_cd/). The header of the file lists the prerequisites for the first run: the first version published manually, and an API token in the repository secret `BLENDER_EXTENSIONS_TOKEN`.

## License

Copyright (c) 2026 aljazmc. Licensed under the [GNU General Public License v3.0 or later](LICENSE), the license of Blender, which [extensions.blender.org](https://docs.blender.org/manual/en/dev/extensions/licenses.html) requires for add-ons.
