# Lecture 9: Procedural Curves, Repeat Zones & Audio-Reactive Nodes

Give the Lumen Field Station a new part, a signal display built entirely with Geometry Nodes: eight bars that grow up from a fixed base, a row that stays centred when you change its count or spacing, a beveled backing frame and a ring above it. Then a ten-second sound drives it: the scene's frame becomes time in seconds, Sample Sound Frequencies measures a band of pitches, and Map Range turns the amplitude into a bar height. Three separate bands give every bar its own band, and studies cover curves (Resample Curve, Curve to Mesh, markers along a rail), a Repeat Zone and the new list and bundle data.

[![Watch Lecture 9 on YouTube](https://img.youtube.com/vi/u-pAhKMHMgY/maxresdefault.jpg)](https://www.youtube.com/watch?v=u-pAhKMHMgY)

![The signal display in front of its beveled frame at frame 97: the low and mid bars raised by the sound, the high bars at their base and the ring above swollen by the low pulse; a Cycles render of this lecture's final file](preview.jpg)

**Watch on YouTube:** [Sound In, Motion Out: Animate Geometry with a WAV File in Blender Geometry Nodes | Lecture 9](https://www.youtube.com/watch?v=u-pAhKMHMgY) (1:04:02) · [the full course playlist](https://www.youtube.com/playlist?list=PLYUs-JVhJLWg) · [course overview and all 14 lectures](../README.md)

**Lecture page with notes, chapters and transcript:** [Sound In, Motion Out: Animate Geometry with a WAV File in Blender Geometry Nodes](https://furkangozukara.com/videos/make-blender-geometry-nodes-react-to-sound-an-audio-reactive-bar/) · [the full course page](https://furkangozukara.com/playlists/blender-full-course-3d-modeling-materials-rendering-animation-14/)

Every time in this README opens the video at that moment.

## Files

The files were made with Blender 5.2.2 LTS; open them with Blender 5.2 or newer (Mesh Bevel, Sample Sound Frequencies and the list nodes are new in 5.2). Keep the folders together so the sound and the image paths resolve. Times identify the beginning of the save instruction; the saved file includes the completed action.

| File | What it is | Video |
|---|---|---|
| [`LumenCourse/blend/w09_station_work.blend`](LumenCourse/blend/w09_station_work.blend) | The Lecture 8 station saved under a new name, as saved last: `SIG_display` with its bars, centred row, beveled frame and materials (graph `GN_SignalDisplay`, frame Source Geometry), and the rail study `STUDY_SignalRail` in `W09_Studies` | [3:41](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=221s) Save As; saved again at [26:04](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1564s) |
| [`LumenCourse/blend/w09_station_v001.blend`](LumenCourse/blend/w09_station_v001.blend) | Version one: the sound strip from frame 1, Sync to Audio and the single-band response (80 to 250 Hz, Gain 3.5), with the seven controls on the modifier and the frames Timing, Analysis and Mapping | [38:14](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2294s) Save As |
| [`LumenCourse/blend/w09_station_v002.blend`](LumenCourse/blend/w09_station_v002.blend) | Version two, the final station of the lecture and the start of the next: three bands, the ring, the Output frame, the Repeat Zone tower and the list and bundle study, with `W09_Studies` disabled for rendering | [1:02:57](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3777s) Save As |
| [`LumenCourse/audio/Lumen_signal_10s.wav`](LumenCourse/audio/Lumen_signal_10s.wav) | The course's ten-second signal: mono, 48,000 Hz, 16-bit. Smooth tone pulses at 120 Hz (low), 550 Hz (mid) and 2,200 Hz (high), with silence between them. Pulse centres in seconds: 1.00 low; 2.50 mid; 4.00 low and mid; 5.25 high; 6.30 mid; 7.00 low and high; 8.40 mid. Start playback at a low volume. | Downloaded at [26:34](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1594s); added as a sound strip at [27:37](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1657s) |
| [`LumenCourse/renders/w09_timing.png`](LumenCourse/renders/w09_timing.png) | Save Screenshot (Editor) of the node editor: the Timing frame (Scene Time, Subtract, Divide by 24) | [38:45](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2325s) |
| [`LumenCourse/renders/w09_mapping.png`](LumenCourse/renders/w09_mapping.png) | Save Screenshot (Editor) of the node editor: the Mapping frame (Multiply, Map Range) into Combine XYZ | [39:09](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2349s) |
| [`LumenCourse/renders/w09_frame025.png`](LumenCourse/renders/w09_frame025.png) | Save Screenshot (Editor) of the viewport at frame 25: only the low bars stand tall | [1:02:00](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3720s) |
| [`LumenCourse/renders/w09_frame097.png`](LumenCourse/renders/w09_frame097.png) | The viewport at frame 97: the low and mid bars raised, the high bars at their base | [1:02:22](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3742s) |
| [`LumenCourse/renders/w09_frame169.png`](LumenCourse/renders/w09_frame169.png) | The viewport at frame 169: the low and high bars raised, the mid bars at their base | [1:02:42](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3762s) |
| [`LumenCourse/textures/`](LumenCourse/textures/) | The station's image textures (1024 × 1024, with the two UDIM tiles of `station_tiles`), as in Lecture 8 | |
| `LumenCourse/cache`, `exports` | The rest of the project folder, empty for now | |
| [`checkpoints/`](checkpoints/) | A saved scene after each building step (see below) | |
| [`extras/w08_station_v002.blend`](extras/w08_station_v002.blend) | The station the lecture starts from: the final file of Lecture 8, unchanged | [1:31](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=91s) |

The sound stays outside the blend files: the strip and the modifier's Sound control both use one Sound data-block that points to `//../audio/Lumen_signal_10s.wav`, relative to the file, so keep `blend` and `audio` side by side in your `LumenCourse` folder. A Sound in Geometry Nodes is only analysed; the strip in the Video Sequencer is what you hear.

The screenshots show the Screencast Keys mouse icon of the recording; they are the pictures exactly as saved in the video.

The scenes store their render output folder relative to the file (`//../renders/w07_motion_test/`, as saved in Lecture 7), so frames land in your own `LumenCourse/renders` when the file sits in `LumenCourse/blend`.

## Catch-up checkpoints

Missed a step, or want to start in the middle? Open a checkpoint, save a copy into your own `LumenCourse/blend` folder with **File > Save As**, and continue the video from the time shown. To keep your own window layout, untick **Load UI** in the **File > Open** dialog. From checkpoint 06 on, a checkpoint finds the sound relative to itself, at `../LumenCourse/audio/Lumen_signal_10s.wav`, so keep `checkpoints` and `LumenCourse` side by side; Save As keeps it pointing at the same file. If the bars stay still, check the Sound on the strip and on the modifier.

| Checkpoint | Scene state | Continue the video at |
|---|---|---|
| [`w09_checkpoint_01_line_of_points.blend`](checkpoints/w09_checkpoint_01_line_of_points.blend) | `SIG_display`, a cube at X 0.9, Y 3.1 turned 7° about Z, with `GN_SignalDisplay`: Mesh Line (Count 8, Offset X 0.12 m) into the Group Output, eight points in a row | [6:00](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=360s) A bar on every point |
| [`w09_checkpoint_02_bars_on_a_fixed_base.blend`](checkpoints/w09_checkpoint_02_bars_on_a_fixed_base.blend) | Instance on Points places a 0.06 × 0.06 × 1 m Cube, raised 0.5 m by Transform Geometry, on every point; Combine XYZ scales it to (1, 1, 0.3), so the bars grow up from their base | [8:35](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=515s) Two public controls |
| [`w09_checkpoint_03_count_spacing_and_centred_row.blend`](checkpoints/w09_checkpoint_03_count_spacing_and_centred_row.blend) | Count and Spacing on the modifier (minimums 1 and 0.02 m); width = Count × Spacing, and the row starts at −(width − Spacing) / 2, so it stays centred | [12:52](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=772s) The frame mesh |
| [`w09_checkpoint_04_beveled_frame_and_materials.blend`](checkpoints/w09_checkpoint_04_beveled_frame_and_materials.blend) | The backing frame: a Cube as wide as the row, Mesh Bevel (offsets 0.008 m, 2 segments, edges sharper than 0.5 rad), `MAT_ExposedMetal`; the bars use `MAT_Signal`; the source nodes in the frame Source Geometry | [19:37](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1177s) A rail study |
| [`w09_checkpoint_05_rail_study.blend`](checkpoints/w09_checkpoint_05_rail_study.blend) | `W09_Studies` with `STUDY_SignalRail` and `GN_RailStudy`: Resample Curve (Count 24), Curve to Mesh with a 0.03 m Curve Circle and filled caps, cones on Curve to Points (Count 8) along the rail, one control point moved 0.5 m in Y | [26:21](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1581s) The sound file |
| [`w09_checkpoint_06_sound_strip_and_audio_sync.blend`](checkpoints/w09_checkpoint_06_sound_strip_and_audio_sync.blend) | `Lumen_signal_10s.wav` as a sound strip from frame 1 to 241 in the Video Sequencer, Playback Sync set to Sync to Audio | [28:13](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1693s) Time in the graph |
| [`w09_checkpoint_07_timing_and_sound_analysis.blend`](checkpoints/w09_checkpoint_07_timing_and_sound_analysis.blend) | Scene Time Frame minus Start Frame (exposed, 1), divided by 24, drives the Time of Sample Sound Frequencies; its Sound is exposed and set to the file | [31:23](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1883s) Check the times |
| [`w09_checkpoint_08_amplitude_mapping.blend`](checkpoints/w09_checkpoint_08_amplitude_mapping.blend) | Amplitude (80 to 250 Hz) times a gain of 1, then Map Range onto 0.08 to 0.45 m (clamped), drives the bar height | [34:34](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2074s) Inspect before choosing the gain |
| [`w09_checkpoint_09_seven_controls_and_frames.blend`](checkpoints/w09_checkpoint_09_seven_controls_and_frames.blend) | Gain 3.5, Base Height 0.08 and Maximum Height 0.45 exposed (minimum 0): seven controls on the modifier; the frames Timing, Analysis and Mapping | [37:41](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2261s) Play it |
| [`w09_checkpoint_10_three_bands.blend`](checkpoints/w09_checkpoint_10_three_bands.blend) | Mid (300 to 1000 Hz) and high (1500 to 3500 Hz) analysis nodes; Index, Floored Modulo 3 and Index Switch give bars 1, 4, 7 the low band, 2, 5, 8 the mid band and 3, 6 the high band | [43:16](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2596s) Play the three bands |
| [`w09_checkpoint_11_ring_and_output_frame.blend`](checkpoints/w09_checkpoint_11_ring_and_output_frame.blend) | A ring (Curve Circle 0.12 m, profile 0.012 m) 0.75 m above the panel, scaled 1 to 1.6 by the low band through a second Map Range, joined to the output; the frame Output | [46:57](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2817s) A tower in steps |
| [`w09_checkpoint_12_repeat_tower.blend`](checkpoints/w09_checkpoint_12_repeat_tower.blend) | `STUDY_RepeatTower` (X 7, Y −7) with `GN_RepeatTower`: a Repeat Zone stacks 0.3 × 0.3 × 0.12 m blocks 0.15 m apart; Iterations 5 and Step exposed | [51:50](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3110s) Repetition is not memory |
| [`w09_checkpoint_13_list_study.blend`](checkpoints/w09_checkpoint_13_list_study.blend) | `STUDY_DataGraph`, an Empty at X 7, Y −12.4, Z 0.5, with `GN_DataStudy`: Field to List (Count 3, Index × 0.1 + 0.1), Get List Item (Index 1, 0.2) as the Size of a Cube, List Length | [56:17](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3377s) A bundle that travels |
| [`w09_checkpoint_14_bundle_study.blend`](checkpoints/w09_checkpoint_14_bundle_study.blend) | Value 1.5 in Combine Bundle, Set Geometry Bundle on the cube, Transform Geometry Z 0.3, Get Geometry Bundle, Get Bundle Item (`Value`) as the scale of a second Transform Geometry | [59:16](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3556s) Direct time and a clean output |
| [`w09_checkpoint_15_studies_out_of_render.blend`](checkpoints/w09_checkpoint_15_studies_out_of_render.blend) | `W09_Studies` disabled for rendering, so the three studies stay saved but never render; the display at its chosen values (Count 8, Gain 3.5) | [1:00:06](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3606s) Four frames |

To build from the start ([1:31](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=91s)), open `extras/w08_station_v002.blend` and save a working copy into `LumenCourse/blend`, as the video does at [3:41](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=221s). Download the sound into `LumenCourse/audio` before chapter *The sound file* ([26:21](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1581s)).

## Check your scene

Values of version two, `w09_station_v002.blend`, read from the file. Unit system: **METRIC**, scale **1**; 1 Blender unit is 1 metre. The render settings are those of Lecture 8: camera `CAM_hero`, 3840 × 2160 at 50 %, Cycles, 128 samples, AgX.

| Setting | Value in the file |
|---|---|
| Frame rate | 24 fps (frame rate base 1), frames 1 to 240: ten seconds |
| Playback Sync | Sync to Audio |
| Sound strip | `Lumen_signal_10s.wav` in the Video Sequencer of `Scene`, channel 6, frames 1 to 241 (240 frames) |
| Sound data-block | `Lumen_signal_10s.wav`, `//../audio/Lumen_signal_10s.wav`, used by the strip and by the modifier |

| Object | Collection | Location X, Y, Z (m) | Values in the file |
|---|---|---|---|
| SIG_display | STATION | 0.9, 3.1, 0 | Rotation Z 7°, scale 1; its own cube is replaced by the graph. Geometry Nodes modifier `GN_SignalDisplay`: Count 8, Spacing 0.12, Start Frame 1, Sound `Lumen_signal_10s.wav`, Gain 3.5, Base Height 0.08, Maximum Height 0.45. 0.96 m wide; at frame 1 every bar is 0.08 m tall and the ring tops out at 0.762 m |
| STUDY_SignalRail | W09_Studies | 7, −10, 0.3 | A Bezier curve whose second control point sits at (1, 0.5, 0); `GN_RailStudy`: Resample Curve (Count 24; Length mode tried at 0.3 m) into Curve to Mesh with a Curve Circle profile (radius 0.03 m, Fill Caps), and Curve to Points (Count 8) into Instance on Points of a Cone (bottom radius 0.04 m, depth 0.1 m) with the points' Rotation; Join Geometry |
| STUDY_RepeatTower | W09_Studies | 7, −7, 0 | `GN_RepeatTower` with Iterations 5 and Step 0.15 on the modifier: five 0.3 × 0.3 × 0.12 m blocks, 40 vertices |
| STUDY_DataGraph | W09_Studies | 7, −12.4, 0.5 | An Empty (Plain Axes) with `GN_DataStudy`: the list picks 0.2 for the cube, the bundle carries 1.5 to its scale, so the cube ends 0.3 m wide |

`W09_Studies` and `W08_Studies` are disabled for rendering, `SRC_Scatter` stays as in Lecture 8, and `W07_Volume_Study` stays excluded from the view layer.

`GN_SignalDisplay` reads from left to right in five frames:

| Frame | Nodes and values |
|---|---|
| Source Geometry | Bars: Cube 0.06 × 0.06 × 1 m, Set Material `MAT_Signal`, Transform Geometry Z 0.5. Row: Mesh Line (Offset mode) with Count from the modifier, Offset (Spacing, 0, 0) and Start Location (−(Count × Spacing − Spacing) × 0.5, 0, 0). Frame: Cube (Count × Spacing, 0.06, 0.62), Mesh Bevel (Edges, four offsets 0.008 m, Segments 2; Selection: Edge Angle unsigned greater than 0.5), Set Material `MAT_ExposedMetal`, Transform Geometry (0, 0.06, 0.31) |
| Timing | Scene Time Frame − Start Frame, ÷ 24: time in seconds, 0 at frame 1 |
| Analysis | Sample Sound Frequencies, three times on the same Sound and Time: Low 80 to 250 Hz, 300 to 1000 Hz, 1500 to 3500 Hz; FFT Size 4096, Hann window, All Channels on. Index, Floored Modulo 3 and Index Switch choose each bar's band |
| Mapping | Multiply by Gain, then Map Range (From 0 to 1, To Base Height to Maximum Height, clamped) into the Z of Combine XYZ (1, 1, Z), the Scale of Instance on Points |
| Output | Instance on Points; the ring: Curve Circle 0.12 m into Curve to Mesh with a 0.012 m Curve Circle profile, Transform Geometry Z 0.75 with Scale from Map Range (low band, From 0 to 0.25, To 1 to 1.6, clamped); Join Geometry gathers bars, frame and ring |

Bar heights read from the file (bars 1 to 8 from left to right, metres):

| Frame | Time | Bars 1, 4, 7 (low) | Bars 2, 5, 8 (mid) | Bars 3, 6 (high) |
|---|---|---|---|---|
| 1 | 0 s | 0.08 | 0.08 | 0.08 |
| 25 | 1 s | 0.409 | 0.08 | 0.08 |
| 97 | 4 s | 0.435 | 0.328 | 0.08 |
| 169 | 7 s | 0.334 | 0.08 | 0.285 |

## Chapters

<details>
<summary>All 54 chapters of the video</summary>

- [0:00](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=0s) The signal display, playing
- [1:14](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=74s) The graph behind it
- [1:56](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=116s) A new part for the station
- [3:06](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=186s) The scene's clock
- [3:41](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=221s) A file for this lecture
- [3:59](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=239s) A host object
- [4:44](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=284s) A line of positions
- [6:00](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=360s) A bar on every point
- [7:38](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=458s) The base at zero
- [8:35](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=515s) Two public controls
- [9:52](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=592s) A width the row depends on
- [11:57](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=717s) Change the count
- [12:52](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=772s) The frame mesh
- [14:48](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=888s) Mesh Bevel
- [16:06](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=966s) Inspect, then the chosen size
- [17:02](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1022s) Choosing edges by angle
- [18:21](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1101s) Materials and a frame
- [19:37](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1177s) A rail study
- [20:46](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1246s) Resample by count
- [22:10](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1330s) Resample by length
- [22:59](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1379s) Markers along the rail
- [25:26](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1526s) Change the source curve
- [26:04](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1564s) Save and return
- [26:21](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1581s) The sound file
- [26:59](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1619s) A Timeline and audio sync
- [27:23](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1643s) The sound strip
- [28:13](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1693s) Time in the graph
- [30:19](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1819s) The analysis node and its sound
- [31:23](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1883s) Check the times
- [32:14](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1934s) The band
- [32:55](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=1975s) What the window means
- [33:31](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2011s) Build the mapping
- [34:34](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2074s) Inspect before choosing the gain
- [35:41](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2141s) Controls and frames
- [37:41](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2261s) Play it
- [38:14](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2294s) Version one
- [38:40](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2320s) Two screenshots
- [39:32](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2372s) Separate measurements
- [41:26](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2486s) Which bar reads which band
- [43:16](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2596s) Play the three bands
- [43:43](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2623s) A ring variation
- [46:19](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2779s) Play the ring
- [46:57](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2817s) A tower in steps
- [48:24](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=2904s) One block per round
- [51:50](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3110s) Repetition is not memory
- [52:14](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3134s) Stable variation
- [52:57](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3177s) A list
- [56:17](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3377s) A bundle that travels
- [59:16](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3556s) Direct time and a clean output
- [1:00:06](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3606s) Four frames
- [1:00:39](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3639s) Reuse test
- [1:01:05](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3665s) Moving the start
- [1:01:49](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3709s) Screenshots and version two
- [1:03:13](https://www.youtube.com/watch?v=u-pAhKMHMgY&t=3793s) Questions and next lecture

</details>

## Links

- Official Blender download: https://www.blender.org/download/
- Blender manual: https://docs.blender.org/manual/en/latest/
- Screencast Keys, the add-on that shows the pressed keys in the video: https://github.com/nutti/Screencast-Keys (no add-on is included here)

Next: Lecture 10, Rigging, Weights, IK, Drivers & Shape Keys, continues from `LumenCourse/blend/w09_station_v002.blend` and rigs the courier. Keep version two and the `audio` folder together in your `LumenCourse` folder.
