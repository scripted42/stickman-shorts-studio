# Animasi Stickman Automation (9:16 Hybrid Workflow v3.0)

Paket **Agent Skill** dan skrip otomatisasi lengkap untuk memproduksi video pendek vertikal (`9:16`) bergaya animasi *stickman* untuk **YouTube Shorts, TikTok, dan Instagram Reels** dari konsep hingga publikasi terjadwal dan interaksi komentar kreator.

Mengusung arsitektur **Hybrid Fleksibel dengan 3 Pilihan Mesin (Engine Modes)**:
- **Mode v3.0 (Rekomendasi Utama — 0 Kredit):** Menggunakan **Wan 2.2** (Hugging Face ZeroGPU) untuk animasi interaksi karakter yang luwes dan ekspresif tanpa audio bawaan yang bising, dikombinasikan dengan keyframe Google Flow `0` kredit.
- **Mode v2.0 (Alternatif Cloud Berbayar Kredit):** Menggunakan direct video generation di **Google Flow** (`Omni 1.2 Flash`, ~65–120 kredit/eps) bila kuota kredit Flow melimpah.
- **Mode v1.0 (Alternatif Offline CPU 0-GPU):** Menggunakan efek kamera gerak dinamis `zoom-in` / `pan` via skrip lokal **FFmpeg** (`build_motion_clip.py`) langsung dari gambar keyframe tanpa koneksi GPU.
- **Audio & Subtitle:** Voiceover jernih ElevenLabs Bahasa Indonesia, audio mixing presisi SFX milidetik + ducking otomatis BGM (`-41,5 LUFS`), serta subtitle dinamis TikTok (maksimal 2 kata per tampilan).
- **Distribusi & SEO:** Generator thumbnail `9:16` (`1080x1920`), penjadwalan jam ramai Indonesia (`11:00` / `18:30 WIB`), verifikasi checks, dan SOP interaksi *Pinned Comment* pasca-tayang menuju monetisasi YPP.

---

## Struktur Folder

```text
animasi-stickman-automation/
├── SKILL.md                         # Instruksi resmi Agent Skill (Antigravity / AI Agent v3.0)
├── README.md                        # Dokumentasi proyek untuk GitHub
├── requirements.txt                 # Dependensi Python (faster-whisper, Pillow)
├── .gitignore
├── scripts/
│   ├── analyze_audio.py             # Analisis durasi, jeda -40dB, & word timestamps
│   ├── build_srt.py                 # Generator .srt maksimal 2 kata per tampilan
│   ├── build_motion_clip.py         # Opsional: ubah gambar 0-kredit jadi klip gerak 720x1280 24fps
│   ├── build_videos.py              # Perakitan FFmpeg + leveling FX + ducking + burn-in ASS
│   └── build_thumbnail.py           # Generator thumbnail 9:16 (1080x1920)
├── references/
│   ├── wan2-2-huggingface-guide.md  # Panduan mesin Wan 2.2 ZeroGPU (0 Kredit, prompt & parameter)
│   ├── google-flow-guide.md         # Pengaturan model, kredit, Characters, Frames, & mode hemat
│   └── youtube-shorts-seo.md        # SOP upload, jadwal WIB, Pinned Comment, & syarat YPP
└── examples/
    └── episode-01-handuk-basah.md   # Dokumentasi studi kasus & metrik awal Episode #01
```

---

## Instalasi

### 1. Prasyarat Sistem
- **Python 3.10+**
- **FFmpeg & FFprobe** (pastikan sudah masuk `PATH` dan mendukung `libx264` serta `libass`).
  - Windows (winget): `winget install Gyan.FFmpeg`
- Install dependensi Python:
  ```bash
  pip install -r requirements.txt
  ```

### 2. Memasang Sebagai Skill di Antigravity
Salin folder `animasi-stickman-automation` ke salah satu lokasi berikut:
- **Global (aktif di semua proyek):**
  - Windows: `C:\Users\<USER>\.gemini\config\skills\animasi-stickman-automation\`
  - macOS/Linux: `~/.gemini/config/skills/animasi-stickman-automation/`
- **Per-Workspace (khusus 1 repo):**
  - `<project-root>/.agents/skills/animasi-stickman-automation/`

---

## Pemakaian Skrip Secara Mandiri (CLI)

1. **Analisis Audio ElevenLabs:**
   ```bash
   python scripts/analyze_audio.py --audio "audio.mp3" --script "naskah.txt" --out-dir "./build"
   ```
2. **Generate Subtitle Maks 2 Kata (`.srt` & `subtitles.json`):**
   ```bash
   python scripts/build_srt.py --words "./build/words.json" --out-srt "output.srt" --out-json "./build/subtitles.json" --max-words 2
   ```
3. **(Opsional Hemat Kredit) Buat Klip Gerak `0 Kredit` dari Keyframe:**
   ```bash
   python scripts/build_motion_clip.py --image "keyframe.png" --duration 3.5 --effect zoom_in --out "./clips/scene_07.mp4"
   ```
4. **Gabung Klip Flow + FX Terlevel + Voiceover + Burn-in Subtitle:**
   ```bash
   python scripts/build_videos.py --clips-dir "./clips" --audio "audio.mp3" --subtitles-json "./build/subtitles.json" --scene-frames "74,95,163,142,157,182,80" --out-dir "./output" --prefix "episode_01"
   ```
5. **Buat Thumbnail `9:16` (`1080x1920`):**
   ```bash
   python scripts/build_thumbnail.py --image "frame_tajam.png" --badge "DRAMA PASUTRI #05" --line1 "ISTRI MARAH" --line2-prefix "KARENA" --line2-highlight "HANDUK" --out "./output/thumbnail_9x16.png"
   ```

---

## Ringkasan Alur Produksi & Monetisasi

1. **Naskah Variatif & Sarkas** → Ubah lokasi/solusi tiap episode, pakai CTA pemancing kubu/komentar, dan variasikan kalimat *hook* pembuka setelah 3 episode awal agar lolos kebijakan *Inauthentic Content* YouTube.
2. **Google Flow Keyframes (`0 kredit`)** → Referensi karakter konsisten (`Characters`) + 1 keyframe `9:16` per scene (`Nano Banana 2.1`).
3. **Audio ElevenLabs** → Generate 1 file audio utuh lalu kalibrasi `words.json` sebelum `build_srt.py`.
4. **Google Flow Clips (`~65–120 kredit`)** → Hindari klip `> 10s` (karena tarif `11s+` naik 2× lipat); padukan klip `Frames` (`Omni 1.2 Flash`, `x1`) dengan `build_motion_clip.py` bila ingin menghemat kredit.
5. **Render Lokal & Thumbnail** → Gunakan `build_videos.py` + ambil frame tajam (`t=0.05s`) untuk `build_thumbnail.py`.
6. **Upload, Jadwal WIB, & Pinned Comment** → Jadwalkan ke jam aktif (`11:00` / `18:30 WIB`), lalu pasang **Pinned Comment** + balas komentar penonton setelah video tayang `Public`.
