# EXECUTION BRIEF — EPISODE #07: "Sayang, Aku Kelihatan Gendutan Gak?"

## 0. ATURAN WAJIB EKSEKUTOR (PATUHI 100%)
- **Sumber SOP:** Patuhi `BRIDGE_PROTOCOL.md` & `animasi-stickman-automation/SKILL.md` (`v2.1`).
- **JANGAN ubah skrip inti** di `animasi-stickman-automation/scripts/`.
- **Google Flow Model Video WAJIB:** `Omni 1.2 Flash` (`Video` → `Frames`, `720p`, **`x1`**, durasi `<= 8s` / maks `10s` = `3 kredit/dtk`). **DILARANG** memakai `Veo 3.1 - Lite`.
- **Google Flow Model Gambar WAJIB:** `Nano Banana 2.1` (`Image`, `9:16`, **`x1`**, verifikasi **`0 credits`**).
- **Outfit Konsisten Episode #07 (Adegan Kamar Tidur / Depan Cermin):**
  - **Suami:** Kaos kasual abu-abu polos, celana pendek gelap, rambut hitam agak acak, sarung tangan kartun putih, kaki/lengan garis hitam tipis stickman.
  - **Istri:** Rambut cepol tinggi hitam, daster santai kuning mustard, sarung tangan kartun putih.
- **Target Durasi Final:** **28–32 detik** (`79 kata`, narator tunggal ElevenLabs). Visual zoom-in wajah ungu tetap dieksekusi di `kf_02.png`/`scene_02.mp4` tanpa dideskripsikan di narasi suara.
- **Kunci Durasi Klip Flow:** **JANGAN** menentukan durasi klip Flow sebelum `audio.mp3` selesai dianalisis di Fase B (`analyze_audio.py`).
- **Catatan Keamanan Prompt Flow:** Hindari kata pemicu filter (seperti `psychic`, kekerasan, atau kata sensitif lain); deskripsikan gerakan fisik secara konkret.

---

## FASE A — REVIEW NASKAH & BRIEF
- Jika melihat kelemahan pada naskah (`80 kata`), framing prompt, atau alur komedi, laporkan di `episode-07-kelihatan-gendutan/FEEDBACK.md` (`STATUS: PROPOSAL`). Jika solid, tunggu `audio.mp3` (ElevenLabs dari `naskah.txt`).

---

## FASE B — ANALISIS AUDIO & SUBTITLE (Setelah `audio.mp3` Siap)
1. Jalankan analisis audio:
   ```bash
   python "animasi-stickman-automation/scripts/analyze_audio.py" --audio "episode-07-kelihatan-gendutan/audio.mp3" --script "episode-07-kelihatan-gendutan/naskah.txt" --out-dir "episode-07-kelihatan-gendutan"
   ```
2. Kalibrasi `words.json` → `words_calibrated.json` terhadap ejaan persis `naskah.txt` (pecah token gabungan agar maks 2 kata per cue).
3. Bangun `.srt` & `subtitles.json`:
   ```bash
   python "animasi-stickman-automation/scripts/build_srt.py" --words "episode-07-kelihatan-gendutan/words_calibrated.json" --out-srt "episode-07-kelihatan-gendutan/subs.srt" --out-json "episode-07-kelihatan-gendutan/subtitles.json" --max-words 2
   ```
4. Tentukan exact `scene_frames` 24fps dari titik tengah jeda hening `-40dB` sebelum masuk Fase C.

---

## FASE C — KEYFRAMES (`0 Kredit`) & KLIP VIDEO (`Omni 1.2 Flash` + Motion `0 Kredit`)

