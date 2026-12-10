"""Recreate the supplied Lecture 12 study start files beside this script; requires Blender 5.2.

Keep this script next to w11_station_v002.blend and run, from this folder:

  blender --background --factory-startup --python create_week12_studies.py

Each study starts from a fresh copy of the Lecture 11 station: it keeps only the objects that study needs and the
station's lights and World, sets frames 1 to 120, adds a CAM_study camera and a READ_ME text, and is saved as
w12_<study>_start.blend in this folder. An existing start file of the same name is replaced.
"""
import math
from pathlib import Path

import bpy
from mathutils import Euler, Vector

HERE = Path(__file__).resolve().parent
STATION = HERE / "w11_station_v002.blend"

CAM_AZIMUTH_DEG = 35.0    # the study camera looks from the front right
CAM_ELEVATION_DEG = 25.0
MARGIN = 1.10             # 10 % room around everything the camera must show


def box(lo, hi):
    """The eight corners of an axis-aligned box."""
    return [Vector((x, y, z)) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]


def raised_crate():
    """Where the rigid study lifts the crate: a 0.3 m cube at (-0.8, 0.6, 1.2), turned 20 degrees in X and 10 in Y."""
    rot = Euler((math.radians(20), math.radians(10), 0)).to_matrix()
    centre = Vector((-0.8, 0.6, 1.2))
    return [centre + rot @ p for p in box((-0.15, -0.15, -0.15), (0.15, 0.15, 0.15))] + [Vector((-0.8, 0.6, 1.4))]


# Each study: the station objects it keeps, the READ_ME text, and the space the lesson will use later
# (the camera and the 3D View frame that space too, so nothing leaves the picture during the exercise).
STUDIES = {
    "rigid": {
        "keep": ["GEO_CargoBox", "GEO_Platform"],
        "readme": "Week 12 rigid-body study start: GEO_CargoBox (0.3 m crate, touching the pad as saved) and GEO_Platform "
                  "(2.4 x 2.4 x 0.2 m pad), station lights and World, camera CAM_study, frames 1-120, Play Every Frame.",
        "lesson_space": raised_crate,
    },
    "simzone": {
        "keep": ["GEO_BeaconBase", "GEO_BeaconPost", "GEO_SignalHead"],
        "readme": "Week 12 Simulation Zone study start: the beacon (GEO_BeaconBase, GEO_BeaconPost, GEO_SignalHead) and "
                  "SIM_Spark (12 cm radius ico sphere at 0, 0, 2.25, MAT_Signal), station lights and World, camera CAM_study, "
                  "frames 1-120, Play Every Frame.",
        "lesson_space": lambda: box((-0.12, -0.12, 2.13), (2.2, 0.12, 3.9)),       # the spark's path
    },
    "smoke": {
        "keep": ["GEO_BeaconBase", "GEO_BeaconPost", "GEO_SignalHead"],
        "readme": "Week 12 smoke study start: the beacon (GEO_BeaconBase, GEO_BeaconPost, GEO_SignalHead, the emitter) and "
                  "Week 7's MAT_Volume kept with a fake user, station lights and World, camera CAM_study, frames 1-120, "
                  "Play Every Frame.",
        "lesson_space": lambda: box((-0.8, -0.8, 1.55), (0.8, 0.8, 3.95)),         # the smoke domain
    },
    "liquid": {
        "keep": ["GEO_CargoBox", "GEO_DockingTray"],
        "readme": "Week 12 liquid study start: GEO_CargoBox at (-0.5, -0.35, 0.75) above GEO_DockingTray, MAT_Liquid "
                  "(pale blue transmissive, fake user, not assigned), station lights and World, camera CAM_study, "
                  "frames 1-120, Play Every Frame.",
        "lesson_space": lambda: box((-1.1, -0.95, 0.1), (0.1, 0.25, 1.1)),         # the liquid domain
    },
    "lab": {
        "keep": ["GEO_CargoBox", "GEO_TuftPatch", "HAIR_GrassTuft"],
        "readme": "Week 12 experimental node-physics lab start: LAB_Crate (a GEO_CargoBox copy at 0, 0, 0.15) and "
                  "GEO_TuftPatch at (1.0, 0, 0.02) with Week 8's HAIR_GrassTuft (Hair Dynamics, Animation mode, packed bake), "
                  "the patch keyed in X 1.0 / 1.3 / 1.0 at frames 1 / 13 / 25, station lights and World, camera CAM_study, "
                  "frames 1-120, Play Every Frame.",
        # the cloth sheet above the crate, and the patch's keyed sideways move
        "lesson_space": lambda: box((-0.3, -0.3, 0.7), (0.3, 0.3, 0.7)) + box((0.85, -0.15, 0.0), (1.45, 0.15, 0.15)),
    },
}


