#!/bin/sh
# Tai tao giong 4.1 tach giong (khoa 2026-11-17). Chay trong thu muc 04_sound bang Git Bash.
# 1) Tron mono, them 4800 mau lang o cuoi, ghi float 32-bit (deep-filter khong doc duoc WAV 24-bit)
ffmpeg -hide_banner -y -i 4.1_voice_rau_cau_f001-395_48k.wav -af "pan=mono|c0=0.5*c0+0.5*c1,apad=pad_len=4800" -c:a pcm_f32le _df_in.wav
# 2) DeepFilterNet3 (v0.5.6), bu tre 1440 mau bang -D
rm -rf _df_out; ./cong_cu/deep-filter-0.5.6-x86_64-pc-windows-msvc.exe -D -o _df_out _df_in.wav
# 3) Cuu cac khuc giong bi DF nuot (am goc loc 120-3800 Hz), cat lang ngoai doan thoai, ra stereo 24-bit 790000 mau
ffmpeg -hide_banner -y -i _df_out/_df_in.wav -i 4.1_voice_rau_cau_f001-395_48k.wav -/filter_complex 4.1_tachgiong_filtergraph.txt -map "[o]" -c:a pcm_s24le _tai_tao_tachgiong.wav
cmp _tai_tao_tachgiong.wav 4.1_voice_rau_cau_f001-395_48k_tachgiong.wav && echo "Trung tung byte voi file khoa"
rm -rf _df_in.wav _df_out
