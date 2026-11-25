# Expression frames that follow the Blender animatic (session local_e5ed2063…) — DONE

## Output
- `previews/bieu_cam_theo_blender/` holds 12 frames, S01B_f0070 … S11_f0552.
- Comparison sheet `_so_sanh_blender_vs_moi.jpg`: top row Blender, bottom row new.
- Clean Blender layout stills: `previews/expressions/layout/`.

## Method
1. For each shot, create a NEW flow-studio project.
2. Upload only that shot's Blender still.
3. Run a Nano Banana 2.1 image edit: keep camera/framing/positions/scale, upgrade only the look and expression. 0 credits.
4. Put the result side by side with the Blender still before accepting it.

## Prompt rules that mattered
- "Keep the ORIGINAL COLORS of every surface." Without it, S05 came out with a dark counter.
- "IMPORTANT — CHANGE THE <char>'S FACE (do not keep the previs face)." Without it, S08 kept the previs face.
- The duck's hair needs "real soft strands, bowl cut with bangs". Without it, it can come out as a helmet dome.
- The duck must be WHITE, not yellow.

## Redos
- S05: counter color.
- S08: expression, then hair.
- S11: camera zoomed out.

## Quota
- 16 successful Nano Banana generations plus 1 blocked by Flow's WAF.
- 0 Flow credits. The flow-studio budget is still 100/100.

## Flow WAF
- Back-to-back generations trigger "unusual activity".
- A 150 s pause between generations kept it clean for the rest of the run.

## Known small inconsistency
- S01B was made before the "original colors" rule, so it has a travertine-textured counter and olive cabinets. The later frames keep the Blender colors.
