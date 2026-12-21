import bpy
from pathlib import Path

scene = bpy.context.scene
if scene is None:
    raise RuntimeError("No active scene is available for inspection.")

fps = scene.render.fps / scene.render.fps_base
frames = scene.frame_end - scene.frame_start + 1
print("LUMEN DELIVERY REPORT")
print("Blender:", bpy.app.version_string)
print("Project:", bpy.data.filepath or "UNSAVED")
print("Scene:", scene.name)
print("Frame range:", scene.frame_start, scene.frame_end)
print("Effective fps:", fps)
print("Nominal sequence seconds:", frames / fps if fps > 0 else "INVALID FPS")
print("Objects in scene:", len(scene.objects))
print("Camera:", scene.camera.name if scene.camera else "MISSING")
print("Render engine:", scene.render.engine)
print("Output path:", bpy.path.abspath(scene.render.filepath))

for image in bpy.data.images:
    if image.source not in {"FILE", "SEQUENCE", "TILED"}:
        continue
    if image.packed_file:
        print("PACKED IMAGE:", image.name)
        continue
    if image.source in {"SEQUENCE", "TILED"}:
        print("MANUAL MULTI-FILE CHECK:", image.name, image.filepath)
        continue
    path = Path(bpy.path.abspath(image.filepath, library=image.library))
    if not image.filepath or not path.is_file():
        print("MISSING IMAGE CANDIDATE:", image.name, str(path))

print("Also inspect sounds, fonts, linked libraries, simulation caches,")
print("texture caches, video inputs, and remote-asset dependencies manually.")
