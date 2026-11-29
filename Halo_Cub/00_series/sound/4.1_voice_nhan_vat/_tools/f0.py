"""Median pitch (Hz) and pitch range (semitones, p5-p95) of one or more WAV files.
Run with a Python that has praat-parselmouth, e.g. ~/Projects/thomhouse-academy-daily/.venv-voice/bin/python f0.py a.wav b.wav"""
import sys, json, numpy as np, parselmouth
out = {}
for f in sys.argv[1:]:
    snd = parselmouth.Sound(f)
    p = snd.to_pitch(time_step=0.01, pitch_floor=60, pitch_ceiling=700)
    v = p.selected_array["frequency"]; v = v[v > 0]
    if len(v) == 0:
        out[f] = None; continue
    st = 12 * np.log2(v / np.median(v))
    out[f] = {"median_hz": round(float(np.median(v)), 1), "range_st": round(float(np.percentile(st, 95) - np.percentile(st, 5)), 1), "dur_s": round(snd.duration, 2)}
print(json.dumps(out, ensure_ascii=False, indent=1))
