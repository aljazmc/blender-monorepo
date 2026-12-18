# blender-monorepo

[![License: GPL v3 or later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Blender: 4.2+](https://img.shields.io/badge/Blender-4.2%2B-e87d0d?logo=blender&logoColor=white)](https://www.blender.org/)
[![Output: extension .zip](https://img.shields.io/badge/output-extension%20.zip-0a7bbb)](#running-things)
[![Docker: aljazmc/blender-debian](https://img.shields.io/badge/Docker-aljazmc%2Fblender--debian-2496ed?logo=docker&logoColor=white)](https://hub.docker.com/r/aljazmc/blender-debian)
[![CI: local, act](https://img.shields.io/badge/CI-local%2C%20act-6b4fbb?logo=githubactions&logoColor=white)](#ci)

Blender extensions for [extensions.blender.org](https://extensions.blender.org/): one folder an extension, and a test runner and a packer at the root.

| Path | What it is |
| --- | --- |
| `<extension>/` | An extension: `blender_manifest.toml` and `__init__.py` with `register()` and `unregister()`, e.g. `starter/`. The folder is named after the manifest's `id`. |
| `test.py` | Registers an extension in Blender without installing it, runs `test_<extension>()` of `test.py` and unregisters it. |
| `build.py` | Validates an extension and packs it with Blender's own builder into `build/<id>-<version>.zip`. |
| `.github/act/ci.yml` | The local CI. |
| `.github/workflows/publish.yml` | Publishing, commented out until there is something to publish, but for its job `lint`, ShellCheck and Ruff. |

## An extension

`starter/` adds **Add > Starter Cube** to the 3D viewport: a cube with a blue material at the 3D cursor. A new extension: copy `starter/` to `<id>/`, change `id`, `name` and `tagline` in its manifest and the operator in `__init__.py`, and add a `test_<id>()` to `test.py`. See the [manifest reference](https://docs.blender.org/manual/en/latest/advanced/extensions/getting_started.html) for the other fields.

## Running things

Blender and Ruff run in Docker, in [`aljazmc/blender-debian`](https://hub.docker.com/r/aljazmc/blender-debian), the image of the CI, nothing is installed on the host:

```sh
./project.sh test starter     # run its test in Blender
./project.sh build starter    # build/starter-1.0.0.zip
./project.sh lint             # lint with Ruff
./project.sh fix              # write the fixes of Ruff
./project.sh blender <args>   # any Blender command, e.g. ./project.sh blender --version
./project.sh clean [-n]       # remove build/ and the caches (-n only lists it)
./project.sh shell            # a shell in the container
```

`clean` removes only what git ignores and does not track, so never a committed file or a secret, works from whichever directory it is run, and prints nothing unless something fails.

`docker-compose.yml` runs them as the host user on the repository; `build/` is ignored by git. To try a package in Blender: **Edit > Preferences > Get Extensions > Install from Disk**.

## CI

The CI is local only, run from the root with `gh act --trust-project-actrc` ([act](https://github.com/nektos/act)), never on GitHub. It reads `.actrc`; act ignores its container options, which mount the volume, without `--trust-project-actrc`. `.actrc` runs `.github/act/ci.yml` in `aljazmc/blender-debian`: it lints with Ruff, tests and packs every extension and copies the packages into the `blender-monorepo-ci` Docker volume, under `build/`.

## Publishing

`.github/workflows/publish.yml` is commented out until there is something to publish, but for its job `lint`, ShellCheck and Ruff, which runs on a tag or by hand: remove the `# ` at the start of the other lines to enable the rest, which then runs after `lint`. Enabled, it runs on GitHub's own `ubuntu-latest`, with the official build of Blender 5.2.3 installed there: run by hand, it tests and packs an extension; on a tag `<extension>-v<version>`, e.g. `starter-v1.0.0`, it also uploads the package to extensions.blender.org through its [API](https://developer.blender.org/docs/features/extensions/ci_cd/). The top of the file lists what it needs before the first run: the first version published by hand and a token in the secret `BLENDER_EXTENSIONS_TOKEN`.

## License

Copyright (c) 2026 aljazmc. Licensed under the [GNU General Public License v3.0 or later](LICENSE), the license of Blender, which [extensions.blender.org](https://docs.blender.org/manual/en/dev/extensions/licenses.html) requires of add-ons.
