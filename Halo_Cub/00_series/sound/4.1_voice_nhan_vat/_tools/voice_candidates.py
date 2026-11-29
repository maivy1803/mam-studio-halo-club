"""Halo_Cub #4_sound 4.1: design candidate voices for the 7 characters with VoiceStudio (local, free).

Phase "screen": for each character, render the shared identity line with several seeds, using the same settings
VoiceStudio uses for a design profile's identity sample. Measure median pitch and check the words with local Whisper.
Phase "make": keep the seeds whose pitch sits in the character's band (3 per character; Meo also gets 1 male),
save each as a VoiceStudio design profile (its id is the voice id), read the character's test line through it,
then adjust tempo (pitch kept) and loudness for listening.

Run with a Python that has praat-parselmouth:
  ~/Projects/thomhouse-academy-daily/.venv-voice/bin/python voice_candidates.py [screen|make|all]
VoiceStudio must be running (backend http://127.0.0.1:3900). Re-running skips work already on disk.
Spec source: Claude Docs bible "Halo_Cub - Bible nhan vat", section 4 (voice table), 2026-11-27.
"""
import json
import os
import re
import subprocess
import sys
import time
import unicodedata

import numpy as np
import parselmouth

API = os.environ.get("VOICESTUDIO_API", "http://127.0.0.1:3900")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../4.1_voice_nhan_vat
CAL = "Nhà trọ Halo nằm trong một con hẻm nhỏ ở Sài Gòn, có bếp chung, bàn ăn dài và dây phơi ngoài sân."
SEEDS = [7, 19, 42, 88, 123, 256]
CER_OK = 0.12  # identity line; short test lines are judged more loosely

# attrs = (Gender, Age, Pitch) in VoiceStudio's design vocabulary; band = median pitch (Hz) wanted on the identity line.
# tempo = ffmpeg atempo applied to the test line (pitch kept), from the bible's speed column.
CHARS = [
    dict(key="heo_den_trang", name="Heo Ba Chỉ", line="Hả? Ăn trước tính sau.", tempo=0.85,
         pools=[dict(tag="m", attrs=[("male", "young adult", "very low pitch")], seeds=SEEDS, keep=3, band=(70, 118))]),
    dict(key="bo", name="Bò Bía", line="Duma… Biết làm rau câu luôn.", tempo=0.92,
         pools=[dict(tag="m", attrs=[("male", "young adult", "low pitch")], seeds=SEEDS, keep=3, band=(95, 150))]),
    dict(key="ga", name="Gà Kho", line="Nội quy điều 7! Mười giờ đóng cổng!", spoken="Nội quy điều bảy! Mười giờ đóng cổng!",
         tempo=1.12,
         pools=[dict(tag="m", attrs=[("male", "elderly", "low pitch"), ("male", "elderly", "moderate pitch")],
                     seeds=SEEDS[:4], keep=3, band=(150, 175))]),
    dict(key="meo", name="Mèo Mướp", line="Ờ. Rồi sao?", tempo=0.9,
         pools=[dict(tag="f", attrs=[("female", "young adult", "low pitch")], seeds=SEEDS, keep=3, band=(150, 230)),
                dict(tag="m", attrs=[("male", "young adult", "low pitch")], seeds=[301, 405, 517], keep=1, band=(130, 170))]),
    dict(key="cho", name="Chó Xúc Xích", line="Lỡ có chuyện gì thì sao?", tempo=1.08,
         pools=[dict(tag="m", attrs=[("male", "young adult", "moderate pitch")], seeds=SEEDS, keep=3, band=(172, 200))]),
    dict(key="heo_hong", name="Heo Quay", line="Hello cả nhà iu! Hôm nay tui review rau câu nha!", tempo=1.08,
         pools=[dict(tag="f", attrs=[("female", "young adult", "high pitch")], seeds=SEEDS, keep=3, band=(220, 340))]),
    dict(key="vit", name="Vịt Lộn", line="Khi dễ tao mạy.", tempo=1.0, shift_st=5,
         pools=[dict(tag="m", attrs=[("male", "teenager", "very high pitch")], seeds=SEEDS, keep=3, band=(250, 500))]),
]


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def curl(args, out=None, timeout=900):
    cmd = ["curl", "-s", "-S", "-m", str(timeout), "--fail-with-body"]
    if out:
        cmd += ["-o", out]
    r = subprocess.run(cmd + args, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"curl {args[-1]} -> {r.returncode}: {(r.stdout or b'')[:300]!r} {(r.stderr or b'')[:300]!r}")
    return r.stdout


def form(fields):
    out = []
    for k, v in fields.items():
        out += ["--form-string", f"{k}={v}"]
    return out


