# Lecture 13: View Layers, Compositing, Grease Pencil & Motion Tracking

Finish the Lumen Field Station image in Blender 5.2's Compositor, add a hand-drawn Grease Pencil signal accent, and complete three standalone VFX studies. Re-measure render cost and move Cycles OpenImageDenoise to the GPU, build the Blender 5.2 compositor (`Render Layers`, `Group Output`, `Viewer`), explore `Film Transparent`, `Alpha Over`, `Holdout` and View Layers, apply one `Exposure` grade under AgX, isolate the courier with `Cryptomatte` Asset, add a `Bypass` switch, restrained `Glare` Bloom and the Blender 5.2 Object & Camera Data demo, draw and time `GP_SignalMark` with onion skinning, holds, Line Art and Delaunay fill, prove straight against premultiplied alpha, and output both a multilayer EXR master and display PNGs. Separate studies then key a green-screen plate with Despill, plane-track a replacement sign behind an occluding post, and solve a 3D camera with a shadow-catching crate before saving version two for Lecture 14.

[![Watch Lecture 13 on YouTube](https://img.youtube.com/vi/WQFelKP7eao/maxresdefault.jpg)](https://www.youtube.com/watch?v=WQFelKP7eao)

![The Lumen Field Station at frame 97 after compositing, with the Exposure grade, Cryptomatte lift on the courier, restrained Glare Bloom on the signal lamp, and the Grease Pencil diamond accent; saved from w13_station_v002.blend](preview.jpg)

**Watch on YouTube:** [Cryptomatte in Blender: Pick One Object and Grade Only It | Lecture 13](https://www.youtube.com/watch?v=WQFelKP7eao) (1:29:19) · [the full course playlist](https://www.youtube.com/playlist?list=PLYUs-JVhJLWg) · [course overview and all 14 lectures](../README.md)

**Lecture page with notes, chapters and transcript:** [Cryptomatte in Blender: Pick One Object and Grade Only It](https://furkangozukara.com/videos/cryptomatte-in-blender-pick-one-object-and-grade-only-it-lecture-13/) · [the full course page](https://furkangozukara.com/playlists/blender-full-course-3d-modeling-materials-rendering-animation-14/)

Every time in this README opens the video at that moment.

## Files

The files were made with Blender 5.2.2 LTS; open them with Blender 5.2 or newer. The signal sound (`Lumen_signal_10s.wav`) is packed into every station `.blend` file, so a single downloaded file opens on its own; keep the folders together so the image textures and footage resolve. Times identify the beginning of the save instruction; the saved file includes the completed action.

| File | What it is | Video |
|---|---|---|
| [`LumenCourse/blend/w13_station_work.blend`](LumenCourse/blend/w13_station_work.blend) | Working station file: Cycles GPU OpenImageDenoise, `COMP_Lumen_Final` (`Exposure` +0.25, `Cryptomatte` Asset on `RIG_Courier` with HSV Value 1.2, `Glare` Bloom Threshold 4.0, `Bypass` Mix switch, `Master EXR` and `Display PNG` File Outputs) and `GP_SignalMark` | [0:08](https://www.youtube.com/watch?v=WQFelKP7eao&t=8s) Save As; saved across Chapters 1 to 8 |
| [`LumenCourse/blend/w13_station_v001.blend`](LumenCourse/blend/w13_station_v001.blend) | Basic finishing pipeline before effects: `Exposure` grade, `Cryptomatte` courier lift, `Bypass` switch and output path `//../renders/w13_station/` | [24:50](https://www.youtube.com/watch?v=WQFelKP7eao&t=1490s) Save Copy |
| [`LumenCourse/blend/w13_station_v002.blend`](LumenCourse/blend/w13_station_v002.blend) | Version two, the final station file of Lecture 13 and the starting file for Lecture 14: complete `COMP_Lumen_Final`, `GP_SignalMark`, `Master EXR` and `Display PNG` outputs | [1:23:35](https://www.youtube.com/watch?v=WQFelKP7eao&t=5015s) Save As |
| [`LumenCourse/blend/w13_station_variation.blend`](LumenCourse/blend/w13_station_variation.blend) | Worked variation on a copy: both File Output nodes muted so version two's masters stay untouched, with a second `Cryptomatte` Asset lift on `GEO_Banner` (HSV Value 1.3) | [1:23:52](https://www.youtube.com/watch?v=WQFelKP7eao&t=5032s) Save As; saved again at [1:26:57](https://www.youtube.com/watch?v=WQFelKP7eao&t=5217s) |
| [`LumenCourse/blend/w13_alpha_study.blend`](LumenCourse/blend/w13_alpha_study.blend) | Alpha study (`COMP_AlphaStudy`): `Film Transparent`, `Alpha Over` onto `w13_bg_evening.png`, Holdout crate cut-out and hand-built straight vs premultiplied edge proof | [7:49](https://www.youtube.com/watch?v=WQFelKP7eao&t=469s) Save As; saved again at [45:34](https://www.youtube.com/watch?v=WQFelKP7eao&t=2734s) |
| [`LumenCourse/blend/w13_objcam_study.blend`](LumenCourse/blend/w13_objcam_study.blend) | Blender 5.2 Object & Camera Data study (`COMP_ObjCamDemo`): tracks `GEO_SignalHead` through `CAM_anim` via `3D to Screen Space` and an `Ellipse Mask` warm lift | [28:47](https://www.youtube.com/watch?v=WQFelKP7eao&t=1727s) Save As; saved again at [30:24](https://www.youtube.com/watch?v=WQFelKP7eao&t=1824s) |
| [`LumenCourse/blend/w13_lineart_study.blend`](LumenCourse/blend/w13_lineart_study.blend) | Separate Scene Line Art study (`LineArt` Grease Pencil object with `LINEART` modifier kept out of the main station file) | [37:39](https://www.youtube.com/watch?v=WQFelKP7eao&t=2259s) Save As; saved again at [38:19](https://www.youtube.com/watch?v=WQFelKP7eao&t=2299s) |
| [`LumenCourse/blend/w13_gpfill_study.blend`](LumenCourse/blend/w13_gpfill_study.blend) | Blender 5.2 Grease Pencil Fill study (`GP_FillStudy`): compares Delaunay and Pixel fill solvers on twin boundaries with small gaps | [39:02](https://www.youtube.com/watch?v=WQFelKP7eao&t=2342s) Save As |
| `LumenCourse/blend/w13_keying_study.blend` and `footage/w13_plate_greenscreen/` | Green-screen keying study (`W13_Keying`, `COMP_Keying`, Keying node, Despill, `Alpha Over` onto `w13_bg_evening.png`) with its 60-frame plate sequence. In the [`week13` release](#vfx-plates-studies-and-exr-masters) | [51:51](https://www.youtube.com/watch?v=WQFelKP7eao&t=3111s) Save As |
| `LumenCourse/blend/w13_planetrack_study.blend` and `footage/w13_plate_sign/` | Plane-tracking study (`W13_PlaneTrack`, `COMP_PlaneTrack`, 4 tracked markers, plane track, `Plane Track Deform`, animated `MASK_Post` occlusion mask) with its 84-frame plate and 84-frame render. In the [`week13` release](#vfx-plates-studies-and-exr-masters) | [1:01:14](https://www.youtube.com/watch?v=WQFelKP7eao&t=3674s) Save As; saved again at [1:10:04](https://www.youtube.com/watch?v=WQFelKP7eao&t=4204s) |
| `LumenCourse/blend/w13_camerasolve_tracked.blend`, `w13_camerasolve_study.blend`, `w13_camerasolve_solved.blend` and `footage/w13_plate_camera/` | 3D camera-solve study stages (170 raw tracks saved before solve; cleaned 76 tracks solved at 0.1777 px error, floor/origin/scale set, shadow-catcher crate rendered for frames 1–24) with the 108-frame plate and 24-frame render. In the [`week13` release](#vfx-plates-studies-and-exr-masters) | [1:10:33](https://www.youtube.com/watch?v=WQFelKP7eao&t=4233s), [1:13:45](https://www.youtube.com/watch?v=WQFelKP7eao&t=4425s) Save Copy, [1:19:20](https://www.youtube.com/watch?v=WQFelKP7eao&t=4760s) Save As |
| [`LumenCourse/renders/w13_station/w13_station_still_f097.png`](LumenCourse/renders/w13_station/w13_station_still_f097.png) & [`w13_compositor_graph.png`](LumenCourse/renders/w13_station/w13_compositor_graph.png) | Final composited still of frame 97 and full `COMP_Lumen_Final` node-editor screenshot saved beside version two | [1:21:28](https://www.youtube.com/watch?v=WQFelKP7eao&t=4888s), [1:22:28](https://www.youtube.com/watch?v=WQFelKP7eao&t=4948s) |
| [`LumenCourse/renders/w13_masters/`](LumenCourse/renders/w13_masters/) | Display PNG outputs for frames 1, 97 and 240 (`w13_display_0001/0097/0240_Image.png`); matching multilayer EXR masters (`w13_master_0001/0097/0240.exr`) are in the [`week13` release](#vfx-plates-studies-and-exr-masters) | [49:38](https://www.youtube.com/watch?v=WQFelKP7eao&t=2978s) |
| [`LumenCourse/renders/w13_alpha/w13_courier_rgba.png`](LumenCourse/renders/w13_alpha/w13_courier_rgba.png) & [`LumenCourse/renders/w13_keying/`](LumenCourse/renders/w13_keying/) | Transparent RGBA courier render (`w13_courier_rgba.png`) and frame-30 keying outputs (`w13_keying_0030_comp.png`, `w13_keying_0030_rgba.png`) | [8:53](https://www.youtube.com/watch?v=WQFelKP7eao&t=533s), [58:45](https://www.youtube.com/watch?v=WQFelKP7eao&t=3525s) |
| [`LumenCourse/footage/w13_bg_evening.png`](LumenCourse/footage/w13_bg_evening.png) & [`w13_label_signal.png`](LumenCourse/footage/w13_label_signal.png) | Evening background image used in the alpha and keying studies, and replacement sign label used in plane tracking | [9:08](https://www.youtube.com/watch?v=WQFelKP7eao&t=548s), [1:03:28](https://www.youtube.com/watch?v=WQFelKP7eao&t=3808s) |
| [`LumenCourse/audio/Lumen_signal_10s.wav`](LumenCourse/audio/Lumen_signal_10s.wav) & [`LumenCourse/textures/`](LumenCourse/textures/) | Station signal sound (also packed in every station `.blend`) and image textures (including the two `station_tiles` UDIM tiles) | |
| [`checkpoints/`](checkpoints/) | Twelve catch-up scenes after the building steps (see below) | |
| [`extras/w12_station_v002.blend`](extras/w12_station_v002.blend) | Lecture 12 final station file, unchanged, the starting file for Lecture 13 | [0:00](https://www.youtube.com/watch?v=WQFelKP7eao&t=0s) |
| [`extras/w13_alpha_start.blend`](extras/w13_alpha_start.blend), [`w13_objcam_start.blend`](extras/w13_objcam_start.blend), [`w13_gpfill_start.blend`](extras/w13_gpfill_start.blend) | Supplied study start files (`READ_ME` text in each describes its setup); the three footage-plate start files (`w13_keying_start`, `w13_planetrack_start`, `w13_camerasolve_start`) ship in the [`week13` release](#vfx-plates-studies-and-exr-masters) | [7:35](https://www.youtube.com/watch?v=WQFelKP7eao&t=455s), [28:35](https://www.youtube.com/watch?v=WQFelKP7eao&t=1715s), [38:50](https://www.youtube.com/watch?v=WQFelKP7eao&t=2330s) |

### VFX plates, studies and EXR masters

Image sequences, rendered tracking sequences and multilayer EXR render passes are kept out of Git. Download [`w13_vfx_studies_and_masters.zip`](https://github.com/FurkanGozukara/Blender-Full-Tutorial-Lecture-2026-2027/releases/download/week13/w13_vfx_studies_and_masters.zip) (595 MB) from the [`week13` release](https://github.com/FurkanGozukara/Blender-Full-Tutorial-Lecture-2026-2027/releases/tag/week13) and extract it directly into this `week13` folder. It adds:
- `LumenCourse/blend/w13_keying_study.blend`, `w13_planetrack_study.blend`, `w13_camerasolve_tracked.blend`, `w13_camerasolve_study.blend`, and `w13_camerasolve_solved.blend`
- `extras/w13_keying_start.blend`, `w13_planetrack_start.blend`, and `w13_camerasolve_start.blend`
- `LumenCourse/footage/w13_plate_greenscreen/` (60 PNGs), `w13_plate_sign/` (84 PNGs), and `w13_plate_camera/` (108 PNGs)
- `LumenCourse/renders/w13_masters/w13_master_0001.exr`, `w13_master_0097.exr`, and `w13_master_0240.exr`
- `LumenCourse/renders/w13_planetrack/` (84 PNGs) and `LumenCourse/renders/w13_camerasolve/` (24 PNGs)

All relative paths inside the release `.blend` files resolve cleanly against `LumenCourse/footage/` once extracted into `week13/`.

## Catch-up checkpoints

Missed a step, or want to start in the middle? Open a checkpoint, save a copy into your own `LumenCourse/blend` folder with **File > Save As**, and continue the video from the time shown. To keep your own window layout, untick **Load UI** in the **File > Open** dialog. Keep `checkpoints` and `LumenCourse` side by side so the textures and footage resolve.

| Checkpoint | Scene state | Continue the video at |
|---|---|---|
| [`w13_checkpoint_01_gpu_denoise_work.blend`](checkpoints/w13_checkpoint_01_gpu_denoise_work.blend) | `w13_station_work` with Cycles OpenImageDenoise switched to GPU and render timing baseline checked | [5:25](https://www.youtube.com/watch?v=WQFelKP7eao&t=325s) The Compositing workspace and a new compositor |
| [`w13_checkpoint_02_compositor_and_viewer.blend`](checkpoints/w13_checkpoint_02_compositor_and_viewer.blend) | New compositor tree `COMP_Lumen_Final` connected to `Group Output` and `Viewer` | [7:24](https://www.youtube.com/watch?v=WQFelKP7eao&t=444s) The alpha study file |
| [`w13_checkpoint_03_alpha_over_evening.blend`](checkpoints/w13_checkpoint_03_alpha_over_evening.blend) | `w13_alpha_study` with `Film Transparent` enabled and `Alpha Over` compositing the courier onto `w13_bg_evening.png` | [10:51](https://www.youtube.com/watch?v=WQFelKP7eao&t=651s) Factor, and light and dark backgrounds |
| [`w13_checkpoint_04_exposure_grade.blend`](checkpoints/w13_checkpoint_04_exposure_grade.blend) | Station compositor with single `Exposure` (`+0.25`) grade after Cycles denoising | [18:02](https://www.youtube.com/watch?v=WQFelKP7eao&t=1082s) The Cryptomatte pass and a new render |
| [`w13_checkpoint_05_cryptomatte_courier.blend`](checkpoints/w13_checkpoint_05_cryptomatte_courier.blend) | `Cryptomatte` Asset pass isolating `RIG_Courier` with `Hue/Saturation/Value` lift (`Value 1.2`) | [22:16](https://www.youtube.com/watch?v=WQFelKP7eao&t=1336s) A bypass beside the processed chain |
| [`w13_checkpoint_06_bypass_and_v001.blend`](checkpoints/w13_checkpoint_06_bypass_and_v001.blend) | `Bypass` Mix switch beside the processed chain and output path `//../renders/w13_station/` (same state as `w13_station_v001`) | [25:22](https://www.youtube.com/watch?v=WQFelKP7eao&t=1522s) Glare, and Bloom at its defaults |
| [`w13_checkpoint_07_glare_bloom.blend`](checkpoints/w13_checkpoint_07_glare_bloom.blend) | Restrained `Glare` Bloom (`Threshold 4.0`, `Strength 0.5`, `Size 0.5`) added to `COMP_Lumen_Final` | [28:20](https://www.youtube.com/watch?v=WQFelKP7eao&t=1700s) Object and camera data, a prepared demo |
| [`w13_checkpoint_08_gp_two_keys.blend`](checkpoints/w13_checkpoint_08_gp_two_keys.blend) | Grease Pencil `GP_SignalMark` drawn with two key drawings at frames 97 and 109 | [35:15](https://www.youtube.com/watch?v=WQFelKP7eao&t=2115s) Onion skin and the in-between |
| [`w13_checkpoint_09_gp_holds_complete.blend`](checkpoints/w13_checkpoint_09_gp_holds_complete.blend) | `GP_SignalMark` finished with onion-skin in-between (frame 101), Dope Sheet holds (cleared at frame 169) and camera check | [37:39](https://www.youtube.com/watch?v=WQFelKP7eao&t=2259s) A Line Art study |
| [`w13_checkpoint_10_straight_premul_alpha.blend`](checkpoints/w13_checkpoint_10_straight_premul_alpha.blend) | `w13_alpha_study` with the hand-built edge pixel comparing Straight vs Premultiplied alpha over blue | [45:34](https://www.youtube.com/watch?v=WQFelKP7eao&t=2734s) Back to the station |
| [`w13_checkpoint_11_exr_png_outputs.blend`](checkpoints/w13_checkpoint_11_exr_png_outputs.blend) | Station compositor with `Master EXR` multilayer and `Display PNG` File Output nodes targeting `//../renders/w13_masters/` | [49:38](https://www.youtube.com/watch?v=WQFelKP7eao&t=2978s) Three frames written |
| [`w13_checkpoint_12_station_v002_handoff.blend`](checkpoints/w13_checkpoint_12_station_v002_handoff.blend) | Completed Lecture 13 station file `w13_station_v002` saved before the banner variation | [1:23:52](https://www.youtube.com/watch?v=WQFelKP7eao&t=5032s) A worked variation on a copy, and its banner matte |

To build from the start ([0:00](https://www.youtube.com/watch?v=WQFelKP7eao&t=0s)), open `extras/w12_station_v002.blend` and save a working copy as `LumenCourse/blend/w13_station_work.blend` at [0:08](https://www.youtube.com/watch?v=WQFelKP7eao&t=8s).

## Check your scene

Values read directly from the exported files in background factory Blender 5.2.2. Unit system: **METRIC**, scale **1**. Render settings in `w13_station_v002.blend`: Cycles GPU, `128` samples, `OpenImageDenoise` on GPU (`RGB_ALBEDO_NORMAL`), `3840 × 2160` at `50%` (`1920 × 1080`), `24 fps`, frames `1` to `240`, View Transform `AgX`, `Film Transparent` off, active camera `CAM_anim`, render output `//../renders/w13_station/`, playback `AUDIO_SYNC`, saved at frame `97` (`136` objects).

| Element in `w13_station_v002.blend` | Values in the file |
|---|---|
| `ViewLayer` passes | `Cryptomatte Asset` enabled (`levels 6`), `Cryptomatte Object` off |
| Compositor `COMP_Lumen_Final` | `Render Layers` -> `Exposure` (`0.25`) -> `Hue/Saturation/Value` (`Hue 0.5`, `Saturation 1.0`, `Value 1.2`, Factor from `Cryptomatte` Matte ID `<1>,RIG_Courier` on `ViewLayer.CryptoAsset`) -> `Glare` (`Threshold 4.0`, `Smoothness 0.1`, `Strength 0.5`, `Saturation 1.0`, `Size 0.5`) -> `Bypass` Mix (`RGBA`, `Factor 0.0`, passes processed chain A; B holds unprocessed input) -> `Group Output` and `Viewer` |
| `Master EXR` (`File Output`) | Format `OPEN_EXR_MULTILAYER`, directory `//../renders/w13_masters/`, file name `w13_master_####`, items `Final`, `Beauty`, `CryptoAsset00`, `CryptoAsset01`, `CryptoAsset02` |
| `Display PNG` (`File Output.001`) | Format `PNG`, directory `//../renders/w13_masters/`, file name `w13_display_####_`, item `Image` |
| `GP_SignalMark` (Grease Pencil) | Location `(-1.066, -0.273, 1.75)`; layers `Lines` (frames `97, 101, 109, 169`) and `Fill` (frames `97, 169`); materials `Black`, `GP_Line`, `GP_Fill` |
| Timeline markers | `1` `Arrival`, `55` `Attention`, `97` `Response`, `169` `Settle` |
| `CAM_anim` (Camera) | Local location `(0.6798, -7.0175, 2.0871)`, rotation `(80.76°, 0°, 17.82°)`, focal length `45 mm` |

Separate study files:

| Study file | Values in the file |
|---|---|
| `w13_station_v001.blend` | Frame `120`, `135` objects (no `GP_SignalMark`), `COMP_Lumen_Final` with `Exposure` (`0.25`), `Cryptomatte` (`<1>,RIG_Courier`), `Hue/Saturation/Value` (`Value 1.2`) and `Bypass` Mix (`Factor 0.0`), no `Glare` or File Outputs |
| `w13_station_variation.blend` | Frame `240`; same as `w13_station_v002` with `Master EXR` and `Display PNG` muted (`mute: true`), plus `Cryptomatte.001` (`<1>,GEO_Banner`) driving `Hue/Saturation/Value.001` (`Value 1.3`) |
| `w13_alpha_study.blend` | Frame `120`, `Film Transparent` on, camera `CAM_study` (`50 mm`, location `(0.3402, 3.7113, 0.6)`, rotation `(90.21°, 0°, 161.93°)`), `COMP_AlphaStudy` (`Alpha Over` onto `w13_bg_evening.png`, plus `Blank Image` / `Set Alpha` / `Alpha Over.001` straight vs premultiplied proof) |
| `w13_objcam_study.blend` | `COMP_ObjCamDemo`: `Object Info`, `Active Camera`, `3D to Screen Space`, `Ellipse Mask`, `Warm Lift` Mix (`Factor 1.0`) |
| `w13_lineart_study.blend` | Frame `109`, `137` objects: adds `LineArt` Grease Pencil at `(-2.82, -0.29, 1.33)` with `LINEART` modifier |
| `w13_gpfill_study.blend` | Frame `1`, `136` objects: `GP_FillStudy` at `(0, -3.0, 10.0)`, layers `Fill` and `Lines` (frame `1`), materials `GP_Boundary`, `GP_FillAmber` |
| `w13_keying_study.blend` (release) | Scene `W13_Keying`, frames `1–60`, `1920 × 1080` at `100%`, `COMP_Keying`, clip `w13_plate_greenscreen`, background `w13_bg_evening.png`, output `//../renders/w13_keying/` |
| `w13_planetrack_study.blend` (release) | Scene `W13_PlaneTrack`, frames `1–84`, `1920 × 1080` at `100%`, `COMP_PlaneTrack`, clip `w13_plate_sign` (`4` tracks, `1` plane track), occlusion mask `MASK_Post`, label `w13_label_signal.png`, output `//../renders/w13_planetrack/` |
| `w13_camerasolve_tracked.blend` (release) | Scene `W13_CameraSolve`, frames `1–108`, `1920 × 1080` at `50%`, clip `w13_plate_camera` (`170` tracks saved before camera solve) |
| `w13_camerasolve_study.blend` & `w13_camerasolve_solved.blend` (release) | Scene `W13_CameraSolve`, `1920 × 1080` at `50%`, `Tracking Setup` compositor, clip `w13_plate_camera` (`76` cleaned tracks, average solve error `0.1777` px); `study` keeps frames `1–108`, `solved` renders frames `1–24` to `//../renders/w13_camerasolve/` |

## Chapters

<details>
<summary>All 84 chapters of the video</summary>

- [0:00](https://www.youtube.com/watch?v=WQFelKP7eao&t=0s) The work file and the Week 7 settings
- [1:14](https://www.youtube.com/watch?v=WQFelKP7eao&t=74s) The resolution, the first render and the steady figure
- [2:21](https://www.youtube.com/watch?v=WQFelKP7eao&t=141s) Why a finished scene is measured again, and the forecast
- [2:52](https://www.youtube.com/watch?v=WQFelKP7eao&t=172s) Denoising on the graphics processor
- [3:47](https://www.youtube.com/watch?v=WQFelKP7eao&t=227s) The other levers, then what compositing is for
- [4:39](https://www.youtube.com/watch?v=WQFelKP7eao&t=279s) The goals, upstream fixes and the save
- [5:25](https://www.youtube.com/watch?v=WQFelKP7eao&t=325s) The Compositing workspace and a new compositor
- [6:36](https://www.youtube.com/watch?v=WQFelKP7eao&t=396s) Viewer against the output
- [7:24](https://www.youtube.com/watch?v=WQFelKP7eao&t=444s) The alpha study file
- [8:21](https://www.youtube.com/watch?v=WQFelKP7eao&t=501s) A transparent render and its alpha
- [9:08](https://www.youtube.com/watch?v=WQFelKP7eao&t=548s) Alpha Over on the evening picture
- [10:51](https://www.youtube.com/watch?v=WQFelKP7eao&t=651s) Factor, and light and dark backgrounds
- [12:28](https://www.youtube.com/watch?v=WQFelKP7eao&t=748s) A holdout cut
- [13:26](https://www.youtube.com/watch?v=WQFelKP7eao&t=806s) A second view layer
- [14:46](https://www.youtube.com/watch?v=WQFelKP7eao&t=886s) The courier layer rendered, then removed
- [15:44](https://www.youtube.com/watch?v=WQFelKP7eao&t=944s) Noisy Image against Image
- [16:42](https://www.youtube.com/watch?v=WQFelKP7eao&t=1002s) One grade, toggled
- [18:02](https://www.youtube.com/watch?v=WQFelKP7eao&t=1082s) The Cryptomatte pass and a new render
- [19:07](https://www.youtube.com/watch?v=WQFelKP7eao&t=1147s) The courier picked
- [20:06](https://www.youtube.com/watch?v=WQFelKP7eao&t=1206s) A correction on the courier only
- [21:33](https://www.youtube.com/watch?v=WQFelKP7eao&t=1293s) Edges, the pass and the save
- [22:16](https://www.youtube.com/watch?v=WQFelKP7eao&t=1336s) A bypass beside the processed chain
- [24:25](https://www.youtube.com/watch?v=WQFelKP7eao&t=1465s) The output folder and the basic pipeline saved
- [25:22](https://www.youtube.com/watch?v=WQFelKP7eao&t=1522s) Glare, and Bloom at its defaults
- [26:31](https://www.youtube.com/watch?v=WQFelKP7eao&t=1591s) Threshold picks what glows
- [27:14](https://www.youtube.com/watch?v=WQFelKP7eao&t=1634s) Glow against light, and the compositor's own time
- [28:20](https://www.youtube.com/watch?v=WQFelKP7eao&t=1700s) Object and camera data, a prepared demo
- [29:39](https://www.youtube.com/watch?v=WQFelKP7eao&t=1779s) The demo across the camera move
- [30:46](https://www.youtube.com/watch?v=WQFelKP7eao&t=1846s) A blank Grease Pencil object, Draw mode and the drawing plane
- [31:51](https://www.youtube.com/watch?v=WQFelKP7eao&t=1911s) Two layers and two materials
- [33:19](https://www.youtube.com/watch?v=WQFelKP7eao&t=1999s) The brush radius and the diamond
- [33:55](https://www.youtube.com/watch?v=WQFelKP7eao&t=2035s) The fill layer
- [34:30](https://www.youtube.com/watch?v=WQFelKP7eao&t=2070s) Key drawings
- [35:15](https://www.youtube.com/watch?v=WQFelKP7eao&t=2115s) Onion skin and the in-between
- [35:53](https://www.youtube.com/watch?v=WQFelKP7eao&t=2153s) Holds in the Dope Sheet
- [36:49](https://www.youtube.com/watch?v=WQFelKP7eao&t=2209s) Two frames from the final camera
- [37:39](https://www.youtube.com/watch?v=WQFelKP7eao&t=2259s) A Line Art study
- [38:43](https://www.youtube.com/watch?v=WQFelKP7eao&t=2323s) The 5.2 fill on an imperfect boundary
- [39:41](https://www.youtube.com/watch?v=WQFelKP7eao&t=2381s) The right twin, fill leaks, and back to the station
- [40:35](https://www.youtube.com/watch?v=WQFelKP7eao&t=2435s) Film Transparent, and the alpha study again
- [41:27](https://www.youtube.com/watch?v=WQFelKP7eao&t=2487s) One edge pixel, built by hand
- [43:00](https://www.youtube.com/watch?v=WQFelKP7eao&t=2580s) Over a blue background
- [44:46](https://www.youtube.com/watch?v=WQFelKP7eao&t=2686s) Straight and premultiplied
- [45:34](https://www.youtube.com/watch?v=WQFelKP7eao&t=2734s) Back to the station
- [46:00](https://www.youtube.com/watch?v=WQFelKP7eao&t=2760s) The Master EXR
- [46:52](https://www.youtube.com/watch?v=WQFelKP7eao&t=2812s) Items into the master
- [48:21](https://www.youtube.com/watch?v=WQFelKP7eao&t=2901s) The Display PNG
- [49:38](https://www.youtube.com/watch?v=WQFelKP7eao&t=2978s) Three frames written
- [50:17](https://www.youtube.com/watch?v=WQFelKP7eao&t=3017s) Three frames compared
- [51:29](https://www.youtube.com/watch?v=WQFelKP7eao&t=3089s) The keying scene and the plate
- [52:37](https://www.youtube.com/watch?v=WQFelKP7eao&t=3157s) The plate into the Keying node
- [53:54](https://www.youtube.com/watch?v=WQFelKP7eao&t=3234s) Key colour and matte
- [55:01](https://www.youtube.com/watch?v=WQFelKP7eao&t=3301s) Levels, then despill
- [56:13](https://www.youtube.com/watch?v=WQFelKP7eao&t=3373s) Over the new background
- [57:15](https://www.youtube.com/watch?v=WQFelKP7eao&t=3435s) Light and dark backgrounds
- [58:45](https://www.youtube.com/watch?v=WQFelKP7eao&t=3525s) The keyed result and its transparent intermediate saved
- [1:00:43](https://www.youtube.com/watch?v=WQFelKP7eao&t=3643s) The sign plate in its own scene
- [1:01:50](https://www.youtube.com/watch?v=WQFelKP7eao&t=3710s) Four markers tracked
- [1:02:37](https://www.youtube.com/watch?v=WQFelKP7eao&t=3757s) The plane track and its corners
- [1:03:28](https://www.youtube.com/watch?v=WQFelKP7eao&t=3808s) The label on the sign
- [1:05:33](https://www.youtube.com/watch?v=WQFelKP7eao&t=3933s) Three frames, and what the post does
- [1:06:25](https://www.youtube.com/watch?v=WQFelKP7eao&t=3985s) The occluding mask drawn
- [1:07:02](https://www.youtube.com/watch?v=WQFelKP7eao&t=4022s) The mask follows the post
- [1:08:11](https://www.youtube.com/watch?v=WQFelKP7eao&t=4091s) The plate restored inside the mask
- [1:09:17](https://www.youtube.com/watch?v=WQFelKP7eao&t=4157s) The short result
- [1:10:12](https://www.youtube.com/watch?v=WQFelKP7eao&t=4212s) The camera plate and its lens
- [1:11:33](https://www.youtube.com/watch?v=WQFelKP7eao&t=4293s) Tracking settings and the first features
- [1:12:34](https://www.youtube.com/watch?v=WQFelKP7eao&t=4354s) Two more passes
- [1:13:55](https://www.youtube.com/watch?v=WQFelKP7eao&t=4435s) A first solve, and the moving courier
- [1:14:37](https://www.youtube.com/watch?v=WQFelKP7eao&t=4477s) The clean-up
- [1:15:20](https://www.youtube.com/watch?v=WQFelKP7eao&t=4520s) Floor, origin and scale
- [1:16:22](https://www.youtube.com/watch?v=WQFelKP7eao&t=4582s) The prop on the ground
- [1:17:24](https://www.youtube.com/watch?v=WQFelKP7eao&t=4644s) Early, middle and late
- [1:18:10](https://www.youtube.com/watch?v=WQFelKP7eao&t=4690s) A short rendered result
- [1:19:09](https://www.youtube.com/watch?v=WQFelKP7eao&t=4749s) Every stage kept
- [1:19:45](https://www.youtube.com/watch?v=WQFelKP7eao&t=4785s) Before and after
- [1:21:04](https://www.youtube.com/watch?v=WQFelKP7eao&t=4864s) The removed effect and a still
- [1:21:49](https://www.youtube.com/watch?v=WQFelKP7eao&t=4909s) The graph screenshot
- [1:22:39](https://www.youtube.com/watch?v=WQFelKP7eao&t=4959s) Version two and Week 14
- [1:23:52](https://www.youtube.com/watch?v=WQFelKP7eao&t=5032s) A worked variation on a copy, and its banner matte
- [1:25:04](https://www.youtube.com/watch?v=WQFelKP7eao&t=5104s) The banner lift
- [1:25:48](https://www.youtube.com/watch?v=WQFelKP7eao&t=5148s) Three frames re-measured
- [1:26:57](https://www.youtube.com/watch?v=WQFelKP7eao&t=5217s) The variation saved, and the recap questions
- [1:28:03](https://www.youtube.com/watch?v=WQFelKP7eao&t=5283s) Recap, last answers and the handoff

</details>

## Links

- [Blender Full Course playlist](https://www.youtube.com/playlist?list=PLYUs-JVhJLWg)
- [Course overview](../README.md)
- [`week13` release with VFX footage plates, studies and EXR masters](https://github.com/FurkanGozukara/Blender-Full-Tutorial-Lecture-2026-2027/releases/tag/week13)
- [SECourses on YouTube](https://www.youtube.com/@SECourses)
- [SECourses Patreon](https://www.patreon.com/SECourses)
- [SECourses Discord](https://discord.com/invite/software-engineering-courses-secourses-772774097734074388)

**Next lecture:** Lecture 14, Video Editing, Export, Portable Files & Python, continues from `w13_station_v002.blend`.
