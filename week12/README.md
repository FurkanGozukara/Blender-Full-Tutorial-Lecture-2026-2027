# Lecture 12: Cloth, Rigid Bodies, Fluids & Stateful Nodes

Give the Lumen Field Station its first simulation: a small red banner pinned to the right roof post moves as Cloth in keyed wind gusts, while the courier's story still works without it. Prepare a real-size grid with a pin group, add Cloth, collision on the post and a cyclic gusting wind, change one setting at a time, keep smoothing and thickness after the simulation, then bake, replay, invalidate and rebuild the cache, compare a memory bake with a disk cache and add pre-roll. Separate study files then try a rigid body crate drop, a Simulation Zone, Mantaflow smoke and liquid, and the experimental Cloth Dynamics and Hair Dynamics of Blender 5.2, before the station's route is chosen, rendered and written down in a cache manifest.

[![Watch Lecture 12 on YouTube](https://img.youtube.com/vi/bKUquKLbfOk/maxresdefault.jpg)](https://www.youtube.com/watch?v=bKUquKLbfOk)

![The courier beside the Lumen Field Station at frame 120, with the red cloth banner on the right roof post blown out by the wind; a Cycles render of this lecture's final file through CAM_anim](preview.jpg)

**Watch on YouTube:** [Blender Physics Lecture: Cloth, Rigid Body, Smoke, Liquid, Nodes | Lecture 12](https://www.youtube.com/watch?v=bKUquKLbfOk) (1:00:36) · [the full course playlist](https://www.youtube.com/playlist?list=PLYUs-JVhJLWg) · [course overview and all 14 lectures](../README.md)

**Lecture page with notes, chapters and transcript:** [Blender Physics Lecture: Cloth, Rigid Body, Smoke, Liquid, Nodes](https://furkangozukara.com/videos/blender-physics-lecture-cloth-rigid-body-smoke-liquid-nodes-lecture-12/) · [the full course page](https://furkangozukara.com/playlists/blender-full-course-3d-modeling-materials-rendering-animation-14/)

Every time in this README opens the video at that moment.

## Files

The files were made with Blender 5.2.2 LTS; open them with Blender 5.2 or newer. The signal sound (`Lumen_signal_10s.wav`) is packed into every station `.blend` file, so a single downloaded file also opens on its own; keep the folders together so the image textures resolve. Times identify the beginning of the save instruction; the saved file includes the completed action.

| File | What it is | Video |
|---|---|---|
| [`LumenCourse/blend/w12_station_work.blend`](LumenCourse/blend/w12_station_work.blend) | Working file: `GEO_Banner` (117 vertices, 0.5 × 0.3 m) with vertex group `pin` and `MAT_BounceRed`, Cloth (Quality 5, Air Viscosity 1, Pin Group `pin`, not baked), Collision on `GEO_RoofPost_R`, `FLD_Wind` with cyclic gust keys, stack Cloth, Subdivision, Solidify | [2:13](https://www.youtube.com/watch?v=bKUquKLbfOk&t=133s) Save As; saved again at [5:46](https://www.youtube.com/watch?v=bKUquKLbfOk&t=346s), [8:10](https://www.youtube.com/watch?v=bKUquKLbfOk&t=490s) and [15:23](https://www.youtube.com/watch?v=bKUquKLbfOk&t=923s) |
| [`LumenCourse/blend/w12_banner_prephysics.blend`](LumenCourse/blend/w12_banner_prephysics.blend) | The clean banner before any simulation: sized, applied, pinned, checked, `MAT_BounceRed`, no physics | [5:50](https://www.youtube.com/watch?v=bKUquKLbfOk&t=350s) Save Copy |
| [`LumenCourse/blend/w12_rigid_study.blend`](LumenCourse/blend/w12_rigid_study.blend) | Rigid body study: `GEO_CargoBox` Active (Box) dropped on `GEO_Platform` Passive (Box), Bounciness 0, Rigid Body World baked from 1 to 120 inside the file | [15:40](https://www.youtube.com/watch?v=bKUquKLbfOk&t=940s) Save As; saved again at [20:04](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1204s) |
| [`LumenCourse/blend/w12_station_stable_v001.blend`](LumenCourse/blend/w12_station_stable_v001.blend) | The stable cloth route: cache from -23 (pre-roll) to 240, baked inside the file (262 frames in memory, 1.1 MiB) | [21:26](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1286s) Save As; saved again at [22:51](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1371s) and [28:06](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1686s) |
| `LumenCourse/blend/w12_cache_test.blend` and `blendcache_w12_cache_test/` | The cache test copy: the wind turned to Rotation Z 0°, rebaked with Disk Cache to 240 frames on disk in `blendcache_w12_cache_test`. In the [`week12` release](#simulation-caches), not in this folder | [23:02](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1382s) Save As; saved again at [25:43](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1543s) and [26:17](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1577s) |
| [`LumenCourse/blend/w12_simzone_study.blend`](LumenCourse/blend/w12_simzone_study.blend) | Simulation Zone study: `SIM_Spark` moved each step by the velocity (0.8, 0, 0.3) times Delta Time, its bake packed into the file | [28:30](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1710s) Save As; saved again at [32:47](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1967s), [32:58](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1978s) and [33:56](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2036s) |
| `LumenCourse/blend/w12_smoke_study.blend` and `cache_smoke/` | Smoke study: `SMK_Domain` (Gas, resolution 32, Modular cache in `//cache_smoke`, frames 1 to 120, `MAT_Volume`), `GEO_SignalHead` as a smoke Inflow. In the [`week12` release](#simulation-caches) | [34:22](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2062s) Save As; saved again at [39:13](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2353s) and [39:46](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2386s) |
| `LumenCourse/blend/w12_liquid_study.blend` and `cache_liquid/` | Liquid study: `LIQ_Domain` (Liquid, resolution 32, Modular cache with Resumable in `//cache_liquid`, frames 1 to 120, mesh at Upres Factor 3, `MAT_Liquid`), `GEO_CargoBox` as a Geometry liquid Flow, `GEO_DockingTray` as a Collision Effector. In the [`week12` release](#simulation-caches) | [40:01](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2401s) Save As; saved again at [46:52](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2812s) and [47:16](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2836s) |
| [`LumenCourse/blend/w12_nodephysics_lab.blend`](LumenCourse/blend/w12_nodephysics_lab.blend) | Experimental lab: `LAB_Sheet` with Cloth Dynamics (Experimental), Bendiness 1, over `LAB_Crate` (Collider, collection `LAB_Effectors`); `HAIR_GrassTuft` with Hair Dynamics in Physics (Experimental) mode | [47:40](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2860s) Save As; saved again at [54:20](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3260s) |
| [`LumenCourse/blend/w12_cache_manifest.txt`](LumenCourse/blend/w12_cache_manifest.txt) | The cache manifest: system, version, frame range, source, settings, dependencies, limits and fallback of the banner bake, and each study's cache route | [56:48](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3408s) |
| [`LumenCourse/blend/w12_station_v002.blend`](LumenCourse/blend/w12_station_v002.blend) | Version two, the final file of the lecture and the starting file for Lecture 13: the stable route with its internal bake | [58:44](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3524s) Save As |
| [`LumenCourse/audio/Lumen_signal_10s.wav`](LumenCourse/audio/Lumen_signal_10s.wav) | Lecture 9's signal sound, which the station's signal display uses (also packed inside every station `.blend`) | |
| [`LumenCourse/textures/`](LumenCourse/textures/) | The station's image textures (including the two UDIM tiles of `station_tiles`), as in Lectures 9 to 11 | |
| `LumenCourse/renders/w11_playblast`, `cache`, `exports` | Empty output folders, as in Lecture 11 | |
| [`checkpoints/`](checkpoints/) | Twelve catch-up scenes after the building steps (see below) | |
| [`extras/w11_station_v002.blend`](extras/w11_station_v002.blend) | The station the lecture starts from: the final file of Lecture 11, unchanged, the no-physics checkpoint | [1:50](https://www.youtube.com/watch?v=bKUquKLbfOk&t=110s) |
| [`extras/w12_rigid_start.blend`](extras/w12_rigid_start.blend), [`w12_simzone_start.blend`](extras/w12_simzone_start.blend), [`w12_smoke_start.blend`](extras/w12_smoke_start.blend), [`w12_liquid_start.blend`](extras/w12_liquid_start.blend), [`w12_lab_start.blend`](extras/w12_lab_start.blend) | The supplied study start files, each opened and saved at once under the study's own name; the `READ_ME` text in each lists what it holds | [15:27](https://www.youtube.com/watch?v=bKUquKLbfOk&t=927s), [28:13](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1693s), [34:07](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2047s), [39:48](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2388s), [47:28](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2848s) |
| [`extras/create_week12_studies.py`](extras/create_week12_studies.py) | Optional script that recreates the five study start files in `extras` from `w11_station_v002.blend`; it is not needed to use the supplied files | |

### Simulation caches

Simulation caches are not stored in the repository. The three files that read their cache from disk come with their caches in one archive: download [`w12_simulation_studies.zip`](https://github.com/FurkanGozukara/Blender-Full-Tutorial-Lecture-2026-2027/releases/download/week12/w12_simulation_studies.zip) (97 MB) from the [`week12` release](https://github.com/FurkanGozukara/Blender-Full-Tutorial-Lecture-2026-2027/releases/tag/week12) and extract it into this `week12` folder. It adds `w12_cache_test.blend`, `w12_smoke_study.blend` and `w12_liquid_study.blend` to `LumenCourse/blend`, each next to its cache folder (`blendcache_w12_cache_test`, `cache_smoke`, `cache_liquid`); the files use the textures already in `LumenCourse/textures`. A disk cache belongs to its file's name and folder, so keep them together. To rebuild a cache yourself, open the study and use Delete Bake, then Bake (cloth), or Free Data, then Bake Data and Bake Mesh (fluids).

## Catch-up checkpoints

Missed a step, or want to start in the middle? Open a checkpoint, save a copy into your own `LumenCourse/blend` folder with **File > Save As**, and continue the video from the time shown. To keep your own window layout, untick **Load UI** in the **File > Open** dialog. Keep `checkpoints` and `LumenCourse` side by side so the textures resolve.

| Checkpoint | Scene state | Continue the video at |
|---|---|---|
| [`w12_checkpoint_01_banner_and_pin_group.blend`](checkpoints/w12_checkpoint_01_banner_and_pin_group.blend) | `GEO_Banner`, a 117-vertex grid of 0.5 × 0.3 m standing at (0.81, -0.5, 1.95) beside `GEO_RoofPost_R`, rotation and scale applied, its attached edge in the vertex group `pin` (9 vertices, weight 1) | [4:47](https://www.youtube.com/watch?v=bKUquKLbfOk&t=287s) Normals and duplicate vertices |
| [`w12_checkpoint_02_banner_before_physics.blend`](checkpoints/w12_checkpoint_02_banner_before_physics.blend) | The checked banner with `MAT_BounceRed` and no physics, the same state as `w12_banner_prephysics.blend` | [6:09](https://www.youtube.com/watch?v=bKUquKLbfOk&t=369s) Cloth, the pin group, Play Every Frame and gravity alone |
| [`w12_checkpoint_03_cloth_and_post_collision.blend`](checkpoints/w12_checkpoint_03_cloth_and_post_collision.blend) | Cloth on `GEO_Banner` (Quality 5, Air Viscosity 1, Pin Group `pin`) and Collision on `GEO_RoofPost_R` (Thickness Outer 0.02 m) | [8:16](https://www.youtube.com/watch?v=bKUquKLbfOk&t=496s) The wind and its direction |
| [`w12_checkpoint_04_wind_and_cyclic_gusts.blend`](checkpoints/w12_checkpoint_04_wind_and_cyclic_gusts.blend) | `FLD_Wind` at (0.2, -0.5, 1.95), rotation (0°, 90°, 30°), Strength keyed 150, 700 and 150 at frames 1, 25 and 49 with a Cycles modifier | [11:11](https://www.youtube.com/watch?v=bKUquKLbfOk&t=671s) One controlled change: Air Viscosity |
| [`w12_checkpoint_05_modifier_stack.blend`](checkpoints/w12_checkpoint_05_modifier_stack.blend) | The banner stack Cloth, Subdivision (levels 2), Solidify (0.004 m) | [13:11](https://www.youtube.com/watch?v=bKUquKLbfOk&t=791s) Clearance after smoothing |
| [`w12_checkpoint_06_rigid_bodies_baked.blend`](checkpoints/w12_checkpoint_06_rigid_bodies_baked.blend) | The rigid study: `GEO_CargoBox` Active (Box) at (0, 0, 1.2), rotation (20°, 10°, 0°), above `GEO_Platform` Passive (Box), Bounciness 0, Rigid Body World cache 1 to 120 baked | [18:17](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1097s) Bounciness compared |
| [`w12_checkpoint_07_stable_cache_range.blend`](checkpoints/w12_checkpoint_07_stable_cache_range.blend) | `w12_station_stable_v001` as first saved: the banner cache range 1 to 240, not baked | [21:55](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1315s) Bake, then replay a late portion |
| [`w12_checkpoint_08_stable_memory_bake.blend`](checkpoints/w12_checkpoint_08_stable_memory_bake.blend) | The stable version with its first bake: 240 frames in memory (1013 KiB) | [22:58](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1378s) A copy and a stale bake |
| [`w12_checkpoint_09_preroll_internal_bake.blend`](checkpoints/w12_checkpoint_09_preroll_internal_bake.blend) | The stable version with pre-roll: cache from -23 to 240, 262 frames in memory (1.1 MiB) inside the file | [28:11](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1691s) A study file and the node editor |
| [`w12_checkpoint_10_simzone_velocity_graph.blend`](checkpoints/w12_checkpoint_10_simzone_velocity_graph.blend) | The Simulation Zone study: a Vector Math Scale node multiplies the velocity (0.4, 0, 0.3) by Delta Time into the Offset of Set Position inside the zone | [31:28](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1888s) History: a late jump, playback and a stored frame |
| [`w12_checkpoint_11_lab_sheet_and_collider.blend`](checkpoints/w12_checkpoint_11_lab_sheet_and_collider.blend) | The lab: `LAB_Sheet` (0.6 × 0.6 m, 441 vertices, at 0.7 m) with Cloth Dynamics (Experimental), Gravity (0, 0, -9.81), Bendiness 0, Effectors Collection `LAB_Effectors`; `LAB_Crate` with a Collider in `LAB_Effectors` | [50:44](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3044s) Gravity and Bendiness |
| [`w12_checkpoint_12_lab_gravity_and_bendiness.blend`](checkpoints/w12_checkpoint_12_lab_gravity_and_bendiness.blend) | The lab sheet with Bendiness 1 after the Gravity and Bendiness comparison | [52:25](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3145s) The hair tuft: its surface and Animation mode |

To build from the start ([1:50](https://www.youtube.com/watch?v=bKUquKLbfOk&t=110s)), open `extras/w11_station_v002.blend` and save a working copy as `LumenCourse/blend/w12_station_work.blend`, as the video does at [2:13](https://www.youtube.com/watch?v=bKUquKLbfOk&t=133s). Each study starts from its own file in `extras` at the time given in the Files table.

## Check your scene

Values read directly from the exported files. Unit system: **METRIC**, scale **1** (1 Blender unit = 1 metre). Render settings in `w12_station_v002.blend`: Cycles, `3840 × 2160` at `50%`, `24 fps`, frames `1` to `240`, active camera `CAM_anim`, render output `//../renders/w11_playblast/`, playback Sync to Audio, saved in Object Mode at frame 1 with `GEO_Banner` active.

| Element in `w12_station_v002.blend` | Values in the file |
|---|---|
| `GEO_Banner` | 117 vertices, a 0.5 × 0.3 m grid at `(0.81, -0.5, 1.95)`, rotation `(0°, 0°, 0°)`, material `MAT_BounceRed`, collection `COLLECTION_COURIER` |
| Vertex group `pin` | 9 vertices at weight `1.0` |
| Modifier stack | Cloth; Subdivision (levels `2`, render `2`); Solidify (thickness `0.004 m`, offset `-1`) |
| Cloth | Quality Steps `5`, Mass `0.3 kg`, Air Viscosity `1`, Pin Group `pin`, collision distance `0.015 m`, self collision off; cache Simulation Start `-23`, End `240`, baked, Disk Cache off: `262 frames in memory (1.1 MiB)` |
| `GEO_RoofPost_R` Collision | Thickness Outer `0.02 m`, Thickness Inner `0.2 m`; the post is `0.1 × 0.1 × 2.3 m` at `(0.5, -0.5, 1.35)` |
| `FLD_Wind` (Wind field) | Location `(0.2, -0.5, 1.95)`, rotation `(0°, 90°, 30°)`; Strength keys `150` at frame 1, `700` at 25, `150` at 49 (action `FLD_WindAction`), Cycles modifier Repeat before and after |
| Timeline markers | `1` `Arrival`, `55` `Attention`, `97` `Response`, `169` `Settle` |
| `CAM_anim` (Camera) | Parent `CAM_pivot`, local location `(0.6798, -7.0175, 2.0871)`, rotation `(80.76°, 0°, 17.82°)`, focal length `45 mm` |

Separate study files:

| Study file | Values in the file |
|---|---|
| `w12_rigid_study.blend` | Frames `1–120` at `24 fps`, camera `CAM_study`; `GEO_CargoBox` (`0.3 m` cube) at `(0, 0, 1.2)`, rotation `(20°, 10°, 0°)`, Active, Box, mass `1 kg`; `GEO_Platform` (`2.4 × 2.4 × 0.2 m`) at `(0, 0, 0.1)`, Passive, Box; Bounciness `0` and Friction `0.5` on both; Rigid Body World cache `1–120` baked, `10` substeps, `10` solver iterations |
| `w12_cache_test.blend` (release) | As the stable version but `FLD_Wind` rotation `(0°, 90°, 0°)`; cloth cache `1–240` baked with Disk Cache on: `240 frames on disk` in `blendcache_w12_cache_test` |
| `w12_simzone_study.blend` | `SIM_Spark` (`0.24 m` sphere, 42 vertices, `MAT_Signal`) at `(0, 0, 2.25)`; a Simulation Zone in which a Vector Math Scale node multiplies `(0.8, 0, 0.3)` by Delta Time into the Offset of Set Position; bake target Packed; the baked spark reaches `(3.967, 0, 3.738)` at frame 120 |
| `w12_smoke_study.blend` (release) | `SMK_Domain` (`1.6 × 1.6 × 2.4 m`) at `(0, 0, 2.75)`: Fluid Domain, Gas, resolution divisions `32`, Modular cache in `//cache_smoke`, frames `1–120`, OpenVDB, material `MAT_Volume`; `GEO_SignalHead` Fluid Flow, Smoke, Inflow, source Mesh |
| `w12_liquid_study.blend` (release) | `LIQ_Domain` (`1.2 × 1.2 × 1.0 m`) at `(-0.5, -0.35, 0.6)`: Fluid Domain, Liquid, resolution divisions `32`, Modular cache with Resumable in `//cache_liquid`, frames `1–120`, Mesh on, Upres Factor `3`, material `MAT_Liquid`; `GEO_CargoBox` at `(-0.5, -0.35, 0.75)` Fluid Flow, Liquid, Geometry; `GEO_DockingTray` (`0.62 × 0.45 × 0.13 m`) Fluid Effector, Collision |
| `w12_nodephysics_lab.blend` | Frames `1–120`, camera `CAM_study`; `LAB_Sheet` (`0.6 × 0.6 m`, 441 vertices) at `(0, 0, 0.7)` with Cloth Dynamics (Experimental): Gravity `(0, 0, -9.81)`, Bendiness `1`, Stretchiness `0`, Mass `1`, Substeps `5`, Effectors Collection `LAB_Effectors`; `LAB_Crate` (`0.3 m` cube) at `(0, 0, 0.15)` with a Collider (Friction `0.2`); `HAIR_GrassTuft` on `GEO_TuftPatch` with Hair Dynamics, Mode `Physics (Experimental)`, Bendiness `0.05`, Root Bendiness `0.02`; `GEO_TuftPatch` keyed in X `1.0`, `1.3`, `1.0` at frames 1, 13 and 25 |

## Chapters

<details>
<summary>All 59 chapters of the video</summary>

- [0:00](https://www.youtube.com/watch?v=bKUquKLbfOk&t=0s) Three kinds of motion in the finished shot
- [1:12](https://www.youtube.com/watch?v=bKUquKLbfOk&t=72s) The playback mode and back to last week's file
- [2:08](https://www.youtube.com/watch?v=bKUquKLbfOk&t=128s) The no-physics checkpoint, a work file and the banner grid
- [3:15](https://www.youtube.com/watch?v=bKUquKLbfOk&t=195s) Size, stand up and apply the banner, its dimensions read
- [3:56](https://www.youtube.com/watch?v=bKUquKLbfOk&t=236s) The pin group: the attached edge selected, assigned, named and proved
- [4:47](https://www.youtube.com/watch?v=bKUquKLbfOk&t=287s) Normals and duplicate vertices
- [5:27](https://www.youtube.com/watch?v=bKUquKLbfOk&t=327s) The red material and the clean pre-physics copy
- [6:09](https://www.youtube.com/watch?v=bKUquKLbfOk&t=369s) Cloth, the pin group, Play Every Frame and gravity alone
- [7:22](https://www.youtube.com/watch?v=bKUquKLbfOk&t=442s) Collision on the post and its distances
- [8:16](https://www.youtube.com/watch?v=bKUquKLbfOk&t=496s) The wind and its direction
- [9:34](https://www.youtube.com/watch?v=bKUquKLbfOk&t=574s) Gusts keyed and made cyclic
- [11:11](https://www.youtube.com/watch?v=bKUquKLbfOk&t=671s) One controlled change: Air Viscosity
- [12:24](https://www.youtube.com/watch?v=bKUquKLbfOk&t=744s) Modifier order and its cost
- [13:11](https://www.youtube.com/watch?v=bKUquKLbfOk&t=791s) Clearance after smoothing
- [13:52](https://www.youtube.com/watch?v=bKUquKLbfOk&t=832s) Quality five against ten
- [15:21](https://www.youtube.com/watch?v=bKUquKLbfOk&t=921s) The rigid study file, crate placed
- [16:27](https://www.youtube.com/watch?v=bKUquKLbfOk&t=987s) Active and passive, played
- [17:34](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1054s) The rigid body cache range and the bake
- [18:17](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1097s) Bounciness compared
- [19:18](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1158s) Baseline kept, back to the station
- [20:29](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1229s) The cache range, then the stable version
- [21:55](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1315s) Bake, then replay a late portion
- [22:58](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1378s) A copy and a stale bake
- [23:58](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1438s) The stale bake deleted and rebuilt
- [24:41](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1481s) Disk cache, reopen and three frames
- [26:06](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1566s) Back to the stable file
- [26:48](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1608s) Pre-roll and an internal bake
- [28:11](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1691s) A study file and the node editor
- [29:07](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1747s) A blank node group and the zone
- [30:34](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1834s) Velocity times Delta Time
- [31:28](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1888s) History: a late jump, playback and a stored frame
- [32:24](https://www.youtube.com/watch?v=bKUquKLbfOk&t=1944s) Bake, save and reopen
- [33:25](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2005s) A new velocity, a new bake
- [34:05](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2045s) A smoke study and its domain
- [35:01](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2101s) The domain's size and its Physics
- [35:48](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2148s) Resolution, cache folder and range
- [36:59](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2219s) The emitter, Bake Data and the plume
- [38:37](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2317s) The volume material and the reopened cache
- [39:43](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2383s) A liquid study and its domain
- [40:46](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2446s) The liquid domain's settings
- [42:20](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2540s) Source, collision and Bake Data
- [44:16](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2656s) Bake Mesh, the surface material and one mesh change
- [46:06](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2766s) Only the mesh stage is rebuilt
- [47:25](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2845s) The lab file and its scope
- [48:26](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2906s) A sheet and the Cloth Dynamics asset
- [49:30](https://www.youtube.com/watch?v=bKUquKLbfOk&t=2970s) A Collider, the effector collection and the drape
- [50:44](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3044s) Gravity and Bendiness
- [51:39](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3099s) The solver inside the group
- [52:25](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3145s) The hair tuft: its surface and Animation mode
- [53:15](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3195s) Physics mode for the hair
- [54:10](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3250s) Curves against particle hair, then back to the station
- [54:36](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3276s) Sync to Audio and the camera playback
- [55:15](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3315s) The chosen route
- [56:17](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3377s) The beauty render
- [56:57](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3417s) The cache manifest
- [57:53](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3473s) Three frames through the camera
- [58:24](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3504s) The same frames in another order, then version two
- [59:04](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3544s) Recap questions
- [59:46](https://www.youtube.com/watch?v=bKUquKLbfOk&t=3586s) The last answers and the Week 13 preview

</details>

## Links

- [Blender Full Course playlist](https://www.youtube.com/playlist?list=PLYUs-JVhJLWg)
- [Course overview](../README.md)
- [`week12` release with the simulation caches](https://github.com/FurkanGozukara/Blender-Full-Tutorial-Lecture-2026-2027/releases/tag/week12)
- [SECourses on YouTube](https://www.youtube.com/@SECourses)
- [SECourses Patreon](https://www.patreon.com/SECourses)
- [SECourses Discord](https://discord.com/invite/software-engineering-courses-secourses-772774097734074388)

**Next lecture:** Lecture 13, Compositing and Grease Pencil, continues from `w12_station_v002.blend`.
