"""A universal test, for every extension."""

import os
import tomllib


def test_manifest(module, folder):
    """The manifest names the extension after its folder and leaves its tests
    out of the package."""
    with open(os.path.join(folder, "blender_manifest.toml"), "rb") as file:
        manifest = tomllib.load(file)
    assert manifest["id"] == os.path.basename(folder), manifest["id"]
    excluded = manifest.get("build", {}).get("paths_exclude_pattern", [])
    assert "/tests/" in excluded, "[build] paths_exclude_pattern lacks /tests/"
