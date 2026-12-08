# EXECUTION BRIEF — EPISODE #10: "Tersesat di Hutan Saat Mendaki"

## 0. ATURAN WAJIB EKSEKUTOR (PATUHI 100%)
- **Sumber SOP:** Patuhi `BRIDGE_PROTOCOL.md` & `animasi-stickman-automation/SKILL.md` (struktur 6-langkah + *seamless loop*, judul *curiosity gap*, thumbnail `.jpg` + `.png`, dan upload `subs.srt`).
- **JANGAN ubah skrip inti** di `animasi-stickman-automation/scripts/`.
- **Google Flow Model Video WAJIB:** `Omni 1.2 Flash` (`Video` → `Frames`, `720p`, **`x1`**, durasi `<= 8s` / maks `10s` = `3 kredit/dtk`). **DILARANG** memakai `Veo 3.1 - Lite`.
- **Google Flow Model Gambar WAJIB:** `Nano Banana 2.1` (`Image`, `9:16`, **`x1`**, verifikasi **`0 credits`**).
- **DESAIN KARAKTER EPISODE #10 (WAJIB PECAH JADI 2 KARAKTER TERPISAH DARI `ref_pasutri_canonical.jpg`):**
  - **Suami (`Suami Mendaki`):** Desain bapak-bapak simple sedikit buncit memakai kaos kasual abu-abu + tas ransel kecil mendaki & celana pendek/outdoor gelap, kepala bulat simple, rambut pendek hitam sedikit acak, ekspresi DINAMIS (kaget, ngeles, tegang ketakutan, lalu pasrah). Wajib tepat **2 lengan garis hitam tipis stickman**.
  - **Istri (`Istri Mendaki`):** Desain istri simple dengan rambut cepol/cemol hitam tinggi dan busana/daster kuning mustard + tas kecil mendaki (tanpa kacamata di kepala). Wajib tepat **2 lengan garis hitam tipis stickman**.
- **Durasi Audio Aktual (`audio.mp3`):** **`38.27 detik`** (`44100 Hz`, mono, narator tunggal ElevenLabs, berakhir menggantung *"karena dari sejam lalu mereka..."* untuk *seamless loop* ke *"Cuma muter-muter di tempat?!"*).
- **Kunci Durasi Klip Flow:** **JANGAN** menentukan durasi klip Flow sebelum `audio.mp3` selesai dianalisis di Fase B (`analyze_audio.py`). Bagi ke dalam **6 shot** (`scene_01`–`scene_05` via `Omni 1.2 Flash` masing-masing `<= 8s` + `scene_06` via `build_motion_clip.py` `0 credits`) agar hemat kredit!

---

## FASE A — REVIEW NASKAH & BRIEF
- `audio.mp3` & `naskah.txt` sudah tersedia dan terkunci di folder `episode-10-tersesat-di-hutan/`. Langsung lanjut ke Fase B!

---

## FASE B — ANALISIS AUDIO & SUBTITLE
1. Jalankan analisis audio:
   ```bash
   python "animasi-stickman-automation/scripts/analyze_audio.py" --audio "episode-10-tersesat-di-hutan/audio.mp3" --script "episode-10-tersesat-di-hutan/naskah.txt" --out-dir "episode-10-tersesat-di-hutan"
   ```
2. Kalibrasi `words.json` → `words_calibrated.json` terhadap ejaan persis `naskah.txt` (pecah token gabungan agar maks 2 kata per cue).
3. Bangun `.srt` & `subtitles.json`:
   ```bash
   python "animasi-stickman-automation/scripts/build_srt.py" --words "episode-10-tersesat-di-hutan/words_calibrated.json" --out-srt "episode-10-tersesat-di-hutan/subs.srt" --out-json "episode-10-tersesat-di-hutan/subtitles.json" --max-words 2
   ```
4. Tentukan exact `scene_frames` 24fps dari titik tengah jeda hening `-40dB` untuk 6 shot sebelum masuk Fase C.

---

## FASE C — 2 KARAKTER TERPISAH, KEYFRAMES (`0 Kredit`), & KLIP VIDEO (`Omni 1.2 Flash`)

