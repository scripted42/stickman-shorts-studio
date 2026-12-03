# Template `EXECUTION_BRIEF.md` (Mode Estafet: Initiator/QC + Eksekutor 30B)

Gunakan format ini setiap kali Initiator (Gemini) menyerahkan produksi episode baru ke Eksekutor (Muse AI 30B) agar eksekusi berjalan lurus tanpa melenceng dan hemat token.

```markdown
# EXECUTION BRIEF — EPISODE #<NN>: "<JUDUL SINGKAT>"

## 0. ATURAN WAJIB EKSEKUTOR (PATUHI 100%)
- **JANGAN ubah skrip inti** di `F:\Konten Youtube\AI VIDEO\3\animasi-stickman-automation\scripts\`.
- **Google Flow Model Video WAJIB:** `Omni 1.2 Flash` (`Video` -> `Frames`, `720p`, **`x1`**, durasi **`<= 10s`** / ideal `5s–8s` = `3 kredit/dtk`). **DILARANG** memakai `Veo 3.1 - Lite` maupun durasi `11s+`.
- **Google Flow Model Gambar WAJIB:** `Nano Banana 2.1` (`Image`, `9:16`, **`x1`**, verifikasi **`0 credits`**).
- **Target Durasi Final:** **28–36 detik** (total audio & video).

---

## 1. NASKAH & AUDIO ELEVENLABS
- File naskah tersimpan di: `<project_dir>/naskah.txt`
- Tunggu file voiceover dari pengguna di: `<project_dir>/audio.mp3`
- Jalankan analisis audio:
  ```bash
  python "F:\Konten Youtube\AI VIDEO\3\animasi-stickman-automation\scripts\analyze_audio.py" --audio "<project_dir>/audio.mp3" --script "<project_dir>/naskah.txt" --out-dir "<project_dir>"
  ```
- Kalibrasi `words.json` -> `words_calibrated.json` (cocokkan ejaan persis terhadap `naskah.txt`, pecah kata gabungan agar maks 2 kata per cue), lalu bangun `.srt` & `subtitles.json`:
  ```bash
  python "F:\Konten Youtube\AI VIDEO\3\animasi-stickman-automation\scripts\build_srt.py" --words "<project_dir>/words_calibrated.json" --out-srt "<project_dir>/subs.srt" --out-json "<project_dir>/subtitles.json" --max-words 2
  ```

---

## 2. DAFTAR KEYFRAME (Google Flow Image: `Nano Banana 2.1`, `9:16`, `x1`, `0 credits`)
**WAJIB attach karakter `Suami` dan `Istri` dari `Characters` (`+` / `Ingredients`)** di setiap prompt keyframe sebelum Generate agar wajah & gaya garis identik 100%, serta cantumkan warna pakaian eksplisit. Simpan ke `<project_dir>/keyframes/kf_01.png` ...

1. **Scene 01 (`kf_01.png`):** `<prompt keyframe 1>`
2. **Scene 02 (`kf_02.png`):** `<prompt keyframe 2>`
...

---

## 3. DAFTAR KLIP VIDEO (`Omni 1.2 Flash` + Cutaway `0 Kredit`)
Simpan ke `<project_dir>/clips/scene_01.mp4` ... `scene_NN.mp4`:
- **Scene 01 (`Omni 1.2 Flash`, `720p`, `x1`, `<= 8s`):** Start Frame `kf_01.png` — Prompt: `<prompt gerak 1>`
- **Scene 02 (`Omni 1.2 Flash`, `720p`, `x1`, `<= 8s`):** Start Frame `kf_02.png` — Prompt: `<prompt gerak 2>`
- *(Adegan transisi/cutaway opsional `0 kredit`:)*
  ```bash
  python "F:\Konten Youtube\AI VIDEO\3\animasi-stickman-automation\scripts\build_motion_clip.py" --image "<project_dir>/keyframes/kf_XX.png" --duration <sec> --effect zoom_in --out "<project_dir>/clips/scene_XX.mp4"
  ```

---

## 4. RENDER VIDEO FINAL & THUMBNAIL `9:16`
- **Highlight Subtitle Kuning:** `<kata1,kata2,kata3,...>`
- Render video clean & final (`-16 LUFS`):
  ```bash
  python "F:\Konten Youtube\AI VIDEO\3\animasi-stickman-automation\scripts\build_videos.py" --clips-dir "<project_dir>/clips" --audio "<project_dir>/audio.mp3" --subtitles-json "<project_dir>/subtitles.json" --scene-frames "<f1,f2,...>" --out-dir "<project_dir>" --prefix "<prefix>" --highlights "<kata1,kata2,...>"
  ```
- Ekstrak frame awal yang tajam (`-ss 0.05`) dan render thumbnail **`DRAMA PASUTRI #<NN>`**:
  ```bash
  python "F:\Konten Youtube\AI VIDEO\3\animasi-stickman-automation\scripts\build_thumbnail.py" --image "<sharp_frame.png>" --badge "DRAMA PASUTRI #<NN>" --line1 "<BARIS 1>" --line2-prefix "<AWALAN BARIS 2>" --line2-highlight "<HIGHLIGHT KUNING>" --out "<project_dir>/thumbnail_9x16.png"
  ```

---

## 5. PACKING OUTPUT UNTUK FINAL QC OLEH GEMINI
Buat tepat 2 gambar QC di `<project_dir>/qc/` agar Initiator bisa menginspeksi cepat:
1. `<project_dir>/qc/clips_grid.png` (contact sheet 1 frame per scene).
2. `<project_dir>/qc/final_sub_strip.png` (4 sample frame dari `<prefix>_final_9x16.mp4` dengan subtitle terpasang).
Laporkan juga: durasi total (`ffprobe`), `Final audio LUFS`, serta jalur `<project_dir>/thumbnail_9x16.png`. **STOP dan tunggu ACC QC sebelum upload/publish.**

---

## 6. SEO METADATA & JADWAL UPLOAD (Setelah ACC QC)
- **Title (`< 75` char, non-klise):** `<judul>`
- **Description:** `<deskripsi + 1-2 CTA + hashtag>`
- **Category:** `Comedy` | **Audience:** `No, it's not made for kids`
- **Tags (`<= 500` char):** `<18-20 tags>`
- **Jadwal Tayang:** `<Tanggal, 18:30 WIB>`
- **Pinned Comment (setelah Public):** `<komentar pilihan 1 vs 2>`
```
