"""Validates an extension and packs it with Blender's own builder into
build/<id>-<version>.zip, the file extensions.blender.org takes.

    python3 build.py <extension>"""

import os
import subprocess
import sys

if len(sys.argv) != 2:
    sys.exit("usage: python3 build.py <extension>")
root = os.path.dirname(os.path.abspath(__file__))
source = os.path.join(root, sys.argv[1])
if not os.path.isfile(os.path.join(source, "blender_manifest.toml")):
    sys.exit(f"extension not found: {sys.argv[1]}")

output = os.path.join(root, "build")
os.makedirs(output, exist_ok=True)
extension = ["blender", "-b", "--factory-startup", "--command", "extension"]
subprocess.run([*extension, "validate", source], check=True)
subprocess.run([*extension, "build", "--source-dir", source,
                "--output-dir", output], check=True)