### Persiapan WAJIB: Pecah Jadi 2 Karakter Terpisah (`0 Kredit`)
1. Upload `episode-10-tersesat-di-hutan/ref_pasutri_canonical.jpg` ke Google Flow (`Nano Banana 2.1`, `9:16`, `x1`, `0 credits`).
2. Generate dan simpan **2 Character terpisah** di `Characters`:
   - **`Suami Mendaki`:** Solo full-body bapak-bapak sedikit buncit kaos abu-abu polos, celana pendek gelap, ransel kecil di punggung, tepat 2 lengan garis stickman tipis, latar krem bersih.
   - **`Istri Mendaki`:** Solo full-body istri cepol hitam tinggi dan busana kuning mustard dengan ransel kecil (tanpa kacamata), tepat 2 lengan garis stickman tipis, latar krem bersih.
3. Wajib attach **KEDUA karakter (`Suami Mendaki` + `Istri Mendaki`)** di setiap prompt `kf_01`–`kf_06`!

### 6 Keyframe (`Nano Banana 2.1`, `9:16`, `x1`, `0 credits`)
> **WAJIB:** Cek visual setiap keyframe — pastikan tepat 2 lengan garis stickman tipis per tokoh, suasana hutan malam gelap tetap jelas terbaca (tidak terlalu hitam pekat sampai tokoh hilang!), bottom 25% bersih, no text/letters.

1. **`kf_01.png` (Detik ke-1 Hook Visual — Tersesat di Hutan Gelap):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Dim twilight dark forest trail surrounded by shadowy trees, subtle moonlight glow keeping characters clearly visible. Slightly chubby dad-bod husband in gray t-shirt, dark shorts, and small backpack holds up a smartphone showing red no-signal/low-battery glow looking around in wide-eyed panic. Beside him, mustard-yellow dress wife with black messy bun looks stressed and worried. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
2. **`kf_02.png` (Adegan Bertengkar — Istri Ngomel Nyalahin Suami):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Dim twilight forest path. Mustard-yellow dress wife with black messy bun leans forward furiously pointing her finger right at the husband's face, glaring angrily scolding and blaming him. Dad-bod husband in gray t-shirt and backpack raises both thin stickman hands defensively trying to argue back nervously with sweat drops. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
3. **`kf_03.png` (Momen Tegang — Suara Langkah Kaki dari Balik Semak!):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Suspenseful dark forest scene at night. Both characters freeze mid-argument looking toward shaking dark bushes on the right with wide terrified eyes and sweat drops. Dad-bod husband in gray t-shirt clutches a fallen wooden branch like a makeshift weapon trembling nervously, while mustard-yellow dress wife grabs his arm hiding slightly behind him in fright. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
4. **`kf_04.png` (Ketegangan Memuncak — Pegang Ranting Melotot ke Arah Gelap):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Dramatic close-up in dark forest. Dad-bod husband in gray t-shirt holds a flashlight in one hand and a wooden stick in the other, staring wide-eyed and trembling fiercely into the dark bushes ahead; behind his shoulder, mustard-yellow dress wife peeks out terrified. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
5. **`kf_05.png` (Twist Lucu — Senter Nyala, Ternyata Bapak-Bapak Bawa Gorengan!):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Bright warm flashlight beam illuminates the clearing just past a few trees, revealing an ordinary friendly Indonesian stickman vendor man in a casual shirt holding a plate piled with golden fried fritters (gorengan) blinking in mild surprise, with a warm lit roadside warung stall and parked scooter faintly visible right behind the trees! In the foreground, dad-bod husband drops his wooden stick with jaw-dropped shocked disbelief. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
6. **`kf_06.png` (Istri Melotot Tajam + Seamless Loop — Cutaway 0 Kredit):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching saved characters, 9:16 vertical. Bright lit edge of forest right beside the parking lot warung. Mustard-yellow dress wife with black messy bun glares furiously with hands on hips and sharp angry eyebrows straight at her dad-bod husband. Husband in gray t-shirt and backpack stands frozen sweating nervously looking sheepish and bewildered. Exact 2 thin black stickman arms per character, subjects in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`

### Klip Video (Durasi mengikuti Fase B, tetap <= 8s/klip agar `3 kredit/dtk`)
- **`scene_01.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_01.png`):
  `Gentle 2D cartoon animation of this exact scene. Dad-bod husband looks around frantically waving smartphone in dim forest while mustard-dress wife looks stressed beside him. Exact 2 thin stickman arms each, mouths closed, no text.`
- **`scene_02.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_02.png`):
  `Comedic 2D cartoon bickering animation. Wife gestures angrily pointing at husband while scolding, husband gestures defensively with both thin stickman arms trying to explain. Exact 2 thin stickman arms each, mouths closed, no text.`
- **`scene_03.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_03.png`):
  `Suspenseful 2D cartoon animation. Bushes on the right rustle and shake subtly in the dark; both couple freeze with trembling shoulders as husband grips the wooden branch tightly. Exact 2 thin stickman arms each, mouths closed, no text.`
- **`scene_04.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_04.png`):
  `Suspenseful 2D cartoon animation. Husband aims flashlight beam nervously into the dark bushes holding wooden stick, trembling slightly while wife peeks scared behind his shoulder. Exact 2 thin stickman arms each, mouths closed, no text.`
- **`scene_05.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_05.png`):
  `Comedic 2D cartoon reveal animation. Flashlight beam shines brightly onto the friendly man holding a plate of gorengan near the lit warung, husband drops his wooden branch in stunned disbelief. Exact 2 thin stickman arms each, mouths closed, no text.`
- **`scene_06.mp4`** (`0 Kredit` via FFmpeg `build_motion_clip.py` — `zoom_in` halus dari `kf_06.png` sepanjang sisa durasi loop penutup).

---

## FASE D — RENDER VIDEO, THUMBNAIL `DRAMA PASUTRI #10` (`.jpg` + `.png`), & PACKING QC
- **Highlight Subtitle Kuning:** `muter-muter,tersesat,hutan,gelap,sinyal,dua,persen,ngomel,jalur,langkah,kaki,gemeteran,ranting,gorengan,parkiran,melotot`
- Render video clean & final (`-16 LUFS`) via `scripts/build_videos.py` (`--prefix hutan`).
- Render thumbnail menggunakan `kf_05.png` (atau `kf_03.png` momen tegang di hutan) dengan `--top-pct 0.102`, lalu simpan **KEDUA format `.png` dan `.jpg`** (`1080x1920`, `< 2 MB`):
  ```bash
  python "animasi-stickman-automation/scripts/build_thumbnail.py" --image "episode-10-tersesat-di-hutan/keyframes/kf_03.png" --badge "DRAMA PASUTRI #10" --line1 "TERSESAT DI HUTAN?" --line2-prefix "TAHUNYA" --line2-highlight "DEKET PARKIRAN!" --top-pct 0.102 --out "episode-10-tersesat-di-hutan/thumbnail_hutan_10_9x16.png"
  ```
  *(Konversi juga ke `episode-10-tersesat-di-hutan/thumbnail_hutan_10_9x16.jpg` untuk upload YouTube Studio!)*
