---
name: halo-cub-voice-4-1
description: Halo_Cub series voices (#4_sound 4.1) — 24 VoiceStudio candidate voice ids made 2026-11-28, waiting on the owner's pick; VoiceStudio has no Vietnamese accent control
metadata:
  type: project
---

On 2026-11-27/28 a side session made 2–5 candidate voices per Halo_Cub character with the local VoiceStudio app (backend http://127.0.0.1:3900, OmniVoice design profiles: gender/age/5 pitch levels + seed; the profile id is the voice id). Candidates, pitch and Whisper checks are in the bible doc's "Voice" tab and in `Halo_Cub/00_series/sound/4.1_voice_nhan_vat/ung_vien_tat_ca.json`; the resumable script is `_tools/voice_candidates.py`. Nothing was locked as of 2026-11-28; the owner was asked to choose.

**Why:** a later session must not redo the candidates or assume a voice is locked.

**How to apply:** check the "Voice" tab section 4 for the picked ids before generating any dialogue. VoiceStudio cannot steer Nam/Bắc accent (no Vietnamese dialect token) and ignores timbre words; Whisper hints (Bò "Duma" heard as "Zuma") suggest a northern/standard read, so a southern voice may need a clone from a southern reference, whose source the owner decides. Rejected candidate profiles can be deleted from VoiceStudio only with the owner's OK. Related: [[halo-cub-rau-cau-sync]].
