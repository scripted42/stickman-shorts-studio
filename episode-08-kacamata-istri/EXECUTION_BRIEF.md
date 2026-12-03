# EXECUTION BRIEF — EPISODE #08: "Istri Selalu Benar: Kacamata di Atas Kepala"

## 0. ATURAN WAJIB EKSEKUTOR (PATUHI 100%)
- **Sumber SOP:** Patuhi `BRIDGE_PROTOCOL.md` & `animasi-stickman-automation/SKILL.md` (`v2.1`).
- **JANGAN ubah skrip inti** di `animasi-stickman-automation/scripts/`.
- **Google Flow Model Video WAJIB:** `Omni 1.2 Flash` (`Video` → `Frames`, `720p`, **`x1`**, durasi `<= 8s` / maks `10s` = `3 kredit/dtk`). **DILARANG** memakai `Veo 3.1 - Lite`.
- **Google Flow Model Gambar WAJIB:** `Nano Banana 2.1` (`Image`, `9:16`, **`x1`**, verifikasi **`0 credits`**).
- **DESAIN KARAKTER BARU EPISODE #08 (WAJIB IKUTI `ref_karakter_simple.jpg` & `ref_poker_face.png`):**
  - **Gaya Visual Simple & Bersih:** Gunakan gaya kartun stickman 2D minimalis & bersih seperti `episode-08-kacamata-istri/ref_karakter_simple.jpg` (terbukti mendongkrak Episode #06 ke 11.1K views & 98.2% retention). Latar ruang tamu/kamar hangat krem bersih, minim distraksi.
  - **Suami (Bapak-Bapak Sedikit Buncit):** Pria stickman berkepala bulat simple dengan rambut pendek sedikit acak, perut **agak buncit santai (dad-bod)** memakai kaos rumahan kasual abu-abu polos dan celana pendek santai gelap, tangan/kaki garis hitam stickman tipis. Pertahankan **ekspresi datar poker face** (mata sayu setengah tertutup seperti `episode-08-kacamata-istri/ref_poker_face.png`, mulut garis datar) saat menunjuk kacamata maupun saat menghela napas pasrah!
  - **Istri (Tetap Konsisten):** Stickman wanita dengan rambut cepol/cemol hitam tinggi dan daster santai kuning mustard yang sama seperti `ref_karakter_simple.jpg`.
- **Durasi Audio Aktual (`audio.mp3`):** **`23.82 detik`** (`44100 Hz`, mono, narator tunggal ElevenLabs). Karena durasi sangat padat (~24 detik), gunakan 5 shot ringkas yang rapat dan sinkron presisi dengan jeda kalimat.
- **Kunci Durasi Klip Flow:** **JANGAN** menentukan durasi klip Flow sebelum `audio.mp3` selesai dianalisis di Fase B (`analyze_audio.py`).

---

## FASE A — REVIEW NASKAH & BRIEF
- `audio.mp3` & `naskah.txt` sudah tersedia dan terkunci di folder `episode-08-kacamata-istri/`. Langsung lanjut ke Fase B!

---

## FASE B — ANALISIS AUDIO & SUBTITLE
1. Jalankan analisis audio:
   ```bash
   python "animasi-stickman-automation/scripts/analyze_audio.py" --audio "episode-08-kacamata-istri/audio.mp3" --script "episode-08-kacamata-istri/naskah.txt" --out-dir "episode-08-kacamata-istri"
   ```
2. Kalibrasi `words.json` → `words_calibrated.json` terhadap ejaan persis `naskah.txt` (pecah token gabungan agar maks 2 kata per cue).
3. Bangun `.srt` & `subtitles.json`:
   ```bash
   python "animasi-stickman-automation/scripts/build_srt.py" --words "episode-08-kacamata-istri/words_calibrated.json" --out-srt "episode-08-kacamata-istri/subs.srt" --out-json "episode-08-kacamata-istri/subtitles.json" --max-words 2
   ```
4. Tentukan exact `scene_frames` 24fps dari titik tengah jeda hening `-40dB` untuk 5 shot sebelum masuk Fase C.

---

## FASE C — KEYFRAMES (`0 Kredit`) & KLIP VIDEO (`Omni 1.2 Flash` + Motion `0 Kredit`)

### Persiapan Referensi Karakter (`0 Kredit`)
- Upload/attach `episode-08-kacamata-istri/ref_karakter_simple.jpg` (dan `ref_poker_face.png` khusus untuk shot ekspresi poker face suami) di Google Flow (`Ingredients` / `+`). Jika perlu, generate 1 reference sheet karakter suami bapak-bapak sedikit buncit terlebih dahulu di `Nano Banana 2.1` (`0 credits`) dan simpan ke `Characters` agar konsisten di semua `kf_01`–`kf_05`.

### 5 Keyframe (`Nano Banana 2.1`, `9:16`, `x1`, `0 credits`)
> **WAJIB:** Patuhi arahan sudut kamera spesifik per adegan di bawah ini! Jika kacamata terlihat terlalu cepat di `kf_01`, atau perut/ekspresi suami meleset, langsung **Move to trash** dan generate ulang (`0 credits`).

1. **`kf_01.png` (Istri Panik Cari Kacamata — Bagian Atas Kepala Tersembunyi!):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching reference style, 9:16 vertical. Warm off-white living room background, clean minimal lines. Camera framed tightly or over-the-shoulder so the top of the wife's head is cropped out or angled away from the camera, hiding what is on top of her head. Stickman wife with messy black hair bun and mustard-yellow casual home daster dress turns sideways/angled away while gesturing frantically and scolding angrily. Facing her, slightly chubby dad-bod stickman husband in plain gray t-shirt and dark shorts stands calmly with a blank deadpan expression. Subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
2. **`kf_02.png` (Suami Poker Face Menunjuk Ke Atas Kepala Istri):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching reference style, 9:16 vertical. Slightly chubby dad-bod stickman husband in plain gray casual t-shirt and dark shorts showing an exact deadpan bored poker face expression (half-closed drooping eyelids, flat straight mouth like reference poker face), calmly raising one stickman finger pointing straight toward the top of his wife's head. Beside him, mustard-yellow daster dress wife with black bun looks confused mid-rant (glasses perched on top of her forehead just becoming visible). Warm off-white background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
3. **`kf_03.png` (Close-Up Istri Melirik Ke Atas Dahi — Reveal Kacamata!):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching reference style, 9:16 vertical. Comedic close-up shot of the stickman wife with black high messy bun and mustard-yellow dress rolling/glancing both eyes sharply upward toward her own forehead, where a pair of black-framed reading glasses is resting clearly on top of her head/hairline! Warm off-white background, subject framed in center-upper half, bottom 25% clean, mouth closed, no text, no letters.`
4. **`kf_04.png` (Bukannya Malu, Istri Melotot Balik Marah!):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching reference style, 9:16 vertical. Stickman wife with black messy bun and mustard-yellow home dress glaring furiously wide-eyed back at her husband with hands firmly on hips and angry brow lines, with the black-framed glasses still sitting right on top of her head! Beside her, the slightly chubby dad-bod husband in gray t-shirt and dark shorts maintains his unimpressed half-lidded poker face. Warm off-white background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
5. **`kf_05.png` (Suami Tarik Napas Panjang + CTA — Cutaway 0 Kredit):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching reference style, 9:16 vertical. Slightly chubby dad-bod stickman husband in plain gray casual t-shirt and dark shorts facing forward exhaling a long resigned sigh (small puff of air) while keeping his tired half-lidded poker face expression. In the background behind him, his mustard-yellow dress wife with glasses still perched on her head glares with arms crossed. Warm off-white background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`

### Klip Video (Durasi mengikuti Fase B, tetap <= 8s/klip agar `3 kredit/dtk`)
- **`scene_01.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_01.png`):
  `Gentle 2D cartoon animation of this exact scene. Wife turns slightly away/sideways gesturing frantically searching around while scolding, chubby dad-bod husband stands still with blank deadpan look. Keep top of wife's head out of view/hidden, simple style identical, mouths closed, no text.`
