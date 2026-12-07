# EXECUTION BRIEF — EPISODE #10: "Suami Ngaku Harga Konsol Cuma 200 Ribu"

## 0. ATURAN WAJIB EKSEKUTOR (PATUHI 100%)
- **Sumber SOP:** Patuhi `BRIDGE_PROTOCOL.md` & `animasi-stickman-automation/SKILL.md` (termasuk pembaruan formula viral: struktur 6-langkah + *seamless loop*, judul *curiosity gap*, thumbnail `.jpg` + `.png`, dan upload `subs.srt`).
- **JANGAN ubah skrip inti** di `animasi-stickman-automation/scripts/`.
- **Google Flow Model Video WAJIB:** `Omni 1.2 Flash` (`Video` → `Frames`, `720p`, **`x1`**, durasi `<= 8s` / maks `10s` = `3 kredit/dtk`). **DILARANG** memakai `Veo 3.1 - Lite`.
- **Google Flow Model Gambar WAJIB:** `Nano Banana 2.1` (`Image`, `9:16`, **`x1`**, verifikasi **`0 credits`**).
- **DESAIN KARAKTER EPISODE #10 (WAJIB PECAH JADI 2 KARAKTER TERPISAH DARI `ref_pasutri_canonical.jpg`):**
  - **Suami (`Suami Ep10` — TIDAK poker face!):** Desain bapak-bapak simple sedikit buncit memakai kaos kasual abu-abu polos dan celana pendek gelap, kepala bulat simple, rambut pendek hitam sedikit acak, **ekspresi DINAMIS ekspresif (BUKAN mata datar poker face!)** — senyum bangga/puas di awal, lalu kaget pucat mematung panik di akhir. Wajib tepat **2 lengan garis hitam tipis stickman**.
  - **Istri (`Istri Ep10`):** Desain istri simple dengan rambut cepol/cemol hitam tinggi dan daster santai kuning mustard yang sama seperti `ref_pasutri_canonical.jpg` (tanpa kacamata di kepala). Wajib tepat **2 lengan garis hitam tipis stickman**.
- **Durasi Audio Aktual (`audio.mp3`):** **`27.72 detik`** (`44100 Hz`, mono, narator tunggal ElevenLabs, berakhir menggantung *"barang yang katanya..."* untuk *seamless loop* ke *"Cuma dua ratus ribu!"*).
- **Kunci Durasi Klip Flow:** **JANGAN** menentukan durasi klip Flow sebelum `audio.mp3` selesai dianalisis di Fase B (`analyze_audio.py`).

---

## FASE A — REVIEW NASKAH & BRIEF
- `audio.mp3` & `naskah.txt` sudah tersedia dan terkunci di folder `episode-10-konsol-200-ribu/`. Langsung lanjut ke Fase B!

---

## FASE B — ANALISIS AUDIO & SUBTITLE
1. Jalankan analisis audio:
   ```bash
   python "animasi-stickman-automation/scripts/analyze_audio.py" --audio "episode-10-konsol-200-ribu/audio.mp3" --script "episode-10-konsol-200-ribu/naskah.txt" --out-dir "episode-10-konsol-200-ribu"
   ```
2. Kalibrasi `words.json` → `words_calibrated.json` terhadap ejaan persis `naskah.txt` (pecah token gabungan agar maks 2 kata per cue).
3. Bangun `.srt` & `subtitles.json`:
   ```bash
   python "animasi-stickman-automation/scripts/build_srt.py" --words "episode-10-konsol-200-ribu/words_calibrated.json" --out-srt "episode-10-konsol-200-ribu/subs.srt" --out-json "episode-10-konsol-200-ribu/subtitles.json" --max-words 2
   ```
4. Tentukan exact `scene_frames` 24fps dari titik tengah jeda hening `-40dB` untuk 5 shot sebelum masuk Fase C.

---

## FASE C — 2 KARAKTER TERPISAH, KEYFRAMES (`0 Kredit`), & KLIP VIDEO (`Omni 1.2 Flash`)