def world_corners(obj, depsgraph):
    """The evaluated bounding box of an object in world space (modifiers and animation included)."""
    ev = obj.evaluated_get(depsgraph)
    return [ev.matrix_world @ Vector(c) for c in ev.bound_box]


def camera_basis(azimuth_deg, elevation_deg):
    """Direction from the subject to the camera, and the camera's right and up axes."""
    az, el = math.radians(azimuth_deg), math.radians(elevation_deg)
    to_camera = Vector((math.cos(el) * math.sin(az), -math.cos(el) * math.cos(az), math.sin(el)))
    right = (-to_camera).cross(Vector((0, 0, 1))).normalized()
    up = right.cross(-to_camera).normalized()
    return to_camera, right, up


def fit_distance(points, centre, to_camera, right, up, tan_h, tan_v):
    """The smallest camera distance at which every point fits inside the field of view, with the margin."""
    dist = 0.0
    for p in points:
        q = p - centre
        x, y, z = q.dot(right), q.dot(up), q.dot(to_camera)
        dist = max(dist, z + abs(x) * MARGIN / tan_h, z + abs(y) * MARGIN / tan_v)
    return dist


def view3d_tangents(area, space):
    """Half field of view of a 3D View, reduced to the part the sidebar, toolbar and headers leave free."""
    w, h = area.width, area.height
    tan_h = (36.0 / space.lens) if w >= h else (36.0 / space.lens) * (w / h)
    tan_v = tan_h * h / w
    side = top = 0
    for region in area.regions:
        if region.type in ("UI", "TOOLS") and region.width > 1 and region.height > 1:
            side = max(side, region.width)
        if region.type in ("HEADER", "TOOL_HEADER") and region.height > 1:
            top += region.height
    return tan_h * (w / 2 - side) / (w / 2), tan_v * (h / 2 - top) / (h / 2)


def keep_light_pose(light, depsgraph):
    """A light constrained to an object that is removed keeps its current pose without the constraint."""
    try:
        pose = light.evaluated_get(depsgraph).matrix_world.copy()
    except Exception:
        pose = light.matrix_world.copy()
    for c in list(light.constraints):
        light.constraints.remove(c)
    light.matrix_world = pose


def action_fcurves(obj):
    """The F-curves of an object's action (Blender 5 keeps them in a channel bag per action slot)."""
    ad = obj.animation_data
    if not ad or not ad.action:
        return []
    from bpy_extras import anim_utils
    bag = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
    return list(bag.fcurves) if bag else []


