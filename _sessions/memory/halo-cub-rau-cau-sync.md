---
name: halo-cub-rau-cau-sync
description: Mam_Studio / Halo_Cub episode 1 Rau_cau came from a Windows machine via zip on 2026-11-16; this project root now stands in for the Windows Mam_studio root
metadata:
  node_type: memory
  type: project
  originSessionId: f97fab76-ce41-491b-9ac9-954cf7460b26
  modified: 2026-11-16T13:53:14.756Z
---

On 2026-11-16 the owner had me sync `~/Downloads/MaiVy/Rau_cau_SESSION_ZIP_2026-11-16.zip` (made on Windows, root `E:\MikeVee\Freelancer\Hoat hinh AI\Mam_studio\`) into this project, unchanged: `Halo_Cub/Rau_cau/` and the skill `.claude/skills/ve-storyboard-phim-ngan/`. The owner said not to fix anything during the sync.

Later the same day, on the owner's request, I installed PowerShell 7.6.9 (`brew install powershell`, pulls .NET 10) and added `scripts/ghep_storyboard.swift`, a macOS port of the board script, because `ghep_storyboard.ps1` uses System.Drawing, which needs Windows GDI+ and fails under pwsh on macOS. The .ps1 stays for the Windows machine; SKILL.md lists both. Ref-sheet compositing (step 5) still has no macOS tool.

Flow on this Mac: the user-level `gflow` MCP (0.96.1) is signed in as the Thomhouse account (profile thomhouseq7), not the Windows Pro account. With the owner's yes it rendered storyboard S08–S10 on 2026-11-16 into new Flow project "Halo_Cub Rau_cau - storyboard" (99ff0079-850e-49d6-a850-cb115a283e93); nano2 with 3 reference images cost 0 credits (balance 1050 before and after). Render notes and flaws are in `storyboard/storyboard_bang_panel_NHAP.md`; PROJECT_INDEX was not updated (storyboard not yet approved, and the Windows copy is the original).

Known gaps left as-is: the docs still use Windows paths; the zip's handoff names a `google-flow` tool `gen_i2i`, while this Mac's Flow MCP is `gflow` with other tool names; the six Windows session ids (Rau_cau coordinator plus #1–#6) do not exist on this Mac; the stray Obsidian vault `Halo_Cub/Rau_cau/Rau_cau/` was left out of the zip on purpose.

**Why:** a later session should not hunt for the Windows sessions or "fix" paths without being asked.

**How to apply:** read `Halo_Cub/Rau_cau/Rau_cau_SESSION_ZIP_2026-11-16.md` then `PROJECT_INDEX.md` (the source of truth) before working on the episode; Flow paid-call rules in CLAUDE.md still apply. Related: [[open-decisions]].
