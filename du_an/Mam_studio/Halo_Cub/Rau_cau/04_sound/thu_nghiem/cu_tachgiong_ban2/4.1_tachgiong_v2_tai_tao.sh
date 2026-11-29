#!/bin/sh
# Tai tao giong 4.1 tach giong ban v2 (khoa 2026-11-17). Chay trong thu muc 04_sound bang Git Bash.
# 1) Tron mono; noi them 4800 mau cuoi dao nguoc (khong dem bang so 0, de DeepFilterNet khong cat duoi "Ok."); ghi float 32-bit
ffmpeg -hide_banner -y -i 4.1_voice_rau_cau_f001-395_48k.wav -filter_complex "[0:a]pan=mono|c0=0.5*c0+0.5*c1,asplit=2[a][b];[b]atrim=start_sample=785200,asetpts=N/SR/TB,areverse[r];[a][r]concat=n=2:v=0:a=1" -c:a pcm_f32le _df_in.wav
# 2) DeepFilterNet3 (v0.5.6), bu tre 1440 mau bang -D
rm -rf _df_out; ./cong_cu/deep-filter-0.5.6-x86_64-pc-windows-msvc.exe -D -o _df_out _df_in.wav
# 3) Chia dai 3,5 kHz (Linkwitz-Riley bac 8); o 12 khuc cuu, dai duoi 3,5 kHz lay tu am goc (chuyen muot cosin 20 ms tung mau);
#    cat duoi 80 Hz; ngoai doan thoai ha ve 0 (doc cosin 20 ms); giam 1,5 dB chua dinh; ra stereo 24-bit 790000 mau
ffmpeg -hide_banner -y -i _df_out/_df_in.wav -i 4.1_voice_rau_cau_f001-395_48k.wav -/filter_complex 4.1_tachgiong_v2_filtergraph.txt -map "[o]" -c:a pcm_s24le _tai_tao_tachgiong_v2.wav
cmp _tai_tao_tachgiong_v2.wav 4.1_voice_rau_cau_f001-395_48k_tachgiong_v2.wav && echo "Trung tung byte voi file khoa"
rm -rf _df_in.wav _df_out _tai_tao_tachgiong_v2.wav