### Persiapan WAJIB: Pecah Jadi 2 Karakter Terpisah (`0 Kredit`)
1. Upload `episode-10-konsol-200-ribu/ref_pasutri_canonical.jpg` ke Google Flow (`Nano Banana 2.1`, `9:16`, `x1`, `0 credits`).
2. Generate dan simpan **2 Character terpisah** di `Characters`:
   - **`Suami Ep10`:** Solo full-body bapak-bapak sedikit buncit kaos abu-abu polos dan celana pendek gelap, mata ekspresif terbuka normal (tidak poker face), tepat 2 lengan garis stickman tipis, latar krem bersih.
   - **`Istri Ep10`:** Solo full-body istri cepol hitam tinggi dan daster kuning mustard (tanpa kacamata), tepat 2 lengan garis stickman tipis, latar krem bersih.
3. Wajib attach **KEDUA karakter (`Suami Ep10` + `Istri Ep10`)** di setiap prompt `kf_01`–`kf_05`!

### 5 Keyframe (`Nano Banana 2.1`, `9:16`, `x1`, `0 credits`)
> **WAJIB:** Cek visual setiap keyframe — pastikan tepat 2 lengan garis stickman tipis per tokoh, suami ekspresif (tidak poker face), konsol game terlihat jelas bahkan jika ditonton tanpa suara, bottom 25% bersih, no text/letters.

1. **`kf_01.png` (Detik ke-1 Hook Visual — Suami Pamer Konsol Game Mahal):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Warm off-white living room background, clean minimal lines. Slightly chubby dad-bod stickman husband in gray t-shirt and dark shorts holds up a sleek modern white-and-black gaming console box proudly with an excited, hopeful, slightly nervous wide-eyed grin (NOT poker face), gesturing "just a little" with two fingers. Beside him, mustard-yellow daster dress wife with black messy bun looks closely at the console box curiously. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
2. **`kf_02.png` (Suami Senyum Puas Merasa Berhasil Lolos):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Warm off-white living room background. Slightly chubby dad-bod husband in gray t-shirt and dark shorts leans back with a smug, satisfied victorious smile and eyes gleaming proudly, hugging the sleek white-black gaming console box like a trophy. Behind him, mustard-yellow daster wife with black messy bun walks away casually with an innocent pleasant smile. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
3. **`kf_03.png` (Twist — Istri Senyum Manis Niat Jual ke Tetangga!):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Warm off-white living room background. Mustard-yellow daster dress wife with black high messy bun smiles sweetly and cheerfully with sparkling happy eyes, holding up the white-black gaming console box in one hand and pointing toward the neighbor's house outside the window with the other hand as if about to sell it happily. Beside her, dad-bod husband's smug smile begins to freeze in sudden confusion. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
4. **`kf_04.png` (Suami Pucat Mematung Panik!):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Dramatic comedic close-up on the slightly chubby dad-bod stickman husband in gray t-shirt whose face turns pale chalk-white with wide trembling horrified eyes, sweat drops flying, and jaw clenched in silent panic (NOT poker face!) clutching his head with both thin stickman hands while staring at the console box in his wife's arms. Wife in mustard-yellow daster smiles cheerfully in the soft background. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
5. **`kf_05.png` (Panik Cari Cara Batalin + Seamless Loop — Cutaway 0 Kredit):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Slightly chubby dad-bod husband in gray t-shirt and dark shorts sweating profusely with wide frantic panicked eyes, biting his fingernails nervously while staring at his cheerful mustard-yellow daster wife who is already happily holding the gaming console box near the front door ready to sell it. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`

### Klip Video (Durasi mengikuti Fase B, tetap <= 8s/klip agar `3 kredit/dtk`)
- **`scene_01.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_01.png`):
  `Gentle 2D cartoon animation of this exact scene. Dad-bod husband enthusiastically presents the white-black gaming console box with proud hopeful eyes and finger pinch gesture, wife leans in curiously inspecting it. Exact 2 thin stickman arms each, mouths closed, no text.`
- **`scene_02.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_02.png`):
  `Comedic 2D cartoon animation. Dad-bod husband beams with a smug victorious grin hugging the console box proudly while wife walks casually in background. Exact 2 thin stickman arms each, mouths closed, no text.`
- **`scene_03.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_03.png`):
  `Comedic 2D cartoon animation. Wife in mustard dress beams sweetly gesturing cheerfully toward the window with the console box, while husband's confident smile freezes into wide-eyed shock. Exact 2 thin stickman arms each, mouths closed, no text.`
