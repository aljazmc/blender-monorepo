#!/bin/bash

## Blender and Ruff of blender-monorepo, in Docker (aljazmc/blender-debian, as in the CI):
##
##   ./project.sh test <extension>     run the extension's test in Blender
##   ./project.sh build <extension>    validate it and pack it into build/<id>-<version>.zip
##   ./project.sh lint                 lint with Ruff, as the CI does
##   ./project.sh fix                  write the fixes of Ruff
##   ./project.sh blender <args>       run Blender, e.g. ./project.sh blender --version
##   ./project.sh shell                a shell in the container

set -euo pipefail

cd "$(dirname "$0")"

export HOST_UID HOST_GID
HOST_UID=$(id -u)
HOST_GID=$(id -g)

run() {
    docker compose --progress quiet run --rm blender "$@"
}

## need <command> <extension>: stops with the usage when no extension is given
need() {
    [ -n "${2:-}" ] || { echo "usage: ./project.sh $1 <extension>" >&2; exit 1; }
}

case "${1:-}" in
    test) need test "${2:-}"; run blender -b --factory-startup --python-exit-code 1 -P test.py -- "$2" ;;
    build) need build "${2:-}"; run python3 build.py "$2" ;;
    lint) run ruff check --no-cache . ;;
    fix) run ruff check --no-cache --fix . ;;
    blender) shift; run blender "$@" ;;
    shell) run bash ;;
    *)
        sed -n '3,/^$/s/^## \{0,1\}//p' "$0"
        exit 1
        ;;
esac