### 5 Keyframe (`Nano Banana 2.1`, `9:16`, `x1`, `0 credits`)
> **WAJIB:** Di setiap prompt keyframe (`kf_01`–`kf_05`), **WAJIB attach referensi karakter `Suami` dan `Istri` dari `Characters` (`+` / `Ingredients`)** di Google Flow sebelum klik Generate! Jika wajah/gaya meleset, langsung **Move to trash** dan generate ulang (`0 credits`).
1. **`kf_01.png` (Pertanyaan Horor Depan Cermin):**
   > `Simple hand-drawn 2D stickman cartoon, 9:16 vertical. Stickman wife with black high messy bun wearing mustard-yellow casual home dress standing in front of a bedroom mirror looking sideways expectantly. Behind her on the bed, stickman husband in casual gray t-shirt and dark shorts freezes rigidly with wide shocked eyes. Warm off-white bedroom background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
2. **`kf_02.png` (Zoom-In Wajah Ungu + Thought Bubble Salah Jawab):**
   > `Simple hand-drawn 2D stickman cartoon, 9:16 vertical. Dramatic comedic close-up on the face of casual gray t-shirt stickman husband turning comical dark purple-violet from holding his breath in pure terror, sweating drops flying. Above his head, a comic thought bubble shows two tiny scenes: him shivering outside on a porch mat with buzzing mosquitoes, and his mustard-yellow dress wife glaring furiously with arms crossed. Warm off-white background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
3. **`kf_03.png` (Jawaban Aman & Senyum Manis):**
   > `Simple hand-drawn 2D stickman cartoon, 9:16 vertical. Casual gray t-shirt and dark shorts stickman husband sitting up offering a warm charming sweet smile with both hands clasped politely toward his mustard-yellow dress wife with black high messy bun who listens attentively with raised eyebrows. Warm off-white bedroom background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
4. **`kf_04.png` (Selamat Meski Jantung Deg-Degan):**
   > `Simple hand-drawn 2D stickman cartoon, 9:16 vertical. Stickman wife in mustard-yellow home dress smiling happily and blushing with tiny floating pink hearts around her head. Beside her, casual gray t-shirt husband smiles in huge relief while wiping sweat off his forehead, with a comic pounding red heart icon vibrating over his chest. Warm off-white bedroom background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
5. **`kf_05.png` (CTA Interaktif — Cutaway 0 Kredit):**
   > `Simple hand-drawn 2D stickman cartoon, 9:16 vertical. Casual gray t-shirt and dark shorts stickman husband facing forward with one hand over his pounding chest and the other hand shrugging playfully, while happy mustard-yellow dress wife smiles cheerfully in the background. Warm off-white background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`

### Klip Video (Durasi mengikuti Fase B, tetap <= 8s/klip agar `3 kredit/dtk`)
- **`scene_01.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_01.png`):  
  `Gentle 2D cartoon animation of this exact scene. Wife turns head sideways waiting by mirror, husband freezes stiffer on bed with trembling shoulders. Keep casual gray t-shirt and mustard dress identical, mouths closed, no speech, no text.`
- **`scene_02.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_02.png`):  
  `Dramatic comedic 2D zoom-in animation. Camera slowly zooms toward husband's purple-tinted terrified face as sweat drops drip and the thought bubble gently pulses above his head. Keep exact colors, mouths closed, no text.`
- **`scene_03.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_03.png`):  
  `Gentle 2D cartoon animation. Husband nods warmly with sweet charming smile gesturing politely, wife tilts head pleasantly listening. Keep outfits identical, mouths closed, no text.`
- **`scene_04.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_04.png`):  
  `Comedic 2D cartoon animation. Wife beams happily with floating hearts, husband wipes forehead sweat in relief while red heart icon pulses rapidly on his chest. Keep outfits identical, mouths closed, no text.`
- **`scene_05.mp4`** (`0 Kredit` via FFmpeg `build_motion_clip.py` — `zoom_in` halus dari `kf_05.png` sepanjang sisa durasi CTA).

---