def instruct_of(attrs):
    return ", ".join(attrs)


def vd_states(attrs):
    return json.dumps({"Gender": attrs[0], "Age": attrs[1], "Pitch": attrs[2]})


def generate(path, text, *, instruct=None, profile_id=None, seed=None, num_step=32, effect="raw", design_like=False):
    f = {"text": text, "language": "vi", "num_step": num_step, "effect_preset": effect}
    if instruct:
        f["instruct"] = instruct
    if profile_id:
        f["profile_id"] = profile_id
    if seed is not None:
        f["seed"] = seed
    if design_like:  # same knobs as VoiceStudio's identity-sample render
        f.update({"guidance_scale": "2.0", "denoise": "true", "postprocess_output": "true", "effect_preset": "broadcast"})
    curl(form(f) + [f"{API}/generate"], out=path)


def hear(path):
    out = curl(["-F", f"file=@{path}"] + form({"model": "whisper-1", "language": "vi", "response_format": "json"})
               + [f"{API}/v1/audio/transcriptions"])
    return json.loads(out).get("text", "").strip()


def norm(s):
    s = unicodedata.normalize("NFC", s).lower()
    return re.sub(r"[^\w]", "", s)


def cer(ref, hyp):
    a, b = norm(ref), norm(hyp)
    if not a:
        return 0.0
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (a[i - 1] != b[j - 1]))
            prev, d[j] = d[j], cur
    return round(d[len(b)] / len(a), 3)


def pitch(path):
    snd = parselmouth.Sound(path)
    v = snd.to_pitch(time_step=0.01, pitch_floor=60, pitch_ceiling=700).selected_array["frequency"]
    v = v[v > 0]
    if len(v) < 10:
        return None
    st = 12 * np.log2(v / np.median(v))
    return {"median_hz": round(float(np.median(v)), 1),
            "range_st": round(float(np.percentile(st, 95) - np.percentile(st, 5)), 1),
            "dur_s": round(snd.duration, 2)}


def load(p, default):
    return json.load(open(p)) if os.path.exists(p) else default


def save(p, obj):
    tmp = p + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)
    os.replace(tmp, p)


def screen(c):
    d = os.path.join(ROOT, c["key"], "sang_loc")
    os.makedirs(d, exist_ok=True)
    jp = os.path.join(d, "sang_loc.json")
    rows = load(jp, [])
    done = {(r["pool"], r["instruct"], r["seed"]) for r in rows}
    for pool in c["pools"]:
        for attrs in pool["attrs"]:
            ins = instruct_of(attrs)
            for seed in pool["seeds"]:
                if (pool["tag"], ins, seed) in done:
                    continue
                pslug = attrs[2].replace(" pitch", "").replace(" ", "")
                wav = os.path.join(d, f"{pool['tag']}_{pslug}_seed{seed}.wav")
                t0 = time.time()
                generate(wav, CAL, instruct=ins, seed=seed, design_like=True)
                heard = hear(wav)
                row = {"pool": pool["tag"], "instruct": ins, "attrs": list(attrs), "seed": seed,
                       "file": os.path.relpath(wav, ROOT), "pitch": pitch(wav), "heard": heard, "cer": cer(CAL, heard),
                       "secs": round(time.time() - t0, 1)}
                rows.append(row)
                save(jp, rows)
                log(c["key"], pool["tag"], ins, "seed", seed, row["pitch"], "cer", row["cer"], f"{row['secs']}s")
    return rows


def pick(pool, rows):
    lo, hi = pool["band"]
    center = (lo * hi) ** 0.5
    cand = [r for r in rows if r["pool"] == pool["tag"] and r["pitch"]]

    def key(r):
        hz = r["pitch"]["median_hz"]
        inband = lo <= hz <= hi
        ok = r["cer"] <= CER_OK and r["pitch"]["range_st"] < 25
        return (not ok, not inband, abs(12 * np.log2(hz / center)))

    return sorted(cand, key=key)[: pool["keep"]]


