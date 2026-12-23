"""The tests of starter."""

import bpy


def test_add_cube(module, folder):
    """Add > Starter Cube adds one cube, with the blue material."""
    before = len(bpy.data.objects)
    assert bpy.ops.starter.add_cube(size=3.0) == {"FINISHED"}
    assert len(bpy.data.objects) == before + 1
    cube = bpy.context.active_object
    assert cube.name == "Starter Cube"
    assert max(cube.dimensions) == 3.0
    assert cube.data.materials[0].name.startswith("Starter")
