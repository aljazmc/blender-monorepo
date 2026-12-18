"""The starter extension, and the template for new extensions: Add > Starter
Cube in the 3D viewport adds a cube with a blue material at the 3D cursor.

test.py at the root runs it in Blender without installing it; build.py at
the root packs it into build/<id>-<version>.zip for extensions.blender.org."""

import bpy

CUBE_COLOR = (0.18, 0.45, 0.75, 1.0)


class STARTER_OT_add_cube(bpy.types.Operator):
    """Add a cube with a blue material at the 3D cursor"""

    bl_idname = "starter.add_cube"
    bl_label = "Starter Cube"
    bl_options = {"REGISTER", "UNDO"}

    size: bpy.props.FloatProperty(name="Size", default=2.0, min=0.01)

    def execute(self, context):
        bpy.ops.mesh.primitive_cube_add(size=self.size,
                                        location=context.scene.cursor.location)
        cube = context.active_object
        cube.name = "Starter Cube"

        material = bpy.data.materials.new("Starter")
        material.diffuse_color = CUBE_COLOR
        cube.data.materials.append(material)
        return {"FINISHED"}


def menu(self, context):
    self.layout.operator(STARTER_OT_add_cube.bl_idname, icon="MESH_CUBE")


def register():
    bpy.utils.register_class(STARTER_OT_add_cube)
    bpy.types.VIEW3D_MT_add.append(menu)


def unregister():
    bpy.types.VIEW3D_MT_add.remove(menu)
    bpy.utils.unregister_class(STARTER_OT_add_cube)
