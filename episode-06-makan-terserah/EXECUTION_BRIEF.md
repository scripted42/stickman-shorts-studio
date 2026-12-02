# EXECUTION BRIEF — EPISODE #06: "Jebakan Kata Terserah Istri"

## 0. ATURAN WAJIB EKSEKUTOR (PATUHI 100%)
- **Sumber SOP:** Patuhi `BRIDGE_PROTOCOL.md` & `animasi-stickman-automation/SKILL.md` (`v2.1`).
- **JANGAN ubah skrip inti** di `animasi-stickman-automation/scripts/`.
- **Google Flow Model Video WAJIB:** `Omni 1.2 Flash` (`Video` → `Frames`, `720p`, **`x1`**, durasi `<= 8s` / maks `10s` = `3 kredit/dtk`). **DILARANG** memakai `Veo 3.1 - Lite`.
- **Google Flow Model Gambar WAJIB:** `Nano Banana 2.1` (`Image`, `9:16`, **`x1`**, verifikasi **`0 credits`**).
- **Outfit Konsisten Episode #06 (Adegan Santai di Rumah):**
  - **Suami:** Kaos kasual abu-abu polos, celana pendek gelap, rambut hitam agak acak, sarung tangan kartun putih, kaki/lengan garis hitam tipis stickman.
  - **Istri:** Rambut cepol tinggi hitam, daster santai kuning mustard, sarung tangan kartun putih, sandal rumah sederhana.
- **Target Durasi Final:** **28–34 detik** (`72 kata` — pastikan CTA selesai sebelum detik ke-30).

---

## FASE A — REVIEW BRIEF & PERSIAPAN (Sebelum Keluar Kredit Flow)
1. Baca `episode-06-makan-terserah/naskah.txt` dan seluruh prompt di brief ini.
2. Jika kamu melihat kelemahan pada naskah, hook 3 detik, durasi, atau prompt visual, tulis kritik & saranmu dulu ke **`episode-06-makan-terserah/FEEDBACK.md`** (`STATUS: PROPOSAL`) lalu push ke `main` sebelum mengeksekusi render.
3. Jika naskah & prompt dinilai sudah solid (`OK`), tunggu file voiceover `audio.mp3` (ElevenLabs dari `naskah.txt`) atau generate sesuai arahan pengguna, lalu lanjut ke Fase B–D.

---

## FASE B — ANALISIS AUDIO & SUBTITLE (Setelah `audio.mp3` Siap)
1. Jalankan analisis audio:
   ```bash
   python "F:\Konten Youtube\AI VIDEO\3\animasi-stickman-automation\scripts\analyze_audio.py" --audio "episode-06-makan-terserah/audio.mp3" --script "episode-06-makan-terserah/naskah.txt" --out-dir "episode-06-makan-terserah"
   ```
   *(Di Cloud VM Linux, sesuaikan path kerja repo hasil clone).*
2. Kalibrasi `words.json` → `words_calibrated.json` terhadap ejaan persis `naskah.txt` (pecah token gabungan agar maks 2 kata per cue).
3. Bangun `.srt` & `subtitles.json`:
   ```bash
   python "F:\Konten Youtube\AI VIDEO\3\animasi-stickman-automation\scripts\build_srt.py" --words "episode-06-makan-terserah/words_calibrated.json" --out-srt "episode-06-makan-terserah/subs.srt" --out-json "episode-06-makan-terserah/subtitles.json" --max-words 2
   ```

---

## FASE C — KEYFRAMES (`0 Kredit`) & KLIP VIDEO (`Omni 1.2 Flash` + Motion `0 Kredit`)

### 6 Keyframe (`Nano Banana 2.1`, `9:16`, `x1`, `0 credits`)
Semua prompt wajib menjaga: `Simple hand-drawn 2D stickman cartoon, thin black outlines, soft flat colors, warm off-white living room background, subjects framed in center-upper half, bottom 25% clean, mouths closed, no text, no letters.`

1. **`kf_01.png` (Hook — Pertanyaan Maut ~0–6s):**
   > `Simple hand-drawn 2D stickman cartoon, 9:16 vertical. Stickman husband wearing casual gray t-shirt and dark shorts sitting on living room sofa holding phone looking nervously hopeful. Stickman wife with black high messy bun wearing mustard-yellow casual home dress standing with arms crossed, flat mysterious blank smile, ominous dark storm cloud icon floating above her head. Warm off-white living room background, center-upper framing, bottom 25% clean, mouths closed, no text, no letters.`
2. **`kf_02.png` (Tawarin Bakso & Sate ~6–11s):**
   > `Simple hand-drawn 2D stickman cartoon, 9:16 vertical. Casual gray t-shirt stickman husband eagerly holding out a steaming bowl of meatballs in left hand and grilled satay skewers in right hand. Mustard-yellow home dress stickman wife turning her face away stubbornly shaking her head with closed eyes and unimpressed frown. Warm off-white living room background, bottom 25% clean, mouths closed, no text, no letters.`
3. **`kf_03.png` (Nasi Padang & Lirikan Tajam ~11–16s):**
   > `Simple hand-drawn 2D stickman cartoon, 9:16 vertical. Casual gray t-shirt stickman husband nervously placing a wrapped food box on the coffee table while sweating. Mustard-yellow home dress stickman wife sitting rigid on sofa, completely silent, giving a terrifying sharp side-eye glare at him. Warm off-white living room background, bottom 25% clean, mouths closed, no text, no letters.`
