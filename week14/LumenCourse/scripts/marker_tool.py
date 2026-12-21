import bpy

COUNT = 2                    # how many markers we want
SPACING = 1.5                # metres between markers
TAG = "lumen_marker_tool"    # our ownership mark


def update_markers(count, spacing):
    # 1. Find or create our own collection
    coll = bpy.data.collections.get("MARKERS_Tool")
    if coll is None:
        coll = bpy.data.collections.new("MARKERS_Tool")
        bpy.context.scene.collection.children.link(coll)

    # 2. Create or move the markers we need
    wanted = [f"MARKER_{i + 1:02d}" for i in range(count)]
    for i in range(count):
        obj = bpy.data.objects.get(wanted[i])
        if obj is None:
            mesh = bpy.data.meshes.new(wanted[i] + "_mesh")   # data
            mesh.from_pydata(
                [(-0.2, -0.2, 0), (0.2, -0.2, 0), (0.2, 0.2, 0), (-0.2, 0.2, 0), (0, 0, 0.5)],
                [], [(3, 2, 1, 0), (0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
            obj = bpy.data.objects.new(wanted[i], mesh)       # object uses data
            obj[TAG] = True                                   # mark it as ours
            coll.objects.link(obj)
        if obj.get(TAG):
            obj.location = (i * spacing, -3.0, 0.0)

    # 3. Remove only OUR surplus markers
    for obj in list(coll.objects):
        if obj.get(TAG) and obj.name not in wanted:
            mesh = obj.data
            bpy.data.objects.remove(obj)
            if mesh.users == 0:
                bpy.data.meshes.remove(mesh)


update_markers(COUNT, SPACING)