- **`scene_04.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_04.png`):
  `Dramatic comedic 2D zoom-in animation. Camera slowly zooms in on dad-bod husband's pale terrified face with trembling eyes and flying sweat drops as he clutches his head in pure panic. Exact 2 thin stickman arms each, mouths closed, no text.`
- **`scene_05.mp4`** (`0 Kredit` via FFmpeg `build_motion_clip.py` — `zoom_in` halus dari `kf_05.png` sepanjang sisa durasi loop penutup).

---

## FASE D — RENDER VIDEO, THUMBNAIL `DRAMA PASUTRI #10` (`.jpg` + `.png`), & PACKING QC
- **Highlight Subtitle Kuning:** `dua,ratus,ribu,konsol,mahal,senyum,murah,jual,tetangga,untung,pucat,mematung,panik,batalin`
- Render video clean & final (`-16 LUFS`) via `scripts/build_videos.py` (`--prefix konsol`).
- Render thumbnail menggunakan `kf_04.png` (suami pucat panik pegang kepala) dengan `--top-pct 0.102`, lalu simpan **KEDUA format `.png` dan `.jpg`** (`1080x1920`, `< 2 MB`):
  ```bash
  python "animasi-stickman-automation/scripts/build_thumbnail.py" --image "episode-10-konsol-200-ribu/keyframes/kf_04.png" --badge "DRAMA PASUTRI #10" --line1 "KONSOL 200 RIBU?" --line2-prefix "AUTO" --line2-highlight "DIJUAL ISTRI!" --top-pct 0.102 --out "episode-10-konsol-200-ribu/thumbnail_konsol_10_9x16.png"
  ```
  *(Konversi juga ke `episode-10-konsol-200-ribu/thumbnail_konsol_10_9x16.jpg` untuk upload YouTube Studio!)*
- Buat **2 gambar QC** (`qc/clips_grid.png` dan `qc/final_sub_strip.png`) + commit & push `FEEDBACK.md` (`STATUS: DONE_READY_FOR_QC`) untuk Final QC Antigravity di `DECISION.md` sebelum upload!

---

## FASE E — SEO METADATA (Untuk Upload Setelah `APPROVED_FOR_UPLOAD`)
- **Title YouTube (`75` char):** `Suami Ngaku Harga Konsol Cuma 200 Ribu, Jawaban Istri Bikin Pucat! 😱😂 #shorts`
- **Description:**
  ```text
  Niat hati bohongin istri soal harga konsol game biar nggak dimarahi, eh jawaban istrinya malah bikin auto panik! 😭😂

  Kalian tim jujur harga asli atau tim ngaku 200 ribu? Tulis di komentar! 👇

  #shorts #animasiindonesia #kartunlucu #komedirumahtangga #stickman #pasutrilucu #suamiistri
  ```
- **Category:** `Comedy` | **Video language:** `Indonesian` | **Upload captions:** `episode-10-konsol-200-ribu/subs.srt` | **Audience:** `No, it's not made for kids`
- **Tags (`<= 500` char):** `animasi stickman, animasi lucu, kartun lucu indonesia, cerita lucu suami istri, komedi rumah tangga, drama pasutri lucu, harga ps5 200 ribu, suami bohong istri, konsol game lucu, stickman indonesia, animasi pendek lucu, shorts lucu, shorts ngakak, komedi pendek, sketsa lucu, shorts animasi, stickman lucu, animasi komedi, suami istri lucu, shorts indonesia`
- **Pinned Comment (setelah Public):**
  `Kalian kalau beli barang hobi mahal, tim jujur harga asli atau tim ngaku 200 ribu kayak gini? Tulis di komentar! 👇😂`
