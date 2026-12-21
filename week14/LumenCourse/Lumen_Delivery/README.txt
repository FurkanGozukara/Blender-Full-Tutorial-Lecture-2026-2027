LUMEN FIELD STATION - DELIVERY README
Checked video = review/lumen_short_v001_0001-0240.mp4
MPEG-4, H.264 at High quality, AAC stereo 48 kHz
1920 x 1080, 24 fps, frames 1-240, 10 s, plays with sound
Edit = source/w14_edit_v001.blend, sound packed
New encodes write review/lumen_short_v002_ (never v001)
Station = source/w14_station_v001.blend, resources packed
Blender 5.2.2 LTS, scene Scene, camera CAM_anim, 24 fps, 1-240
Credits = SECourses; course-made assets, built-in font
Frames = renders/w13_final, kept outside the package
Regenerate = render the station source, frames 1-240
Exchange = exchange/w14_rock_low.glb, re-import tested
Limits = GLB drops procedural nodes, merges metal and rough
Limits = MP4 is 8-bit SDR H.264, not a master
STATUS
PASS video, still, GLB re-import, station opens and renders
FIX edit needs renders/w13_final beside the package