# Lecture 14: Video Editing, Export, Portable Files & Python

Deliver the finished Lumen Field Station short as a checked, portable package. In Blender 5.2's Video Sequencer you assemble the 240-frame render of the Lecture 13 station and its signal sound in a new edit file, then practise in a separate editing study: split and trim, snapped moves, an overlap with a `Crossfade`, source range against timeline range, a sound bed with a keyed fade, and a 50 % proxy. Back in the station edit you add a title from a preset, an end credit and a `Compositor` effect strip, encode an MPEG-4 / H.264 / AAC short and inspect the file outside Blender. The rest of the lecture builds the `Lumen_Delivery` package: version one of the edit, a station delivery copy, a GLB of the baked rock tested in a clean scene, unused data and fake users, a purge on a copy, packed resources, a small read-only Python report, a marker tool that removes only what it owns, a breakdown of the project, a written README, and a copied package that opens and renders.

[![Watch Lecture 14 on YouTube](https://img.youtube.com/vi/9GZ1vax71VY/maxresdefault.jpg)](https://www.youtube.com/watch?v=9GZ1vax71VY)

![The checked ten-second short at frame 37: the title Lumen Field Station over the station, the courier and the lit signal lamp](preview.jpg)

**Watch on YouTube:** [Turn a Blender Animation Into a Movie: Audio, Credits and Fades in One MP4 | Lecture 14](https://www.youtube.com/watch?v=9GZ1vax71VY) (1:11:16) · [the full course playlist](https://www.youtube.com/playlist?list=PLYUs-JVhJLWg) · [course overview and all 14 lectures](../README.md)

**Lecture page with notes, chapters and transcript:** [Turn a Blender Animation Into a Movie: Audio, Credits and Fades in One MP4](https://furkangozukara.com/videos/turn-a-blender-animation-into-a-movie-audio-credits-and-fades-in-one/) · [the full course page](https://furkangozukara.com/playlists/blender-full-course-3d-modeling-materials-rendering-animation-14/)

Every time in this README opens the video at that moment.

## Files

The files were made with Blender 5.2.2 LTS; open them with Blender 5.2 or newer. The station delivery copy has every image and the signal sound packed, so it opens on its own. The edit files read the rendered frames in `LumenCourse/renders/w13_final/`, which are in the [`week14` release](#edit-files-rendered-frames-and-the-checked-video) together with the edit files themselves. Times identify the beginning of the save instruction; the saved file includes the completed action.

| File | What it is | Video |
|---|---|---|
| [`LumenCourse/Lumen_Delivery/source/w14_station_v001.blend`](LumenCourse/Lumen_Delivery/source/w14_station_v001.blend) | The station delivery copy: the Lecture 13 station with the `EXPORT_GLB` collection (`EXPORT_rock_low`), all 13 images and the sound packed, and the `lumen_report.py` text with the object-type summary added on camera | [36:47](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2207s) Save As; saved through Chapters 6 to 9 (last at [1:04:31](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3871s)) |
| `LumenCourse/blend/w14_edit_work.blend` | The station edit: the 240-frame image strip, the signal sound, the `Lumen Field Station` title, the `SECourses` credit, the `Compositor` effect strip and the MP4 output settings. In the [`week14` release](#edit-files-rendered-frames-and-the-checked-video) | [4:59](https://www.youtube.com/watch?v=9GZ1vax71VY&t=299s) Save As; last saved at [32:39](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1959s) |
| `LumenCourse/blend/w14_edit_study.blend` | The editing study: split, trims, the hero-still overlap with its `Crossfade`, the sound bed with a keyed fade, and a 50 % proxy. In the [`week14` release](#edit-files-rendered-frames-and-the-checked-video) | [9:37](https://www.youtube.com/watch?v=9GZ1vax71VY&t=577s) Save As; last saved at [18:47](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1127s) |
| `LumenCourse/Lumen_Delivery/source/w14_edit_v001.blend` | Version one of the edit in the package: sound packed, new encodes pointed at `lumen_short_v002_`, and the `README` text linked to `Lumen_Delivery/README.txt`. In the [`week14` release](#edit-files-rendered-frames-and-the-checked-video) | [33:07](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1987s) Save As; last saved at [1:08:52](https://www.youtube.com/watch?v=9GZ1vax71VY&t=4132s) |
| `LumenCourse/Lumen_Delivery/review/lumen_short_v001_0001-0240.mp4` | The checked short: H.264 High, 1920 × 1080, 24 fps, 240 frames, AAC stereo 48 kHz, 10 s. In the [`week14` release](#edit-files-rendered-frames-and-the-checked-video) | [29:10](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1750s) Render Animation |
| [`LumenCourse/Lumen_Delivery/exchange/w14_rock_low.glb`](LumenCourse/Lumen_Delivery/exchange/w14_rock_low.glb) | The exchange asset: `EXPORT_rock_low` as glTF binary (766 vertices, 1280 triangles, `MAT_Rock_Export` with base color, a merged metallic-roughness texture and a normal map) | [38:15](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2295s) |
| [`LumenCourse/blend/w14_glb_check.blend`](LumenCourse/blend/w14_glb_check.blend) | The clean test scene: the GLB re-imported and inspected, then unused data purged | [39:30](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2370s) Save As; saved again at [42:20](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2540s), [43:25](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2605s) and [44:01](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2641s) |
| [`LumenCourse/Lumen_Delivery/README.txt`](LumenCourse/Lumen_Delivery/README.txt) | The package README: checked video, edit and station sources, frames kept outside the package, exchange asset, limitations and the pass/fix status | [35:59](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2159s) Text, Save As; completed at [1:07:11](https://www.youtube.com/watch?v=9GZ1vax71VY&t=4031s) |
| [`LumenCourse/scripts/lumen_report.py`](LumenCourse/scripts/lumen_report.py) | The supplied read-only delivery report (the station copy holds it as a text with the object-type summary added at [50:14](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3014s)) | [46:47](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2807s) |
| [`LumenCourse/blend/w14_marker_tool_example.blend`](LumenCourse/blend/w14_marker_tool_example.blend) & [`LumenCourse/scripts/marker_tool.py`](LumenCourse/scripts/marker_tool.py) | The blank example file for the marker tool, saved after the last run with `COUNT = 2`, and the supplied script | [52:42](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3162s) Save As; saved at [55:38](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3338s) and [55:48](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3348s) |
| [`LumenCourse/Lumen_Delivery/review/breakdown/`](LumenCourse/Lumen_Delivery/review/breakdown/) | The project breakdown, eight images: six copied from `extras/w14_breakdown`, plus `02_topology.png` and `04_scatter_graph.png` saved on camera with Save Screenshot (Editor) | [56:40](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3400s); [57:59](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3479s), [58:58](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3538s) |
| [`LumenCourse/renders/w13_station/w13_station_still_f097.png`](LumenCourse/renders/w13_station/w13_station_still_f097.png) & [`LumenCourse/audio/Lumen_signal_10s.wav`](LumenCourse/audio/Lumen_signal_10s.wav) | The Lecture 13 hero still (used by the editing study and as breakdown image 08) and the signal sound used by the edit files | [2:16](https://www.youtube.com/watch?v=9GZ1vax71VY&t=136s), [3:02](https://www.youtube.com/watch?v=9GZ1vax71VY&t=182s) |
| [`LumenCourse/textures/`](LumenCourse/textures/) | The station's image textures, used by checkpoint 07 and the start file (the delivery copy packs them) | |
| [`checkpoints/`](checkpoints/) | Twelve catch-up scenes; five here and seven in the release (see below) | |
| [`extras/w13_station_v002.blend`](extras/w13_station_v002.blend) | Lecture 13 final station file, unchanged in this lecture, the starting file for Lecture 14 | [0:00](https://www.youtube.com/watch?v=9GZ1vax71VY&t=0s) |
| [`extras/w14_breakdown/`](extras/w14_breakdown/) | The six prepared breakdown images copied into the package in Chapter 8: earlier renders from Lectures 1, 5, 9, 10 and 13, and an animation-beats sheet from the Lecture 11 playblast | [56:40](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3400s) |

The test copy `Lumen_Delivery - Copy` that you make at [1:07:30](https://www.youtube.com/watch?v=9GZ1vax71VY&t=4050s) is not included; make it yourself with Control C and Control V in File Explorer.

### Edit files, rendered frames and the checked video

Rendered image sequences and videos are kept out of Git. Download [`w14_edit_files_and_frames.zip`](https://github.com/FurkanGozukara/Blender-Full-Tutorial-Lecture-2026-2027/releases/download/week14/w14_edit_files_and_frames.zip) (447 MB) from the [`week14` release](https://github.com/FurkanGozukara/Blender-Full-Tutorial-Lecture-2026-2027/releases/tag/week14) and extract it directly into this `week14` folder. It adds:
- `LumenCourse/blend/w14_edit_work.blend` and `w14_edit_study.blend`
- `LumenCourse/Lumen_Delivery/source/w14_edit_v001.blend`
- `LumenCourse/Lumen_Delivery/review/lumen_short_v001_0001-0240.mp4`
- `LumenCourse/renders/w13_final/` (240 PNG frames, `w13_final_0001.png` to `w13_final_0240.png`, 1920 × 1080), rendered from `w13_station_v002.blend` before the lecture
- `LumenCourse/renders/w14_proxies/` (240 proxy images at 50 %, built by Blender at [17:20](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1040s))
- the seven edit checkpoints `checkpoints/w14_checkpoint_01` to `06` and `12`

Every path inside these `.blend` files is relative and resolves once the ZIP is extracted into `week14/`.

## Catch-up checkpoints

Missed a step, or want to start in the middle? Open a checkpoint, save a copy into your own `LumenCourse/blend` folder with **File > Save As**, and continue the video from the time shown. To keep your own window layout, untick **Load UI** in the **File > Open** dialog. Keep `checkpoints` and `LumenCourse` side by side so the frames, sound and textures resolve. Checkpoints marked *release* come with the ZIP above.

| Checkpoint | Scene state | Continue the video at |
|---|---|---|
| `w14_checkpoint_01_strip_and_sound.blend` (release) | `w14_edit_work` with the 240-frame image strip on channel 1 and `Lumen_signal_10s.wav` from frame 1 on channel 2, saved after the synchronized playback | [9:24](https://www.youtube.com/watch?v=9GZ1vax71VY&t=564s) A separate editing study |
| `w14_checkpoint_02_study_cut_and_crossfade.blend` (release) | `w14_edit_study` after the split, trims and snapped move, the hero-still overlap with its `Crossfade` and the source range check | [14:43](https://www.youtube.com/watch?v=9GZ1vax71VY&t=883s) The sound bed, its waveform and volume |
| `w14_checkpoint_03_study_fade_and_proxy.blend` (release) | `w14_edit_study` finished: sound bed with a keyed fade in and out, a 50 % proxy on the second sequence strip, frames 1 to 228 | [18:47](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1127s) Back to the station edit and a title from a preset |
| `w14_checkpoint_04_title_credit_compositor.blend` (release) | `w14_edit_work` with the `Lumen Field Station` title (frames 1 to 72), the `SECourses` credit (frames 193 to 240) and the `Compositor` effect strip and modifier | [26:22](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1582s) Output settings, one at a time |
| `w14_checkpoint_05_encode_settings.blend` (release) | `w14_edit_work` with the MPEG-4 / H.264 High quality / AAC 48 kHz output into `Lumen_Delivery/review/lumen_short_v001_`, the state that rendered the checked MP4 | [32:47](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1967s) Version one in the delivery package |
| `w14_checkpoint_06_edit_v001_record.blend` (release) | `w14_edit_v001` in `Lumen_Delivery/source` with the sound packed, the output moved to `lumen_short_v002_` and the first six README lines | [36:19](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2179s) A delivery copy of the station |
| [`w14_checkpoint_07_glb_export_copy.blend`](checkpoints/w14_checkpoint_07_glb_export_copy.blend) | `w14_station_v001` with the `EXPORT_GLB` collection holding `EXPORT_rock_low`, exported as `exchange/w14_rock_low.glb` and then excluded from the view layer | [39:16](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2356s) A clean scene for the test |
| [`w14_checkpoint_08_glb_check_purged.blend`](checkpoints/w14_checkpoint_08_glb_check_purged.blend) | `w14_glb_check` with the re-imported rock inspected and unused data purged | [44:10](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2650s) What the station copy carries |
| [`w14_checkpoint_09_station_packed.blend`](checkpoints/w14_checkpoint_09_station_packed.blend) | `w14_station_v001` with every image and the sound packed, checked to render from the copy | [46:47](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2807s) The report opened in the Text Editor |
| [`w14_checkpoint_10_station_report.blend`](checkpoints/w14_checkpoint_10_station_report.blend) | `w14_station_v001` with the `lumen_report.py` text including the added object-type summary | [52:42](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3162s) A blank example file for the tool |
| [`w14_checkpoint_11_marker_tool_five.blend`](checkpoints/w14_checkpoint_11_marker_tool_five.blend) | `w14_marker_tool_example` after running `marker_tool.py` with `COUNT = 5` (five tagged markers in `MARKERS_Tool`) | [54:44](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3284s) Ownership decides what may be removed |
| `w14_checkpoint_12_readme_complete.blend` (release) | `w14_edit_v001` with the completed 17-line README text (limitations and status) | [1:07:20](https://www.youtube.com/watch?v=9GZ1vax71VY&t=4040s) One copy of the whole package |

To start from the beginning ([0:00](https://www.youtube.com/watch?v=9GZ1vax71VY&t=0s)), open `extras/w13_station_v002.blend`; Chapter 2 makes the edit file with **File > New > Video Editing**.

In the `.blend` files of this repository, the texts `lumen_report.py` and `marker_tool.py` are stored inside the file with the same content as in the video, instead of pointing at `LumenCourse/scripts/`; the scripts folder holds the supplied versions.

## Check your scene

Values read directly from the exported files in background factory Blender 5.2.2.

| Element | Values in the file |
|---|---|
| `w14_station_v001.blend` render | Scene `Scene`, Cycles, `3840 × 2160` at `50%`, `24 fps`, frames `1` to `240`, View Transform `AgX`, camera `CAM_anim`, output `//../renders/w13_station/`, compositor `COMP_Lumen_Final`, saved at frame `97` (`137` objects) |
| `w14_station_v001.blend` contents | Timeline markers `1` `Arrival`, `55` `Attention`, `97` `Response`, `169` `Settle`; sound strip `Lumen_signal_10s.wav` on channel `6`, frames `1` to `240`; `13` images and the sound packed; texts `lumen_report.py` (`40` lines) and `W07_Notes` |
| `EXPORT_GLB` collection | `EXPORT_rock_low` at `(1.55, -0.55, 0.36)`, `642` vertices, `1280` faces, material `MAT_Rock_Export`; collection excluded from the view layer |
| `w14_edit_work.blend` and `w14_edit_v001.blend` | Scene `Edit`, `1920 × 1080` at `100%`, `24 fps`, frames `1` to `240`, View Transform `Standard`. Channel 1: image strip `w13_final_0001.png` (`240` images, frames `1` to `240`) with a `Compositor` modifier; channel 2: `Lumen_signal_10s.wav`, volume `1.0`; channel 3: `Compositor` effect strip, frames `1` to `240`; channel 4: text `Lumen Field Station` (frames `1` to `72`, size `64`, position `0.1, 0.7`) and text `SECourses` (frames `193` to `240`, size `40`, position `0.2, 0.7`) |
| Encoding in the edit files | FFmpeg video, container `MPEG-4`, codec `H.264`, output quality `High`, encoding speed `Good`, keyframe interval `18`, audio `AAC` stereo `48000 Hz` at `256` kb/s; `w14_edit_work` writes `//../Lumen_Delivery/review/lumen_short_v001_`, `w14_edit_v001` writes `//../review/lumen_short_v002_` with the sound packed |
| `w14_edit_study.blend` | Scene `Edit`, frames `1` to `228`. Channel 1: sequence frames `1` to `48`, then a second strip showing source frames `97` to `240` at timeline frames `49` to `192` (50 % proxy in `//../renders/w14_proxies/`); channel 2: `w13_station_still_f097.png`, frames `181` to `228`; channel 3: `Crossfade`, frames `181` to `192`; channel 4: `Lumen_signal_10s.wav`, frames `1` to `228`, volume keyed `0` at frame `1`, `1` at `25` and `205`, `0` at `229` |
| `lumen_short_v001_0001-0240.mp4` | H.264 High, `1920 × 1080`, `yuv420p`, `24 fps`, `240` frames; AAC LC stereo `48000 Hz`; duration `10.005 s` |
| `w14_glb_check.blend` | `EXPORT_rock_low` re-imported at `(1.55, -0.55, 0.36)`, `766` vertices, `1280` faces, material `MAT_Rock_Export` with packed images `rock_basecolor`, `rock_normal` and `TEX_rock_metallic-TEX_rock_roughness`; the unused `Material` stays because of its fake user |
| `w14_marker_tool_example.blend` | Collection `MARKERS_Tool` holds `Cube` (no tag) and `MARKER_01` at `(0, -3, 0)` and `MARKER_02` at `(1.5, -3, 0)`, each a 5-vertex pyramid with the custom property `lumen_marker_tool`; text `marker_tool.py` (`40` lines, `COUNT = 2`, `SPACING = 1.5`) |

## Chapters

<details>
<summary>All 76 chapters of the video</summary>

- [0:00](https://www.youtube.com/watch?v=9GZ1vax71VY&t=0s) The finished short and what a delivery holds
- [1:11](https://www.youtube.com/watch?v=9GZ1vax71VY&t=71s) The delivery as an information contract
- [2:16](https://www.youtube.com/watch?v=9GZ1vax71VY&t=136s) Frames and the hero still in the course folder
- [3:02](https://www.youtube.com/watch?v=9GZ1vax71VY&t=182s) The sound and six kinds of files
- [3:46](https://www.youtube.com/watch?v=9GZ1vax71VY&t=226s) The delivery folder
- [4:44](https://www.youtube.com/watch?v=9GZ1vax71VY&t=284s) An edit file of its own
- [6:13](https://www.youtube.com/watch?v=9GZ1vax71VY&t=373s) The rendered frames as one image strip
- [6:59](https://www.youtube.com/watch?v=9GZ1vax71VY&t=419s) First frame, last frame and the strip's duration
- [7:52](https://www.youtube.com/watch?v=9GZ1vax71VY&t=472s) The station's sound from frame one
- [8:44](https://www.youtube.com/watch?v=9GZ1vax71VY&t=524s) Synchronized playback
- [9:24](https://www.youtube.com/watch?v=9GZ1vax71VY&t=564s) A separate editing study
- [10:18](https://www.youtube.com/watch?v=9GZ1vax71VY&t=618s) The hero still and the parts of the Sequencer
- [11:36](https://www.youtube.com/watch?v=9GZ1vax71VY&t=696s) Split at the playhead, then trim both sides
- [12:20](https://www.youtube.com/watch?v=9GZ1vax71VY&t=740s) Move with snapping and inspect the cut
- [13:02](https://www.youtube.com/watch?v=9GZ1vax71VY&t=782s) An overlap and a Crossfade
- [13:48](https://www.youtube.com/watch?v=9GZ1vax71VY&t=828s) Source range against timeline range
- [14:43](https://www.youtube.com/watch?v=9GZ1vax71VY&t=883s) The sound bed, its waveform and volume
- [15:47](https://www.youtube.com/watch?v=9GZ1vax71VY&t=947s) A keyed fade, played with the montage
- [16:46](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1006s) A proxy for a lighter Preview
- [17:44](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1064s) Full quality in the final render, and why frames
- [18:47](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1127s) Back to the station edit and a title from a preset
- [20:06](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1206s) Title placement, size and spelling
- [20:54](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1254s) The creator credit at the end
- [22:21](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1341s) The Compositor effect strip and its tree
- [23:40](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1420s) A heavy modifier: Preview and Render toggles
- [24:55](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1495s) The restrained value, the fader note and the save
- [26:22](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1582s) Output settings, one at a time
- [27:52](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1672s) Sound, output folder and the edit as the source
- [29:10](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1750s) Render Animation and the file it writes
- [29:32](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1772s) The MP4 outside Blender
- [30:53](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1853s) Container, codec and precision
- [31:38](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1898s) Colour: one transform, not two
- [32:47](https://www.youtube.com/watch?v=9GZ1vax71VY&t=1967s) Version one in the delivery package
- [33:39](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2019s) Never overwrite the good encode
- [34:30](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2070s) A written record of the successful export
- [36:19](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2179s) A delivery copy of the station
- [37:28](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2248s) An export copy in its own collection
- [38:15](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2295s) Export a GLB of the selection
- [39:16](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2356s) A clean scene for the test
- [40:23](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2423s) Inspect the imported rock
- [41:29](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2489s) What this test proves, and the other formats
- [42:20](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2540s) Unused data and the fake user
- [43:03](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2583s) Purge the check copy
- [44:10](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2650s) What the station copy carries
- [44:59](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2699s) Missing files and packing
- [45:46](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2746s) Confirm the copy still renders
- [46:47](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2807s) The report opened in the Text Editor
- [47:26](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2846s) Reading the report: imports, variables and prints
- [48:08](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2888s) Reading the report: the image loop and its limits
- [48:41](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2921s) Running the report in the Python Console
- [49:41](https://www.youtube.com/watch?v=9GZ1vax71VY&t=2981s) What a clean report does not prove
- [50:14](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3014s) An object-type summary added and run
- [51:21](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3081s) The Blender 5.2 change to Geometry Nodes inputs
- [52:08](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3128s) The same checks without code
- [52:42](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3162s) A blank example file for the tool
- [53:29](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3209s) Reading the marker tool
- [54:20](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3260s) Run with two, then five
- [54:44](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3284s) Ownership decides what may be removed
- [55:15](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3315s) Three routes to the same change
- [55:48](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3348s) Back to the station for the breakdown
- [56:40](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3400s) The breakdown folder filled from saved images
- [57:35](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3455s) A topology view saved from the viewport
- [58:36](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3516s) The scatter graph saved as a slot image
- [59:27](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3567s) What the scatter and audio graphs decide
- [59:55](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3595s) The assembled breakdown
- [1:00:33](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3633s) Forms, materials and procedural controls on the real station
- [1:01:09](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3669s) Rig, beats and the composite
- [1:02:04](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3724s) Supplied assets and their sources
- [1:02:43](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3763s) Asset checks on the baked rock: UVs and seams
- [1:03:30](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3810s) Silhouette, topology, material, and generated assets
- [1:04:31](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3871s) The README completed
- [1:05:59](https://www.youtube.com/watch?v=9GZ1vax71VY&t=3959s) Limitations and the status
- [1:07:20](https://www.youtube.com/watch?v=9GZ1vax71VY&t=4040s) One copy of the whole package
- [1:08:02](https://www.youtube.com/watch?v=9GZ1vax71VY&t=4082s) The video and the still from the copy
- [1:08:52](https://www.youtube.com/watch?v=9GZ1vax71VY&t=4132s) The copied source opens and renders
- [1:10:01](https://www.youtube.com/watch?v=9GZ1vax71VY&t=4201s) What comes next

</details>

## Links

- [Blender Full Course playlist](https://www.youtube.com/playlist?list=PLYUs-JVhJLWg)
- [Course overview](../README.md)
- [`week14` release with the edit files, the rendered frames and the checked video](https://github.com/FurkanGozukara/Blender-Full-Tutorial-Lecture-2026-2027/releases/tag/week14)
- Blender manual, Video Sequencer: https://docs.blender.org/manual/en/latest/video_editing/index.html
- Blender manual, Import & Export (glTF 2.0 and the other formats): https://docs.blender.org/manual/en/latest/files/import_export/index.html
- [SECourses on YouTube](https://www.youtube.com/@SECourses)
- [SECourses Patreon](https://www.patreon.com/SECourses)
- [SECourses Discord](https://discord.com/invite/software-engineering-courses-secourses-772774097734074388)

**End of the course:** Lecture 14 is the final lecture. The Lumen Field Station is finished and delivered as the `Lumen_Delivery` package; every lecture's files stay in this repository, and the [course overview](../README.md) lists all 14 lectures from your first Blender launch onward.
