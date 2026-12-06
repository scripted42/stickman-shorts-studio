# EXECUTION BRIEF — EPISODE #09: "Ribetnya Kondangan"

## 0. ATURAN WAJIB EKSEKUTOR (PATUHI 100%)
- **Sumber SOP:** Patuhi `BRIDGE_PROTOCOL.md` & `animasi-stickman-automation/SKILL.md` (`v2.1`).
- **JANGAN ubah skrip inti** di `animasi-stickman-automation/scripts/`.
- **Google Flow Model Video WAJIB:** `Omni 1.2 Flash` (`Video` → `Frames`, `720p`, **`x1`**, durasi `<= 8s` / maks `10s` = `3 kredit/dtk`). **DILARANG** memakai `Veo 3.1 - Lite`.
- **Google Flow Model Gambar WAJIB:** `Nano Banana 2.1` (`Image`, `9:16`, **`x1`**, verifikasi **`0 credits`**).
- **DESAIN KARAKTER KONSISTEN (IKUTI `episode-09-ribetnya-kondangan/ref_pasutri_canonical.jpg`):**
  - **Gaya Visual:** Pertahankan 100% gaya stickman simple bersih yang terbukti tembus 28K views di Ep #08. Latar bersih hangat krem / jalanan minimalis, minim distraksi.
  - **Suami (Bapak-Bapak Sedikit Buncit + Poker Face):** Pria stickman berkepala bulat simple, rambut pendek hitam sedikit acak, perut **sedikit buncit**, memakai **kemeja batik kondangan rapi** dan celana panjang gelap (bukan kaos rumahan karena mau kondangan), mempertahankan **ekspresi datar poker face** (mata sayu setengah tertutup, mulut garis datar) di seluruh adegan!
  - **Istri (Cemol Hitam + Busana Kondangan Kuning Mustard):** Stickman wanita dengan rambut cepol/cemol hitam tinggi yang sama persis seperti `ref_pasutri_canonical.jpg`, memakai **gamis/kebaya kondangan kuning mustard** yang serasi, ekspresi panik/ribet/mengomel (dan memakai kacamata mulai adegan setelah kacamata ketemu).
- **Durasi Audio Aktual (`audio.mp3`):** **`25.26 detik`** (`44100 Hz`, mono, narator tunggal ElevenLabs).
- **Kunci Durasi Klip Flow:** **JANGAN** menentukan durasi klip Flow sebelum `audio.mp3` selesai dianalisis di Fase B (`analyze_audio.py`).

---

## FASE A — REVIEW NASKAH & BRIEF
- `audio.mp3` & `naskah.txt` sudah tersedia dan terkunci di folder `episode-09-ribetnya-kondangan/`. Langsung lanjut ke Fase B!

---

## FASE B — ANALISIS AUDIO & SUBTITLE
1. Jalankan analisis audio:
   ```bash
   python "animasi-stickman-automation/scripts/analyze_audio.py" --audio "episode-09-ribetnya-kondangan/audio.mp3" --script "episode-09-ribetnya-kondangan/naskah.txt" --out-dir "episode-09-ribetnya-kondangan"
   ```
2. Kalibrasi `words.json` → `words_calibrated.json` terhadap ejaan persis `naskah.txt` (pecah token gabungan agar maks 2 kata per cue).
3. Bangun `.srt` & `subtitles.json`:
   ```bash
   python "animasi-stickman-automation/scripts/build_srt.py" --words "episode-09-ribetnya-kondangan/words_calibrated.json" --out-srt "episode-09-ribetnya-kondangan/subs.srt" --out-json "episode-09-ribetnya-kondangan/subtitles.json" --max-words 2
   ```
4. Tentukan exact `scene_frames` 24fps dari titik tengah jeda hening `-40dB` untuk 5 shot sebelum masuk Fase C.

---

## FASE C — KEYFRAMES (`0 Kredit`) & KLIP VIDEO (`Omni 1.2 Flash` + Motion `0 Kredit`)