- Buat **2 gambar QC** (`qc/clips_grid.png` dan `qc/final_sub_strip.png`) + commit & push `FEEDBACK.md` (`STATUS: DONE_READY_FOR_QC`) untuk Final QC Antigravity di `DECISION.md` sebelum upload!

---

## FASE E — SEO METADATA (Untuk Upload Setelah `APPROVED_FOR_UPLOAD`)
- **Title YouTube (`73` char):** `Tersesat di Hutan Gelap Bareng Istri, Endingnya Bikin Ngakak! 😱😂 #shorts`
- **Description:**
  ```text
  Udah panik setengah mati denger suara dari balik semak di hutan gelap, eh pas senter dinyalain malah ketemu ini! 😭😂

  Kalian kalau mendaki pernah nyasar gara-gara siapa nih? Tulis di komentar! 👇

  #shorts #animasiindonesia #kartunlucu #komedirumahtangga #stickman #pasutrilucu #tersesatdihutan
  ```
- **Category:** `Comedy` | **Video language:** `Indonesian` | **Upload captions:** `episode-10-tersesat-di-hutan/subs.srt` | **Audience:** `No, it's not made for kids`
- **Tags (`<= 500` char):** `animasi stickman, animasi lucu, kartun lucu indonesia, cerita lucu suami istri, komedi rumah tangga, drama pasutri lucu, tersesat di hutan, mendaki gunung lucu, stickman indonesia, animasi pendek lucu, shorts lucu, shorts ngakak, komedi pendek, sketsa lucu, shorts animasi, stickman lucu, animasi komedi, suami istri lucu, shorts indonesia`
- **Pinned Comment (setelah Public):**
  `Kalian kalau jalan atau mendaki bareng pasangan, yang paling sering sok tahu soal jalur itu suami atau istri? Tulis di komentar! 👇😂`