- **`scene_02.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_02.png`):
  `Gentle comedic 2D animation. Dad-bod husband holds his half-lidded poker face expression and slowly raises one finger pointing straight toward the top of his wife's head, wife pauses blinking in confusion. Keep outfits and proportions identical, mouths closed, no text.`
- **`scene_03.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_03.png`):
  `Comedic close-up 2D animation. Wife's eyes dart and glance sharply upward toward the black-framed glasses resting on top of her forehead as she realizes where they are. Keep simple stickman style identical, mouth closed, no text.`
- **`scene_04.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_04.png`):
  `Comedic 2D cartoon animation. Instead of being embarrassed, wife leans forward glaring furiously with hands on hips while glasses remain perched on her head; dad-bod husband keeps his deadpan poker face unmoved. Keep outfits identical, mouths closed, no text.`
- **`scene_05.mp4`** (`0 Kredit` via FFmpeg `build_motion_clip.py` — `zoom_in` halus dari `kf_05.png` sepanjang sisa durasi penutup & CTA).

---

## FASE D — RENDER VIDEO, THUMBNAIL `DRAMA PASUTRI #08`, & PACKING QC
- **Highlight Subtitle Kuning:** `kacamata,ngomel,sembarangan,nunjuk,kepala,nangkring,malu,melotot,sejam,napas,jujur,salah,komentar`
- Render video clean & final (`-16 LUFS`) via `scripts/build_videos.py` (`--prefix kacamata`).
- Ekstrak frame awal tajam (`kf_02.png` suami poker face nunjuk atau `kf_03.png` istri melirik kacamata) dan render thumbnail (`<= 18` char di baris 2 agar tidak terpotong):
  ```bash
  python "animasi-stickman-automation/scripts/build_thumbnail.py" --image "<sharp_frame.png>" --badge "DRAMA PASUTRI #08" --line1 "KACAMATA HILANG" --line2-prefix "ISTRI" --line2-highlight "SELALU BENAR!" --out "episode-08-kacamata-istri/thumbnail_kacamata_08_9x16.png"
  ```