### Persiapan Referensi Karakter (`0 Kredit`)
- Upload/attach `episode-09-ribetnya-kondangan/ref_pasutri_canonical.jpg` ke Google Flow (`Ingredients` / `+`) di setiap generasi keyframe agar wajah, cemol istri, perut buncit suami, dan ekspresi poker face konsisten 100%.

### 5 Keyframe (`Nano Banana 2.1`, `9:16`, `x1`, `0 credits`)
> **WAJIB:** Jika karakter atau sudut kamera meleset, langsung **Move to trash** dan generate ulang (`0 credits`).

1. **`kf_01.png` (Suami Siap Poker Face, Istri Panik Nyari Kacamata):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching reference style, 9:16 vertical. Warm off-white living room background, clean minimal lines. On the right, slightly chubby dad-bod stickman husband dressed neatly in a short-sleeve Indonesian batik shirt and dark trousers stands ready near the front door holding a helmet with a tired half-lidded poker face expression. On the left, stickman wife with messy black hair bun wearing a neat mustard-yellow kondangan dress searches frantically around the sofa and table throwing cushions looking for her glasses. Subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
2. **`kf_02.png` (Kacamata Ketemu, Mau Jalan Eh HP Ketinggalan):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching reference style, 9:16 vertical. Warm off-white doorway background. Stickman wife with black hair bun and mustard-yellow kondangan dress now wearing her black-framed glasses stops suddenly at the open doorway slapping her forehead in panic because she forgot her smartphone inside. Beside her, slightly chubby dad-bod husband in neat batik shirt and helmet-in-hand keeps the exact tired half-lidded poker face expression, frozen mid-step. Subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
3. **`kf_03.png` (Berangkat Naik Motor — Mau Sampai, Amplop Ketinggalan!):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching reference style, 9:16 vertical. Side-three-quarter view of the couple riding a simple cartoon scooter/motorcycle along a clean bright suburban road toward a wedding banner in the far distance. Slightly chubby dad-bod husband in batik shirt and open-face helmet drives calmly with his unmoved half-lidded poker face, while wife sitting behind him in mustard-yellow dress and glasses throws both hands up in shock realizing the wedding envelope (amplop) was left behind. Subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`
4. **`kf_04.png` (SHOT KUNCI — POV Dashboard Depan Motor + Pemotor Belakang Nyeletuk!):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching reference style, 9:16 vertical. Front-facing camera angle positioned just in front of the motorcycle handlebars and speedometer dashboard looking back at the couple riding toward the viewer. In front, slightly chubby dad-bod husband in batik shirt and open-face helmet grips the handlebars with an ultra-deadpan half-lidded poker face expression. Behind him on the back seat, messy-bun wife in mustard-yellow dress and glasses waves her arms furiously scolding and ranting. Behind them on the road, another stickman motorcyclist riding past turns his head with a cheeky amused teasing grin ("Hihuu" vibe). Clean bright road background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no speech bubbles, no letters.`
5. **`kf_05.png` (Cutaway 0 Kredit — Suami Tetap Poker Face + Ajakan Komentar):**
   > `Simple minimalist hand-drawn 2D stickman cartoon matching reference style, 9:16 vertical. Close-up from the front of the motorcycle dashboard focusing on the slightly chubby dad-bod husband in batik shirt and helmet holding his exact tired half-lidded poker face while exhaling a tiny resigned sigh puff. Behind his shoulder, his mustard-yellow dress wife keeps scolding furiously with waving arms. Clean soft background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`

### Klip Video (Durasi mengikuti Fase B, tetap <= 8s/klip agar `3 kredit/dtk`)
- **`scene_01.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_01.png`):
  `Gentle 2D cartoon animation of this exact scene. Wife searches frantically tossing a cushion while scolding, chubby dad-bod husband in batik shirt stands motionless near door with half-lidded poker face. Keep simple style identical, mouths closed, no text.`
