# Lecture 11: Animation, Graph Editor, NLA & Seamless Loops

Animate the rigged courier robot of the Lumen Field Station in a ten-second story told in four beats without a word: it hops in (**Arrival**), notices the glowing beacon (**Attention**), answers with a wave (**Response**) and settles (**Settle**). Plan the shot with Timeline markers, choose rotation modes before setting first keys, block stepped poses with deliberate holds, refine timing and spacing in the Graph Editor with Motion Paths, add anticipation, offsets, antenna follow-through, Blink and Squint shape keys, explore Actions and slots, reuse a wave in the NLA, build a seamless 24-frame loop, orbit a dedicated animation camera from an Empty pivot, and verify the motion with a playblast.

[![Watch Lecture 11 on YouTube](https://img.youtube.com/vi/SvWuy1G1acY/maxresdefault.jpg)](https://www.youtube.com/watch?v=SvWuy1G1acY)

![The courier beside the Lumen Field Station raising its right arm in a wave toward the glowing beacon at frame 128; a Cycles render of this lecture's final file through CAM_anim](preview.jpg)

**Watch on YouTube:** [Animate a Robot in Blender 5.2: Hop, Look, Wave and Settle in 10 Seconds | Lecture 11](https://www.youtube.com/watch?v=SvWuy1G1acY) (1:13:49) · [the full course playlist](https://www.youtube.com/playlist?list=PLYUs-JVhJLWg) · [course overview and all 14 lectures](../README.md)

**Lecture page with notes, chapters and transcript:** [Animate a Robot in Blender 5.2: Hop, Look, Wave and Settle in 10 Seconds](https://furkangozukara.com/videos/animate-a-camera-in-blender-a-slow-orbit-and-a-quick-playblast/) · [the full course page](https://furkangozukara.com/playlists/blender-full-course-3d-modeling-materials-rendering-animation-14/)

Every time in this README opens the video at that moment.

## Files

The files were made with Blender 5.2.2 LTS; open them with Blender 5.2 or newer. The signal sound (`Lumen_signal_10s.wav`) is packed into every `.blend` file, so a single downloaded file also opens on its own; keep the folders together so the image textures resolve. Times identify the beginning of the save instruction; the saved file includes the completed action.

| File | What it is | Video |
|---|---|---|
| [`LumenCourse/blend/w11_station_work.blend`](LumenCourse/blend/w11_station_work.blend) | Working file for Lecture 11: 24 fps, frames 1 to 240, four beat markers (`Arrival`, `Attention`, `Response`, `Settle`), `XYZ Euler` on `root`, `body`, `head` and `arm.R`, start pose and first keys with Auto Keying on | [2:24](https://www.youtube.com/watch?v=SvWuy1G1acY&t=144s) Save As; saved again at [11:24](https://www.youtube.com/watch?v=SvWuy1G1acY&t=684s) |
| [`LumenCourse/blend/w11_station_blocking.blend`](LumenCourse/blend/w11_station_blocking.blend) | Originally saved as the stepped blocking pass at [18:28](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1108s), then updated at [42:29](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2549s) with the refined spline pass, Graph Editor timing/spacing, anticipation, offsets, antenna follow-through, the bouncing-ball study (`W11_Studies`, hidden), and Blink/Squint keys (use `checkpoints/w11_checkpoint_03_stepped_blocking.blend` for the pure stepped pass) | [18:28](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1108s) Save As; saved again at [42:29](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2549s) |
| [`LumenCourse/blend/w11_station_v001.blend`](LumenCourse/blend/w11_station_v001.blend) | Version one: `ACT_Courier_Arrival` named with slot `RIG_Courier`, Object Mode In-Betweens complete, then updated with `CAM_anim` orbiting on `CAM_pivot`, playblast path (`//../renders/w11_playblast/`) and response timed to the signal pulse | [42:40](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2560s) Save As; saved again at [44:32](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2672s), [47:33](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2853s) and [1:09:51](https://www.youtube.com/watch?v=SvWuy1G1acY&t=4191s) |
| [`LumenCourse/blend/w11_wave_nla.blend`](LumenCourse/blend/w11_wave_nla.blend) | Separate NLA reuse study: `ACT_Courier_Arrival` pushed down as a strip (frames 1–192, Hold), `ACT_Courier_Wave` repeated twice (frames 176–208, Nothing, 4-frame blend in/out), and `ACT_Courier_Nod` saved with Fake User | [47:44](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2864s) Save As; saved again at [52:15](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3135s) |
| [`LumenCourse/blend/w11_loop_study.blend`](LumenCourse/blend/w11_loop_study.blend) | Separate seamless loop study: 24-frame display range (1–24) with `LOOP_Pivot` and `LOOP_Marker` spinning linearly 0° to 360° from frame 1 to frame 25 | [53:09](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3189s) Save As; saved again at [1:03:06](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3786s) |
| [`LumenCourse/blend/w11_station_v002.blend`](LumenCourse/blend/w11_station_v002.blend) | Version two, the final file of the lecture and the starting file for Lecture 12: refined final timing with four clean markers (`Arrival` 1, `Attention` 55, `Response` 97, `Settle` 169), `ACT_Courier_Arrival`, and `CAM_anim` on `CAM_pivot` | [1:13:05](https://www.youtube.com/watch?v=SvWuy1G1acY&t=4385s) Save As |
| [`LumenCourse/audio/Lumen_signal_10s.wav`](LumenCourse/audio/Lumen_signal_10s.wav) | Lecture 9's signal sound, which the station's signal display uses (also packed inside every `.blend`) | |
| [`LumenCourse/textures/`](LumenCourse/textures/) | The station's image textures (including the two UDIM tiles of `station_tiles`), as in Lectures 9 and 10 | |
| `LumenCourse/renders/w11_playblast`, `cache`, `exports` | Empty output folders ready for your own 240-frame playblast (`Render Playblast`, [1:08:48](https://www.youtube.com/watch?v=SvWuy1G1acY&t=4128s)) and later weeks | |
| [`checkpoints/`](checkpoints/) | Twelve catch-up scenes covering every major building milestone (see below) | |
| [`extras/w10_station_v002.blend`](extras/w10_station_v002.blend) | The station the lecture starts from: the final rigged file of Lecture 10, unchanged | [2:10](https://www.youtube.com/watch?v=SvWuy1G1acY&t=130s) |

The NLA study (`w11_wave_nla.blend`) and seamless loop study (`w11_loop_study.blend`) stay separate copies so the main story file (`w11_station_v001.blend` → `w11_station_v002.blend`) remains clean and readable. The 240-frame viewport playblast rendered at [1:08:48](https://www.youtube.com/watch?v=SvWuy1G1acY&t=4128s) is over 500 MB of PNGs, so `LumenCourse/renders/w11_playblast/` is kept empty — open `w11_station_v002.blend` and run **Render Playblast** (or `F3` → *Render Playblast*) to generate it locally.

## Catch-up checkpoints

Missed a step, or want to start in the middle? Open a checkpoint, save a copy into your own `LumenCourse/blend` folder with **File > Save As**, and continue the video from the time shown. To keep your own window layout, untick **Load UI** in the **File > Open** dialog. Keep `checkpoints` and `LumenCourse` side by side so the textures resolve.

| Checkpoint | Scene state | Continue the video at |
|---|---|---|
| [`w11_checkpoint_01_markers_and_euler.blend`](checkpoints/w11_checkpoint_01_markers_and_euler.blend) | 24 fps, frames 1–240, four beat markers (`Arrival` 1, `Attention` 49, `Response` 97, `Settle` 169); `root`, `body`, `head` and `arm.R` switched to `XYZ Euler` | [6:18](https://www.youtube.com/watch?v=SvWuy1G1acY&t=378s) The root's start pose and its first key |
| [`w11_checkpoint_02_first_keys_and_autokey.blend`](checkpoints/w11_checkpoint_02_first_keys_and_autokey.blend) | Start pose and first keys set on `root`, `head` and `arm.R` with Auto Keying enabled | [11:35](https://www.youtube.com/watch?v=SvWuy1G1acY&t=695s) Blocking the takeoff and a hold you decide |
| [`w11_checkpoint_03_stepped_blocking.blend`](checkpoints/w11_checkpoint_03_stepped_blocking.blend) | Complete stepped blocking of all four beats (`Arrival`, `Attention`, `Response`, `Settle`), matching the [18:28](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1108s) Save As | [18:46](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1126s) Bézier interpolation and the drift it reveals |
| [`w11_checkpoint_04_holds_and_planted_root.blend`](checkpoints/w11_checkpoint_04_holds_and_planted_root.blend) | Bézier spline pass with duplicated hold keys in the Dope Sheet and `root` planted before takeoff | [22:16](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1336s) The Graph Editor and one curve in Local View |
| [`w11_checkpoint_05_hop_timing_and_spacing.blend`](checkpoints/w11_checkpoint_05_hop_timing_and_spacing.blend) | Refined hop timing and spacing in the Graph Editor: linear flight, sharp landing contact, Auto Clamped handles | [29:04](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1744s) Anticipation, settle and the wave swings |
| [`w11_checkpoint_06_anticipation_offsets_and_antenna.blend`](checkpoints/w11_checkpoint_06_anticipation_offsets_and_antenna.blend) | Anticipation, wave swings, staggered offsets across bones and antenna follow-through | [35:19](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2119s) A bouncing ball with a sharp, squashed contact |
| [`w11_checkpoint_07_bouncing_ball_study.blend`](checkpoints/w11_checkpoint_07_bouncing_ball_study.blend) | `STUDY_Ball` in collection `W11_Studies` with sharp contact and squash-and-stretch (`STUDY_BallAction`, frames 1–28) | [39:07](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2347s) Blink keyed through its custom property |
| [`w11_checkpoint_08_blink_and_squint_keys.blend`](checkpoints/w11_checkpoint_08_blink_and_squint_keys.blend) | `blink` custom property and `Squint` shape key Action keyed (`STUDY_EyelidSeedAction`, frames 70–82), `W11_Studies` hidden | [42:40](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2560s) Version one, watched once, one problem noted |
| [`w11_checkpoint_09_named_action_and_inbetweens.blend`](checkpoints/w11_checkpoint_09_named_action_and_inbetweens.blend) | `ACT_Courier_Arrival` named with slot `RIG_Courier` and Object Mode In-Betweens finished (exact version-one state before the NLA and loop studies) | [47:44](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2864s) Push Down the arrival into an NLA strip |
| [`w11_checkpoint_10_nla_wave_strip.blend`](checkpoints/w11_checkpoint_10_nla_wave_strip.blend) | NLA study with `ACT_Courier_Arrival` (1–192, Hold) and repeated `ACT_Courier_Wave` (176–208, Repeat 2, Nothing, 4-frame blends) | [51:26](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3086s) Fake User and what survives a reopen |
| [`w11_checkpoint_11_loop_pivot_and_linear_spin.blend`](checkpoints/w11_checkpoint_11_loop_pivot_and_linear_spin.blend) | Loop study with `LOOP_Pivot` and `LOOP_Marker` spinning linearly 0° to 360° from frame 1 to 25 (display range 1–24) | [58:30](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3510s) Loop camera and motion blur at the loop point |
| [`w11_checkpoint_12_anim_camera_and_orbit.blend`](checkpoints/w11_checkpoint_12_anim_camera_and_orbit.blend) | `CAM_anim` parented to `CAM_pivot` with a six-degree orbit over frames 1–240 | [1:06:56](https://www.youtube.com/watch?v=SvWuy1G1acY&t=4016s) Time the response to the signal's pulse |

To build from the start ([2:10](https://www.youtube.com/watch?v=SvWuy1G1acY&t=130s)), open `extras/w10_station_v002.blend` and save a working copy as `LumenCourse/blend/w11_station_work.blend`, as the video does at [2:24](https://www.youtube.com/watch?v=SvWuy1G1acY&t=144s).

## Check your scene

Values read directly from the exported files. Unit system: **METRIC**, scale **1** (1 Blender unit = 1 metre). Render settings in `w11_station_v002.blend`: Cycles, `3840 × 2160` at `50%`, `24 fps`, frames `1` to `240`, active camera `CAM_anim`, render output `//../renders/w11_playblast/`, saved in Pose Mode at frame 1.

| Element in `w11_station_v002.blend` | Values in the file |
|---|---|
| Timeline markers | `1` `Arrival`, `55` `Attention`, `97` `Response`, `169` `Settle` |
| `RIG_Courier` rotation modes | `XYZ Euler`: `root`, `body`, `head`, `arm.R`; `Quaternion (WXYZ)`: `antenna.01`, `antenna.02`, `arm.L` |
| `ACT_Courier_Arrival` | Slot `RIG_Courier`, frames `1.0` to `192.0` (assigned to `RIG_Courier`) |
| `CAM_pivot` (Empty) | Location `(-1.4, -1.6, 0.6)`, rotation `(0°, 0°, 0°)` at frame 1; action `CAM_pivotAction` (frames `1.0` to `240.0`, 6° orbit) |
| `CAM_anim` (Camera) | Parent `CAM_pivot`, local location `(0.6798, -7.0175, 2.0871)`, rotation `(80.76°, 0°, 17.82°)` |
| Study Actions kept in file | `STUDY_BallAction` (slot `STUDY_Ball`, frames `1.0` to `28.0`), `STUDY_EyelidSeedAction` (slot `Key`, frames `70.0` to `82.0`), `CAM_motionAction` (slot `CAM_motion`, frames `1.0` to `240.0`) |

Separate study files:

| Study file | Values in the file |
|---|---|
| `w11_wave_nla.blend` | `RIG_Courier` active action `<No Action>`; NLA track 1 `ACT_Courier_Arrival` strip `1–192` (Repeat `1`, Extrapolation `Hold`, Blend `0`/`0`); NLA track 2 `ACT_Courier_Wave` strip `176–208` (Repeat `2`, Extrapolation `Nothing`, Blend `4`/`4`); `ACT_Courier_Nod` saved with Fake User (`F`) |
| `w11_loop_study.blend` | Frame range `1–24` at `24 fps`; `LOOP_Pivot` (Empty) at `(0, 0, 2.64)`, `XYZ Euler`, action `LOOP_PivotAction` frames `1–25` (`0°` to `360°`, Linear); `LOOP_Marker` (`0.45 × 0.1 × 0.1 m`) at `(0.35, 0, 2.64)`, parent `LOOP_Pivot` |

## Chapters

<details>
<summary>All 45 chapters of the video</summary>

- [0:00](https://www.youtube.com/watch?v=SvWuy1G1acY&t=0s) The finished ten-second robot short in four beats
- [1:59](https://www.youtube.com/watch?v=SvWuy1G1acY&t=119s) Back to last week's rigged courier file
- [2:24](https://www.youtube.com/watch?v=SvWuy1G1acY&t=144s) A file of its own and an animation layout
- [3:42](https://www.youtube.com/watch?v=SvWuy1G1acY&t=222s) 24 fps, ten seconds and four beat markers
- [5:01](https://www.youtube.com/watch?v=SvWuy1G1acY&t=301s) Choose the rotation mode before the first key
- [6:18](https://www.youtube.com/watch?v=SvWuy1G1acY&t=378s) The root's start pose and its first key
- [7:38](https://www.youtube.com/watch?v=SvWuy1G1acY&t=458s) Playhead versus keys: moving a key changes timing
- [9:35](https://www.youtube.com/watch?v=SvWuy1G1acY&t=575s) Auto Keying keys only what changed
- [10:57](https://www.youtube.com/watch?v=SvWuy1G1acY&t=657s) First keys for the head and the arm
- [11:35](https://www.youtube.com/watch?v=SvWuy1G1acY&t=695s) Blocking the takeoff and a hold you decide
- [12:42](https://www.youtube.com/watch?v=SvWuy1G1acY&t=762s) The hop: apex, landing and a side contact check
- [14:57](https://www.youtube.com/watch?v=SvWuy1G1acY&t=897s) Poses for attention, response and settle
- [16:42](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1002s) Stepped pass, silhouette check, save the blocking
- [18:46](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1126s) Bézier interpolation and the drift it reveals
- [19:49](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1189s) Holds are keys: duplicate them in the Dope Sheet
- [21:19](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1279s) Keep the root planted before the takeoff
- [22:16](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1336s) The Graph Editor and one curve in Local View
- [23:09](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1389s) Timing moves the landing, Motion Paths show spacing
- [25:11](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1511s) Spacing: a linear flight and sharp contacts
- [27:06](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1626s) Overshoot, Auto Clamped handles and the checkpoint
- [29:04](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1744s) Anticipation, settle and the wave swings
- [31:27](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1887s) Offsets so the parts never move together
- [32:28](https://www.youtube.com/watch?v=SvWuy1G1acY&t=1948s) Energetic or cautious by scaling keys in time
- [33:32](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2012s) Antenna follow-through and one key removed
- [35:19](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2119s) A bouncing ball with a sharp, squashed contact
- [39:07](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2347s) Blink keyed through its custom property
- [40:35](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2435s) Squint gets its own shape key Action
- [42:40](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2560s) Version one, watched once, one problem noted
- [44:46](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2686s) Name the Action and read its slot
- [45:57](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2757s) Object Mode In-Betweens on the bouncing ball
- [47:44](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2864s) Push Down the arrival into an NLA strip
- [48:32](https://www.youtube.com/watch?v=SvWuy1G1acY&t=2912s) A wave Action as a moved, repeated strip
- [50:36](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3036s) Strip extrapolation: Hold or Nothing, with blending
- [51:26](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3086s) Fake User and what survives a reopen
- [53:09](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3189s) A loop study: pivot, marker bar and spin
- [56:06](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3366s) Linear spin across the wrap and loop modes
- [58:30](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3510s) Loop camera and motion blur at the loop point
- [1:01:16](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3676s) Why the spin stays Euler, not Quaternion
- [1:03:41](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3821s) A camera of its own for the motion
- [1:04:55](https://www.youtube.com/watch?v=SvWuy1G1acY&t=3895s) An Empty pivot and a six-degree camera orbit
- [1:06:56](https://www.youtube.com/watch?v=SvWuy1G1acY&t=4016s) Time the response to the signal's pulse
- [1:08:21](https://www.youtube.com/watch?v=SvWuy1G1acY&t=4101s) Render a playblast, check first and last frames
- [1:10:05](https://www.youtube.com/watch?v=SvWuy1G1acY&t=4205s) One correction, compared at real speed
- [1:11:14](https://www.youtube.com/watch?v=SvWuy1G1acY&t=4274s) The strongest pose and the final timing plan
- [1:12:32](https://www.youtube.com/watch?v=SvWuy1G1acY&t=4352s) Save version two, then next week's cloth

</details>

## Links

- [Blender Full Course playlist](https://www.youtube.com/playlist?list=PLYUs-JVhJLWg)
- [Course overview](../README.md)
- [SECourses on YouTube](https://www.youtube.com/@SECourses)
- [SECourses Patreon](https://www.patreon.com/SECourses)
- [SECourses Discord](https://discord.com/invite/software-engineering-courses-secourses-772774097734074388)

**Next lecture:** Lecture 12 adds simulated cloth on the station banner, continuing from `w11_station_v002.blend`.