def build(name):
    study = STUDIES[name]
    bpy.ops.wm.open_mainfile(filepath=str(STATION))     # every study starts from the untouched station
    scene = bpy.data.scenes["Scene"]
    window = bpy.data.window_managers[0].windows[0]
    if window.scene != scene:
        window.scene = scene
    scene.frame_set(1)
    depsgraph = bpy.context.evaluated_depsgraph_get()

    # Only the station scene stays.
    for s in list(bpy.data.scenes):
        if s != scene:
            bpy.data.scenes.remove(s)

    # Keep the study's objects and every light; remove the rest.
    keep = set(study["keep"]) | {o.name for o in scene.objects if o.type == "LIGHT"}
    for light in [o for o in scene.objects if o.type == "LIGHT"]:
        if any(getattr(c, "target", None) is not None and c.target.name not in keep for c in light.constraints):
            keep_light_pose(light, depsgraph)
    for n in study["keep"]:
        obj = bpy.data.objects[n]
        if obj.parent and obj.parent.name not in keep:
            pose = obj.matrix_world.copy()
            obj.parent = None
            obj.matrix_world = pose
    for n in [o.name for o in bpy.data.objects if o.name not in keep]:
        bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)

    # What each study adds or changes.
    station = bpy.data.collections.get("STATION") or scene.collection
    if name == "simzone":
        import bmesh
        mesh = bpy.data.meshes.new("SIM_Spark")
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=0.12)
        bm.to_mesh(mesh)
        bm.free()
        mesh.materials.append(bpy.data.materials["MAT_Signal"])
        spark = bpy.data.objects.new("SIM_Spark", mesh)
        spark.location = (0.0, 0.0, 2.25)
        station.objects.link(spark)
    elif name == "smoke":
        bpy.data.materials["MAT_Volume"].use_fake_user = True     # kept for the smoke domain, not yet assigned
    elif name == "liquid":
        bpy.data.objects["GEO_CargoBox"].location = (-0.5, -0.35, 0.75)
        mat = bpy.data.materials.new("MAT_Liquid")
        if mat.node_tree is None:
            mat.use_nodes = True
        bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        bsdf.inputs["Base Color"].default_value = (0.75, 0.88, 1.0, 1.0)
        bsdf.inputs["Transmission Weight"].default_value = 1.0
        bsdf.inputs["Roughness"].default_value = 0.05
        bsdf.inputs["IOR"].default_value = 1.33
        mat.use_fake_user = True                                  # kept for the liquid surface, not yet assigned
    elif name == "lab":
        src = bpy.data.objects["GEO_CargoBox"]
        crate = src.copy()
        crate.data = src.data.copy()
        crate.name = crate.data.name = "LAB_Crate"
        for c in src.users_collection:
            c.objects.link(crate)
        crate.location = (0.0, 0.0, 0.15)
        bpy.data.objects.remove(src, do_unlink=True)
        # The tuft's patch moves sideways and back, so the hair has a motion to react to.
        patch = bpy.data.objects["GEO_TuftPatch"]
        patch.location = (1.0, 0.0, 0.02)
        for frame, x in ((1, 1.0), (13, 1.3), (25, 1.0)):
            patch.location.x = x
            patch.keyframe_insert(data_path="location", index=0, frame=frame)
        for fc in action_fcurves(patch):
            for key in fc.keyframe_points:
                key.interpolation = "BEZIER"
            fc.update()
        patch.location.x = 1.0

    # No sound strips; frames 1 to 120 with Play Every Frame.
    if scene.sequence_editor:
        for strip in list(scene.sequence_editor.strips_all):
            if strip.type == "SOUND":
                scene.sequence_editor.strips.remove(strip)
    scene.frame_start, scene.frame_end = 1, 120
    scene.sync_mode = "NONE"

    # Remove collections left empty, then the earlier texts and every unused data-block.
    while True:
        empty = [c for c in bpy.data.collections if c.library is None and not c.all_objects and not c.children]
        if not empty:
            break
        for c in empty:
            bpy.data.collections.remove(c)
    for t in list(bpy.data.texts):
        bpy.data.texts.remove(t)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)

    # CAM_study: a three-quarter view that frames the kept objects (at frames 1, 13 and 25) and the lesson's space.
    points = []
    subjects = [o for o in scene.objects if o.type not in ("LIGHT", "CAMERA")]
    for frame in (1, 13, 25):
        scene.frame_set(frame)
        depsgraph = bpy.context.evaluated_depsgraph_get()
        for obj in subjects:
            points += world_corners(obj, depsgraph)
    scene.frame_set(1)
    points += study["lesson_space"]()
    lo = Vector([min(p[i] for p in points) for i in range(3)])
    hi = Vector([max(p[i] for p in points) for i in range(3)])
    centre = (lo + hi) / 2
    cam_data = bpy.data.cameras.new("CAM_study")
    cam_data.lens = 50.0
    cam_data.sensor_fit = "AUTO"
    cam = bpy.data.objects.new("CAM_study", cam_data)
    scene.collection.objects.link(cam)
    r = scene.render
    aspect = (r.resolution_x * r.pixel_aspect_x) / (r.resolution_y * r.pixel_aspect_y)
    tan_h = (cam_data.sensor_width / 2) / cam_data.lens * (1 if aspect >= 1 else aspect)
    tan_v = tan_h / aspect
    to_camera, right, up = camera_basis(CAM_AZIMUTH_DEG, CAM_ELEVATION_DEG)
    dist = fit_distance(points, centre, to_camera, right, up, tan_h, tan_v)
    cam.location = centre + to_camera * dist
    cam.rotation_euler = (-to_camera).to_track_quat("-Z", "Y").to_euler()
    cam_data.clip_end = max(cam_data.clip_end, dist + (hi - lo).length * 4)
    scene.camera = cam

    # The Layout workspace's 3D View opens on the same direction, in perspective.
    for screen in bpy.data.screens:
        if screen.name != "Layout":
            continue
        for area in screen.areas:
            if area.type != "VIEW_3D" or area.spaces.active.region_3d is None:
                continue
            space = area.spaces.active
            v_tan_h, v_tan_v = view3d_tangents(area, space)
            view = space.region_3d
            view.view_perspective = "PERSP"
            view.view_rotation = cam.rotation_euler.to_quaternion()
            view.view_location = centre
            view.view_distance = fit_distance(points, centre, to_camera, right, up, v_tan_h, v_tan_v)

    # READ_ME text, shown in any Text Editor; nothing selected; frame 1.
    text = bpy.data.texts.new("READ_ME")
    text.write(study["readme"] + "\n")
    text.use_fake_user = True
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "TEXT_EDITOR":
                area.spaces.active.text = text
    for obj in scene.objects:
        obj.select_set(False)
    bpy.context.view_layer.objects.active = None
    scene.frame_set(1)

    # Saved compressed in this folder, so the station's relative texture paths stay valid as they are.
    target = HERE / f"w12_{name}_start.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(target), relative_remap=False, compress=True)
    print("saved", target)


def main():
    prefs = bpy.context.preferences.filepaths
    versions = prefs.save_version
    prefs.save_version = 0            # no .blend1 backup files beside the start files
    try:
        for name in STUDIES:
            build(name)
    finally:
        bpy.context.preferences.filepaths.save_version = versions


if __name__ == "__main__":
    main()