- **`scene_02.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_02.png`):
  `Comedic 2D cartoon animation. Wife wearing glasses gasps slapping her forehead and turns back toward the house, husband sighs slightly keeping his deadpan poker face holding helmet. Keep outfits identical, mouths closed, no text.`
- **`scene_03.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_03.png`):
  `Gentle 2D cartoon riding animation. Scooter cruises smoothly along clean road, wife on back seat throws hands up in panic, husband in batik shirt keeps driving calmly with unmoved poker face. Keep outfits identical, mouths closed, no text.`
- **`scene_04.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_04.png`):
  `Comedic 2D cartoon animation from front motorcycle dashboard angle. Husband grips handlebars with deadpan poker face while wife behind waves arms furiously scolding; behind them, the passing motorcyclist grins cheekily looking over as he rides past. Keep simple style identical, mouths closed, no text.`
- **`scene_05.mp4`** (`0 Kredit` via FFmpeg `build_motion_clip.py` — `zoom_in` halus dari `kf_05.png` sepanjang sisa durasi CTA penutup).

---

## FASE D — RENDER VIDEO, THUMBNAIL `DRAMA PASUTRI #09`, & PACKING QC
- **Highlight Subtitle Kuning:** `kondangan,kacamata,ketemu,ketinggalan,amplop,datar,marah-marah,tukar-tambah,komentar`
- Render video clean & final (`-16 LUFS`) via `scripts/build_videos.py` (`--prefix kondangan`).
- Gunakan `kf_04.png` (shot depan dashboard motor poker face suami + istri ngomel + pemotor belakang) sebagai gambar thumbnail (`<= 18` char di baris 2 agar tidak terpotong):
  ```bash
  python "animasi-stickman-automation/scripts/build_thumbnail.py" --image "episode-09-ribetnya-kondangan/keyframes/kf_04.png" --badge "DRAMA PASUTRI #09" --line1 "RIBETNYA KONDANGAN" --line2-prefix "AMPLOP" --line2-highlight "KETINGGALAN!" --out "episode-09-ribetnya-kondangan/thumbnail_kondangan_09_9x16.png"
  ```
- Buat **2 gambar QC** (`qc/clips_grid.png` dan `qc/final_sub_strip.png`) + commit & push `FEEDBACK.md` (`STATUS: DONE_READY_FOR_QC`) untuk Final QC Antigravity di `DECISION.md` sebelum upload!

---

## FASE E — SEO METADATA (Untuk Upload Setelah `APPROVED_FOR_UPLOAD`)
- **Title YouTube (`73` char):** `Ribetnya Kalo Kondangan Sama Istri! Amplop Aja Ketinggalan 😭😂 #shorts`
- **Description:**
  ```text
  Siapa yang kalo mau kondangan ribetnya kayak gini!? 😭😂

  Baru keluar pintu HP ketinggalan, udah mau sampai lokasi amplopnya yang ketinggalan! Suami cuma bisa pasang muka datar di atas motor...

  Yang punya istri kayak gini, enaknya tukar-tambah sama apa? Tulis di komentar! 👇

  #shorts #animasiindonesia #kartunlucu #komedirumahtangga #stickman #pasutrilucu #kondangan
  ```
- **Category:** `Comedy` | **Audience:** `No, it's not made for kids`
- **Tags:** `animasi stickman, animasi lucu, kartun lucu indonesia, cerita lucu suami istri, komedi rumah tangga, drama pasutri lucu, ribetnya kondangan, istri ketinggalan barang, stickman indonesia, animasi pendek lucu, shorts lucu, shorts ngakak, komedi pendek, sketsa lucu, shorts animasi, stickman lucu, animasi komedi`
- **Pinned Comment (setelah Public):**
  `Yang punya istri kayak gini pas mau kondangan, enaknya tukar-tambah sama apa nih? Tulis di komentar! 👇😂`
