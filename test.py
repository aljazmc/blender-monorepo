"""Tests an extension in Blender without installing it: registers it, runs
its operators as a user would, checks the scene and unregisters it.

    blender -b --factory-startup --python-exit-code 1 -P test.py -- <extension>"""

import importlib
import os
import sys

import bpy


def extension():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if not args:
        sys.exit("usage: blender -b -P test.py -- <extension>")
    name = args[0]
    root = os.path.dirname(os.path.abspath(__file__))
    if not os.path.isfile(os.path.join(root, name, "blender_manifest.toml")):
        sys.exit(f"extension not found: {name}")
    sys.path.insert(0, root)
    return importlib.import_module(name)


def test_starter():
    """Add > Starter Cube adds one cube, with the blue material."""
    before = len(bpy.data.objects)
    assert bpy.ops.starter.add_cube(size=3.0) == {"FINISHED"}
    assert len(bpy.data.objects) == before + 1
    cube = bpy.context.active_object
    assert cube.name == "Starter Cube"
    assert max(cube.dimensions) == 3.0
    assert cube.data.materials[0].name.startswith("Starter")


module = extension()
module.register()
try:
    test = globals().get(f"test_{module.__name__.replace('-', '_')}")
    if test is None:
        sys.exit(f"no test_{module.__name__} in test.py")
    test()
    print(f"{module.__name__}: ok")
finally:
    module.unregister()