4. **`kf_04.png` (Ujian Telepati ~16–22s):**
   > `Simple hand-drawn 2D stickman cartoon, 9:16 vertical. Comedic close-up of casual gray t-shirt stickman husband pressing two fingers to his forehead temples with squinted intense concentration, comic wavy psychic rings radiating from his head toward mustard-yellow dress wife behind him; above wife's head is a glowing thought bubble showing a bowl of spicy red soup noodles (no words). Warm off-white background, bottom 25% clean, mouths closed, no text, no letters.`
5. **`kf_05.png` (CTA Opsi 1 vs 2 — Cutaway 0 Kredit ~22–30s):**
   > `Simple hand-drawn 2D stickman cartoon, 9:16 vertical. Stickman wife in mustard-yellow home dress grinning smugly while pointing cheekily with both index fingers, glowing thought bubble above her head showing spicy street noodles. In background, casual gray t-shirt husband slumped on sofa waving a tiny white surrender flag. Warm off-white background, bottom 25% clean, mouths closed, no text, no letters.`

### Klip Video (Target <= 8s per klip agar tetap `3 kredit/dtk`)
- **`scene_01.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_01.png`):  
  `Gentle 2D cartoon animation of this exact scene. Husband nervously taps phone waiting, wife crosses arms tighter with ominous slight head tilt. Keep gray t-shirt and mustard dress identical, mouths closed, no speech, no text.`
- **`scene_02.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_02.png`):  
  `Gentle 2D cartoon animation. Husband presents bowl and skewers eagerly, wife shakes head repeatedly refusing with grumpy expression. Keep exact characters and outfits, mouths closed, no text.`
- **`scene_03.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_03.png`):  
  `Gentle 2D cartoon animation. Husband sweats nervously setting food box down, wife slowly turns eyes for dramatic sharp side-eye glare. Keep exact colors, mouths closed, no text.`
- **`scene_04.mp4`** (`Omni 1.2 Flash`, `720p`, `x1`, Start `kf_04.png`):  
  `Comedic 2D cartoon animation. Husband trembles concentrating hard with fingers on temples sending funny psychic effort, thought bubble pulses gently above wife's head. Keep outfits identical, mouths closed, no text.`
- **`scene_05.mp4`** (`0 Kredit` via FFmpeg `build_motion_clip.py` — `zoom_in` halus dari `kf_05.png` sepanjang sisa durasi CTA).

---

## FASE D — RENDER VIDEO, THUMBNAIL `DRAMA PASUTRI #06`, & PACKING QC
- **Highlight Subtitle Kuning:** `bahaya,terserah,bakso,sate,kolesterol,nasi,padang,tajem,telepati,bingung,ngidam,seblak,gengsi`
- Render video clean & final (`-16 LUFS`) via `scripts/build_videos.py` (`--prefix terserah`).
- Ekstrak frame awal yang tajam dari `kf_01.png` (atau `scene_01.mp4 -ss 0.05`) dan render thumbnail:
  ```bash
  python "scripts/build_thumbnail.py" --image "<sharp_frame.png>" --badge "DRAMA PASUTRI #06" --line1 "MAU MAKAN APA?" --line2-prefix "JAWABANNYA" --line2-highlight "TERSERAH!" --out "episode-06-makan-terserah/thumbnail_terserah_06_9x16.png"
  ```
- Buat **2 gambar QC** (`qc/clips_grid.png` dan `qc/final_sub_strip.png`) + commit & push `FEEDBACK.md` (`STATUS: DONE_READY_FOR_QC`) untuk pemeriksaan Final QC Antigravity di `DECISION.md` sebelum upload!

---

## FASE E — SEO METADATA (Untuk Upload Setelah `APPROVED_FOR_UPLOAD`)
- **Title (`69` char):** `Jebakan Kata "Terserah" Istri Pas Ditanya Mau Makan Apa! 😭😂 #shorts`
- **Description:**
  ```text
  Ditawarin bakso bosen, sate takut kolesterol, dibeliin nasi padang malah ngelirik tajem... Ternyata "terserah" itu ujian telepati! 😂

  Para istri jujur nih: pas bilang terserah, kalian tim:
  1️⃣ Emang beneran bingung
  2️⃣ Udah ngidam tapi gengsi bilang?

  Tulis di komentar! 👇

  #shorts #animasiindonesia #kartunlucu #komedirumahtangga #stickman #pasutrilucu
  ```
- **Category:** `Comedy` | **Audience:** `No, it's not made for kids`
- **Tags:** `animasi stickman, animasi lucu, kartun lucu indonesia, cerita lucu suami istri, komedi rumah tangga, drama pasutri lucu, istri bilang terserah, mau makan apa terserah, stickman indonesia, animasi pendek lucu, shorts lucu, shorts ngakak, komedi pendek, sketsa lucu, shorts animasi, stickman lucu, animasi komedi`
- **Jadwal Tayang Rekomendasi:** `Kamis, 03 Desember 2026 jam 18:30 WIB` (jeda 24 jam dari Ep #05)
- **Pinned Comment (setelah Public):**
  `Para istri jujur deh: pas bilang "terserah", kamu tim 1 (beneran bingung) atau tim 2 (udah ngidam sesuatu tapi gengsi)? Suami yang pernah kena jebakan ini absen di bawah! 👇😂`
