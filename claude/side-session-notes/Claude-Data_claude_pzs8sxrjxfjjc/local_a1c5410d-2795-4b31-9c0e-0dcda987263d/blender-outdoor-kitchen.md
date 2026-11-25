# Blender previs – outdoor kitchen (sub-session)

Files are in the session folder: `rau_cau_outdoor_kitchen.blend`, script `kich-ban-vit-bo.md`, renders in `previews/`.

## Scenes
- **`OutdoorKitchen`**: 1080×1920, 24fps, frames 1–432, EEVEE.
  - Duck = A, standing on 2 stacked wooden crates behind the island.
  - Cow = B, walks in from the right along the aisle behind the island. It stops about 1.3m from the duck and faces it.
  - 11 shot cameras `CAM_S01`…`CAM_S11`, bound to markers `S01`…`S11` at frames 1, 53, 87, 110, 170, 208, 231, 262, 287, 333, 396.
  - `CAM_S01` comes from the user's viewport. Same position and direction; the lens was converted for the 9:16 frame and then widened to 36mm.
  - Fade to black is an animated `view_settings.exposure`, frames 418–432.
- **`Animatic`**: a VSE scene. It holds a Scene strip of `OutdoorKitchen` plus text strips for the dialogue subtitles and the shot labels.

## v2 update
- **Rigs:** characters now use the armatures `RIG_Duck` and `RIG_Cow`. The old empty pivots were baked into bones and then deleted.
  - Bone rotations are quaternions.
  - Helper text block `rc_bonekey` has `pq(rig, bone, euler)`, which converts pivot-style eulers into bone quaternions.
- **Cameras:** 14 cameras, `CAM_S01A`…`CAM_S11`, all with wide lenses (22–42mm).
- **Shot 10:** the cow stares at the duck in disbelief, nods slowly, shrugs, then delivers its line.
- **Shot 11:** the camera is now on the duck, who says "Ok" on screen.
- **Renders:** `previews/animatic_vit_bo_v2_0001-0432.mp4` (silent).
- **ElevenLabs audio:** waiting on the user to connect the ElevenLabs connector.

## Character rigs (v1, superseded)
No real rig, just empty pivots:
- Duck: `Duck_BodyPivot`, `Duck_HeadPivot`, `Duck_JawPivot`, `Duck_WingPivot±1`. Ladle visibility is keyed.
- Cow: `Cow_UpperPivot`, `Cow_HeadPivot`, `Cow_ArmPivot±1`, `Cow_LegPivot±1`. `Cow_Mouth` scale is keyed for talking.

Local axes: characters face local −y. +x rotation is a forward nod or lean. −x rotation on an arm raises it forward.

## Renders
- `previews/animatic_vit_bo_0001-0432.mp4`: 50% resolution, with subtitles.
- `previews/shots/S01…S11_*.png`

## Notes
- Poly Haven is unavailable until the user runs `uvx mcp-for-blender install-addon` (the addon is on protocol 13, the server expects 15).
- A render through MCP longer than about 60s returns "No data received", but Blender keeps rendering and finishes.
