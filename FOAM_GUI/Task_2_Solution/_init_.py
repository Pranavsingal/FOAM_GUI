bl_info = {
    "name": "Screening Task Addon",
    "author": "Your Name",
    "version": (1, 0),
    "blender": (3, 0, 0),
    "location": "View3D > Sidebar > Task 2",
    "description": "Distributes cubes and merges meshes",
    "category": "Object",
}

import bpy
import bmesh
import math


# --- Data Properties ---
class MySettings(bpy.types.PropertyGroup):
    number_of_cubes: bpy.props.IntProperty(
        name="Number of Cubes",
        description="Enter a natural number < 20",
        default=1,
        min=1
    )


# --- Operator: Distribute Cubes ---
class OBJECT_OT_DistributeCubes(bpy.types.Operator):
    bl_idname = "object.distribute_cubes"
    bl_label = "Distribute Cubes"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        n = context.scene.my_tool.number_of_cubes

        if n > 20:
            self.report({'ERROR'}, "The number is out of range (>20)")
            return {'CANCELLED'}

        col_name = "Task2_Cubes"
        if col_name not in bpy.data.collections:
            collection = bpy.data.collections.new(col_name)
            bpy.context.scene.collection.children.link(collection)
        else:
            collection = bpy.data.collections[col_name]

        rows = int(math.ceil(math.sqrt(n)))

        for i in range(n):
            x = (i % rows) * 2
            y = (i // rows) * 2

            bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, 0))
            cube = context.active_object

            for coll in cube.users_collection:
                coll.objects.unlink(cube)
            collection.objects.link(cube)

        return {'FINISHED'}


# --- Operator: Delete Cubes ---
class OBJECT_OT_DeleteCubes(bpy.types.Operator):
    bl_idname = "object.delete_cubes"
    bl_label = "Delete Cubes"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        bpy.ops.object.delete()
        return {'FINISHED'}


# --- Operator: Merge Meshes (Feature Set 2) ---
class OBJECT_OT_ComposeMesh(bpy.types.Operator):
    bl_idname = "object.compose_mesh"
    bl_label = "Compose Mesh"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        selected_objects = context.selected_objects

        # Requirement: To merge, need at least 2 objects (and logic implies 2 for a face pair)
        if len(selected_objects) < 2:
            self.report({'ERROR'}, "Select at least 2 objects to merge")
            return {'CANCELLED'}

        # Join objects into one
        bpy.ops.object.join()

        # Get the new single object
        obj = context.active_object

        # Switch to Edit Mode to process vertices
        bpy.ops.object.mode_set(mode='EDIT')

        # Select everything
        bpy.ops.mesh.select_all(action='SELECT')

        # Merge by distance (this merges vertices that are on top of each other)
        # This satisfies: "common vertices are merged into a single vertex"
        bpy.ops.mesh.remove_doubles(threshold=0.001)

        # Return to Object Mode
        bpy.ops.object.mode_set(mode='OBJECT')

        self.report({'INFO'}, "Meshes merged successfully")
        return {'FINISHED'}


# --- UI Panel ---
class VIEW3D_PT_TaskPanel(bpy.types.Panel):
    bl_label = "Task 2 Features"
    bl_idname = "VIEW3D_PT_task_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Task 2'

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        my_tool = scene.my_tool

        layout.prop(my_tool, "number_of_cubes")
        layout.operator("object.distribute_cubes")
        layout.operator("object.delete_cubes")

        layout.separator()
        layout.label(text="Feature Set 2:")
        layout.operator("object.compose_mesh")


# --- Registration ---
classes = (
    MySettings,
    OBJECT_OT_DistributeCubes,
    OBJECT_OT_DeleteCubes,
    OBJECT_OT_ComposeMesh,
    VIEW3D_PT_TaskPanel,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.my_tool = bpy.props.PointerProperty(type=MySettings)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    del bpy.types.Scene.my_tool


if __name__ == "__main__":
    register()