- Buat **2 gambar QC** (`qc/clips_grid.png` dan `qc/final_sub_strip.png`) + commit & push `FEEDBACK.md` (`STATUS: DONE_READY_FOR_QC`) untuk Final QC Antigravity di `DECISION.md` sebelum upload!

---

## FASE E — SEO METADATA (Untuk Upload Setelah `APPROVED_FOR_UPLOAD`)
- **Title YouTube (`73` char):** `Istri Selalu Benar! Kacamata di Kepala Sendiri Tetap Salah Suami 😭😂 #shorts`
- **Description:**
  ```text
  Pasal 1 rumah tangga: istri nggak pernah salah! 😭😂

  Cari kacamata sampai ngomel-ngomel, pas ditunjukkin ada di atas kepala sendiri malah suami yang disalahin!

  Coba jujur, kalau udah gini siapa yang salah? Tulis di komentar! 👇

  #shorts #animasiindonesia #kartunlucu #komedirumahtangga #stickman #pasutrilucu #istriselalubenar
  ```
- **Category:** `Comedy` | **Audience:** `No, it's not made for kids`
- **Tags:** `animasi stickman, animasi lucu, kartun lucu indonesia, cerita lucu suami istri, komedi rumah tangga, drama pasutri lucu, istri selalu benar, kacamata di atas kepala, stickman indonesia, animasi pendek lucu, shorts lucu, shorts ngakak, komedi pendek, sketsa lucu, shorts animasi, stickman lucu, animasi komedi`
- **Pinned Comment (setelah Public):**
  `Coba jujur para suami dan istri, kalau kejadian kayak gini, siapa yang sebenernya salah? Tulis di komentar! 👇😂`