def make(c):
    d = os.path.join(ROOT, c["key"])
    jp = os.path.join(d, "ung_vien.json")
    rows = load(os.path.join(d, "sang_loc", "sang_loc.json"), [])
    state = load(jp, {"character": c["name"], "key": c["key"], "test_line": c["line"], "identity_line": CAL,
                      "tempo": c["tempo"], "candidates": []})
    have = {(x["instruct"], x["seed"]): x for x in state["candidates"]}
    picks = [(pool, r) for pool in c["pools"] for r in pick(pool, rows)]
    for pool, r in picks:
        cand = have.get((r["instruct"], r["seed"]))
        if cand and cand.get("files") and os.path.exists(os.path.join(ROOT, cand["files"]["listen"])):
            continue
        if cand is None:  # new pick: next free letter, new VoiceStudio profile
            used = {x["letter"] for x in state["candidates"]}
            letter = next(L for L in "ABCDEFG" if L not in used)
            name = f"Halo_Cub - {c['key']} - {letter} - seed {r['seed']}"
            prof = json.loads(curl(form({"name": name, "kind": "design", "vd_states": vd_states(r["attrs"]),
                                         "instruct": r["instruct"], "language": "vi", "seed": r["seed"], "ref_text": CAL})
                                   + [f"{API}/profiles"]))
            cand = {"letter": letter, "voice_id": prof["id"], "voicestudio_name": name, "pool": pool["tag"],
                    "instruct": r["instruct"], "attrs": r["attrs"], "seed": r["seed"], "model_id": "k2-fsa/OmniVoice",
                    "language": "vi", "screen_pitch": r["pitch"], "screen_cer": r["cer"], "band_hz": pool["band"]}
            state["candidates"].append(cand)
            save(jp, state)  # the profile exists now; never create it twice
        letter, vid = cand["letter"], cand["voice_id"]
        base = os.path.join(d, f"{c['key']}_{letter}_{vid}")
        curl([f"{API}/profiles/{vid}/audio"], out=base + ".mau.wav")
        spoken = c.get("spoken", c["line"])
        best = None
        for steps in (32, 48, 24):  # same seed keeps the voice; another step count gives another take
            raw = f"{base}.raw{'' if steps == 32 else steps}.wav"
            generate(raw, spoken, profile_id=vid, seed=r["seed"], num_step=steps)
            heard = hear(raw)
            take = {"num_step": steps, "raw": raw, "heard": heard, "cer": cer(spoken, heard)}
            if best is None or take["cer"] < best["cer"]:
                best = take
            if take["cer"] <= 0.2:
                break
        if best["raw"] != base + ".raw.wav":
            os.replace(best["raw"], base + ".raw.wav")
        for extra in (base + ".raw48.wav", base + ".raw24.wav"):
            if os.path.exists(extra):
                os.remove(extra)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base + ".raw.wav", "-af",
                        f"{'atempo=%s,' % c['tempo'] if c['tempo'] != 1 else ''}loudnorm=I=-20:TP=-2:LRA=11",
                        "-ar", "44100", "-c:a", "pcm_s16le", base + ".wav"], check=True)
        files = {"listen": os.path.relpath(base + ".wav", ROOT), "raw": os.path.relpath(base + ".raw.wav", ROOT),
                 "identity_sample": os.path.relpath(base + ".mau.wav", ROOT)}
        st = c.get("shift_st")
        if st:  # cartoon variant: pitch and formants raised together (asetrate), length restored by atempo
            ratio = 2 ** (st / 12)
            sr = int(parselmouth.Sound(base + ".raw.wav").sampling_frequency)
            shifted = f"{base}.cao{st}.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base + ".raw.wav", "-af",
                            f"asetrate={round(sr * ratio)},aresample={sr},atempo={c['tempo'] / ratio:.4f},"
                            "loudnorm=I=-20:TP=-2:LRA=11", "-ar", "44100", "-c:a", "pcm_s16le", shifted], check=True)
            files["listen_shifted"] = os.path.relpath(shifted, ROOT)
            cand["pitch_shift_st"] = st
            cand["pitch_shifted"] = pitch(shifted)
        cand.update({"files": files,
                     "spoken_text": spoken, "num_step": best["num_step"], "speed": 1.0, "effect_preset": "raw",
                     "tempo": c["tempo"], "loudness_lufs": -20, "heard": best["heard"], "cer": best["cer"],
                     "pitch_test_line": pitch(base + ".raw.wav"), "pitch_identity": pitch(base + ".mau.wav")})
        save(jp, state)
        save(base + ".json", dict(cand, character=c["name"], test_line=c["line"]))
        log(c["key"], letter, vid, "seed", r["seed"], cand["pitch_test_line"], "heard:", best["heard"], "cer", best["cer"])
    return state


def main():
    phase = sys.argv[1] if len(sys.argv) > 1 else "all"
    only = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
    chars = [c for c in CHARS if not only or c["key"] in only]
    if phase in ("screen", "all"):
        for c in chars:
            screen(c)
    if phase in ("make", "all"):
        summary = load(os.path.join(ROOT, "ung_vien_tat_ca.json"), {})
        for c in chars:
            summary[c["key"]] = make(c)
            save(os.path.join(ROOT, "ung_vien_tat_ca.json"), summary)
    log("done", phase)


if __name__ == "__main__":
    main()
