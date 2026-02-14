
import bpy
from bpy.app.handlers import persistent

class AxisConstraintsEditModePanel(bpy.types.Panel):
    bl_idname = 'LOCK_AXIS_EDIT_MODE_PT_panel'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Item'
    bl_label = 'Axis Constraints'
 
    def draw(self, context):
        axis = bpy.context.scene.AxisConstraintsEditMode

        row = self.layout.row(align=True)

        row.operator("object.axis_constraints_edit_mode_operator")

        row = self.layout.row(align=True)

        lookup_index = ["x","y","z"]
        for index,a in enumerate(lookup_index):
            col = row.column(align=True)

            if getattr(axis,lookup_index[(index+1) % 3]) and getattr(axis,lookup_index[(index+2) % 3]):
                 col.enabled = False
            col.prop(axis,a,text=a, toggle=1)
    @classmethod
    def poll(cls, context):
        # Checks to see if there's any active mesh object (selected or in edit mode)
        active_object = context.active_object
        return active_object is not None and (context.mode == 'EDIT_MESH')

class AxisConstraintsEditModeProperties(bpy.types.PropertyGroup):
    x: bpy.props.BoolProperty(default=False,description="Move selection on x axis.")
    y: bpy.props.BoolProperty(default=False,description="Move selection on y axis.")
    z: bpy.props.BoolProperty(default=False,description="Move selection on z axis.")

class AxisConstraintsEditModeOperator(bpy.types.Operator):
    """Tooltip"""
    bl_idname = "object.axis_constraints_edit_mode_operator"
    bl_label = "Move with constraints."

    # @classmethod
    # def poll(cls, context):
    #     return context.active_object is not None

    def execute(self, context):
        # main(context)

        bpy.ops.transform.translate('INVOKE_DEFAULT',constraint_axis=(bpy.context.scene.AxisConstraintsEditMode.x,bpy.context.scene.AxisConstraintsEditMode.y,bpy.context.scene.AxisConstraintsEditMode.z))
        return {'FINISHED'}

    
def register():         

    bpy.utils.register_class(AxisConstraintsEditModeOperator)
    bpy.utils.register_class(AxisConstraintsEditModePanel)
    bpy.utils.register_class(AxisConstraintsEditModeProperties)
    bpy.types.Scene.AxisConstraintsEditMode = bpy.props.PointerProperty(type=AxisConstraintsEditModeProperties)


def unregister():
    bpy.utils.unregister_class(AxisConstraintsEditModeOperator)
    bpy.utils.unregister_class(AxisConstraintsEditModePanel)
    bpy.utils.unregister_class(AxisConstraintsEditModeProperties)
    del bpy.types.Scene.AxisConstraintsEditMode 



if __name__ == "__main__":
    register()
    #unregister()
    