## FASE D — RENDER VIDEO, THUMBNAIL `DRAMA PASUTRI #07`, & PACKING QC
- **Highlight Subtitle Kuning:** `horor,gendutan,salah,tidur,luar,cantik,sehat,bahagia,selamat,deg-degan,jujur,like,aman,komentar`
- Render video clean & final (`-16 LUFS`) via `scripts/build_videos.py` (`--prefix gendutan`).
- Ekstrak frame awal tajam (`kf_02.png` wajah ungu atau `kf_01.png`) dan render thumbnail (`<= 18` char di baris 2 agar tidak terpotong):
  ```bash
  python "animasi-stickman-automation/scripts/build_thumbnail.py" --image "<sharp_frame.png>" --badge "DRAMA PASUTRI #07" --line1 "AKU GENDUTAN GAK?" --line2-prefix "MUKA AUTO" --line2-highlight "UNGU!" --out "episode-07-kelihatan-gendutan/thumbnail_gendutan_07_9x16.png"
  ```
- Buat **2 gambar QC** (`qc/clips_grid.png` dan `qc/final_sub_strip.png`) + commit & push `FEEDBACK.md` (`STATUS: DONE_READY_FOR_QC`) untuk Final QC Antigravity di `DECISION.md` sebelum upload!

---

## FASE E — SEO METADATA (Untuk Upload Setelah `APPROVED_FOR_UPLOAD`)
- **Title YouTube (`71` char):** `Ditanya Istri "Aku Kelihatan Gendutan Gak?" Muka Auto Panik! 😱😂 #shorts`
- **Description:**
  ```text
  Pertanyaan paling horor dari istri: "Sayang, aku kelihatan gendutan gak?" Salah jawab dikit auto tidur di luar! 😭😂

  Para suami kalo ditanya begini, kalian pilih mana:
  👍 Tim Jujur -> Tekan Like
  💬 Tim Cari Aman -> Tulis di komentar! 👇

  #shorts #animasiindonesia #kartunlucu #komedirumahtangga #stickman #pasutrilucu
  ```
- **Category:** `Comedy` | **Audience:** `No, it's not made for kids`
- **Tags:** `animasi stickman, animasi lucu, kartun lucu indonesia, cerita lucu suami istri, komedi rumah tangga, drama pasutri lucu, aku gendutan gak, pertanyaan horor istri, stickman indonesia, animasi pendek lucu, shorts lucu, shorts ngakak, komedi pendek, sketsa lucu, shorts animasi, stickman lucu, animasi komedi`
- **Pinned Comment (setelah Public):**
  `Para suami kalo ditanya "Sayang aku gendutan gak?", tim jujur tekan Like 👍 atau tim cari aman tulis di komentar biar selamat! 👇😂`


---

## HASIL FASE B TERKALIBRASI (SUDAH DIKERJAKAN ANTIGRAVITY — EMBER LANGSUNG MASUK FASE C & D!)
- **Durasi Audio Aktual:** `31.843s` (`764 frames @ 24fps`)
- **Subtitle Siap Pakai:** `episode-07-kelihatan-gendutan/subs.srt` & `subtitles.json` (`44 cues`, maks 2 kata, sudah dikalibrasi 79 kata)
- **Scene Frames Exact (`24fps`):** **`122,189,187,109,157`** (total `764 frames`)
  - `scene_01.mp4`: `0.000s -> 5.087s` (`122 frames`, set Flow `5s`–`6s`)
  - `scene_02.mp4`: `5.087s -> 12.946s` (`189 frames`, set Flow **`8s`**)
  - `scene_03.mp4`: `12.946s -> 20.752s` (`187 frames`, set Flow **`8s`**)
  - `scene_04.mp4`: `20.752s -> 25.308s` (`109 frames`, set Flow **`5s`**)
  - `scene_05.mp4`: `25.308s -> 31.843s` (`157 frames`, `build_motion_clip.py` `duration 6.6` `0 kredit`)
- **Instruksi Eksekusi:** Ember **TIDAK perlu menjalankan `analyze_audio.py` / `faster-whisper`**. Cukup ambil `audio.mp3` yang diunggah di chat `muse.ai`, generate 5 keyframe + 4 klip `Omni 1.2 Flash` (`78 kredit`) + 1 motion clip, lalu render `build_videos.py` (`--prefix gendutan --scene-frames "122,189,187,109,157"`) + `build_thumbnail.py` + `qc/clips_grid.png` + `qc/final_sub_strip.png`, dan push `FEEDBACK.md`!
