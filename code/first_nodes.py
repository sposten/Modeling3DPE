"""The geometry nodes setup from section 15, built by script: a row of bars you can recount and respace.

    blender --background --factory-startup --python code/first_nodes.py
"""
import bpy

ng = bpy.data.node_groups.new("Bar Row", 'GeometryNodeTree')
face = ng.interface
face.new_socket("Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
count = face.new_socket("Count", in_out='INPUT', socket_type='NodeSocketInt')
count.default_value, count.min_value = 9, 1
gap = face.new_socket("Spacing", in_out='INPUT', socket_type='NodeSocketFloat')
gap.default_value, gap.subtype = 0.009, 'DISTANCE'

N = ng.nodes
inp, out = N.new('NodeGroupInput'), N.new('NodeGroupOutput')
line, cube = N.new('GeometryNodeMeshLine'), N.new('GeometryNodeMeshCube')
inst, real = N.new('GeometryNodeInstanceOnPoints'), N.new('GeometryNodeRealizeInstances')
xyz = N.new('ShaderNodeCombineXYZ')
cube.inputs['Size'].default_value = (0.078, 0.006, 0.004)
L = ng.links.new
L(inp.outputs['Count'], line.inputs['Count'])
L(inp.outputs['Spacing'], xyz.inputs['Z'])
L(xyz.outputs[0], line.inputs['Offset'])
L(line.outputs[0], inst.inputs['Points'])
L(cube.outputs[0], inst.inputs['Instance'])
L(inst.outputs[0], real.inputs[0])
L(real.outputs[0], out.inputs[0])
print("nodes used:", ", ".join(n.bl_label for n in N))

ob = bpy.data.objects.new("Grille", bpy.data.meshes.new("Grille"))
bpy.context.scene.collection.objects.link(ob)
mod = ob.modifiers.new("Bar Row", 'NODES')
mod.node_group = ng


def faces():
    ob.update_tag()
    bpy.context.view_layer.update()
    return len(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.polygons)


print("bars: 9  faces:", faces())
mod.properties.inputs[count.identifier]['value'] = 14    # the same field you see on the modifier
print("bars: 14 faces:", faces())
