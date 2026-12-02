---
name: animasi-stickman-automation
description: >-
  End-to-end hybrid automation workflow (v3.0) for producing vertical 9:16 stickman comedy/explainer
  Shorts/TikTok videos with 0-credit video generation via Wan 2.2 / LTX Hugging Face Spaces,
  Google Flow 0-credit character & scene keyframes, ElevenLabs Indonesian voiceover, FFmpeg precision
  audio/SFX mixing and max-2-word subtitles, 9:16 hook thumbnails, YouTube Shorts SEO/scheduling, and
  post-publish creator comment engagement toward YPP monetization. Retains full backwards compatibility
  with v2.0 (Google Flow direct video) and v1.0 (pure FFmpeg micro-motion).
---

# Animasi Stickman Automation (9:16 Hybrid Pipeline v3.0)

Workflow otomatisasi hybrid end-to-end untuk memproduksi video animasi stickman vertikal (`9:16`) berbiaya **`0 Kredit`** (atau opsional hemat kredit), siap tayang dengan metadata SEO optimal, jadwal tayang tertarget, dan interaksi komentar awal untuk mendorong algoritma YouTube Shorts menuju monetisasi YPP.

### Tiga Pilihan Mesin Produksi Video (Engine Modes):
* **Mode v3.0 (Rekomendasi Utama — 0 Kredit):** Menggunakan **Wan 2.2** (Hugging Face ZeroGPU) untuk animasi interaksi karakter yang luwes dan ekspresif tanpa audio bawaan yang bising, dikombinasikan dengan keyframe Google Flow `0` kredit.
* **Mode v2.0 (Alternatif Cloud Berbayar Kredit):** Menggunakan direct video generation di **Google Flow** (`Omni 1.2 Flash`, ~65–120 kredit/eps) bila kuota kredit Flow melimpah.
* **Mode v1.0 (Alternatif Offline CPU 0-GPU):** Menggunakan efek kamera gerak dinamis `zoom-in` / `pan` via skrip lokal **FFmpeg** (`build_motion_clip.py`) langsung dari gambar keyframe tanpa koneksi GPU.

## Prasyarat

- **Google Flow** (`https://flow.google.com`) sudah login oleh pengguna di panel browser (memiliki kredit aktif; mode `Image` `Nano Banana 2.1` bernilai `0 kredit`).
- **ElevenLabs** untuk generate 1 file audio narasi Bahasa Indonesia (`.mp3` / `.wav`).
- **Lingkungan Lokal**: Python 3.10+, `ffmpeg` & `ffprobe` (dengan `libass` dan `libx264`), serta paket Python di [requirements.txt](./requirements.txt) (`faster-whisper`, `Pillow`).
- **YouTube Studio** (`https://studio.youtube.com`) sudah login oleh pengguna di panel browser untuk upload, penjadwalan, dan interaksi komentar kreator.

> **Aturan Keamanan & Privasi:** Jangan pernah mengetik email/password pengguna, melewati CAPTCHA, atau membuka menu akun pribadi. Jika halaman terproteksi akun memblokir upload otomatis (`setInputFiles`), minta pengguna memilih file secara langsung di panel browser lalu lanjutkan pengisian metadata.

---

## Ringkasan Tahapan (Step-by-Step)

### Tahap 1 — Konsep Naskah Bebas, Dinamis, & Desain Karakter
1. **Aturan Variasi Naskah & Kebebasan Bagian Tengah (Anti-Template & Anti-Repetitif):**
   - **Hook Pembuka (0–4s):** Wajib tajam dan langsung menyengat masalah utama (*scroll-stopper* 3 detik pertama).
   - **Bagian Tengah (Bebas & Dinamis):** **DILARANG memakai pola kalimat klise yang berulang** antarepisode (seperti *"Pertama pasang muka polos..."* atau *"Lupain tuh X, gak usah banyak gaya..."*). Bebaskan alur cerita di tengah sesuai konteks masalah: bisa berupa dialog panik, aksi refleks konyol, negosiasi absurd, monolog batin dramatis, atau taktik pura-pura amnesia.
   - **Ending & CTA (Detik Akhir):** Akhiri dengan punchline menohok dan pertanyaan kubu/pilihan cepat (mis. pilihan 1 atau 2) untuk memicu perdebatan di kolom komentar.
   - Variasikan lokasi (ruang tamu, dapur, kamar mandi, pasar, mall, parkiran) dan dinamika emosi tokoh.
2. **Panjang Ideal & Struktur (Target 28–36 Detik, 6–7 Scene):**
   - Jaga durasi total ketat di kisaran **28–36 detik** (hasil analisa channel membuktikan Ep #01 `0:38` meraih `95%` APV & `25,8K` views, sedangkan Ep #03–04 berdurasi `0:45–0:47` anjlok APV-nya ke `75–83%` dan `0` komentar).
   - **Hook Universal 50:50 Suami–Istri:** Demografi channel `50,6%` pria & `49,4%` wanita usia `25–44 tahun` (`15,8%` co-view di TV). Kalimat pembuka & judul WAJIB menyentuh konflik rumah tangga universal yang dipahami suami maupun istri di detik ke-1 (hindari istilah niche gaming/terlalu sempit sebagai kalimat pembuka).
   - **CTA Pemancing Komentar Sebelum Detik 30:** Tempatkan pertanyaan kubu/pilihan (`1` atau `2`) sebelum detik ke-30 agar sempat didengar sebelum rata-rata penonton selesai menonton (`~32–36s`).
3. **Ejaan TTS Bersih:** Tulis `"oke"` (bukan `"ok"`), `"hapemu"` / ejaan fonetik alami, dan pakai baris kosong antarkalimat agar ElevenLabs memberi jeda napas alami (hindari tag `[pause]`).
4. **2+ Karakter Konsisten:** Kunci ciri pakaian kontras (mis. *Suami*: kemeja biru muda lengan gulung, dasi gelap miring, celana abu-abu, tas kerja; *Istri*: rambut cepol tinggi, daster kuning mustard).

### Tahap 2 — Referensi Karakter & Keyframe `9:16` (`0 Kredit`) di Google Flow
Ikuti detail UI pada [Panduan Google Flow](./references/google-flow-guide.md):
1. Buka atau buat proyek di `https://flow.google.com`.
2. Di mode **`Image`** (`Nano Banana 2.1`, **`9:16`**, **`x2`**), verifikasi **`0 credits`**. Generate desain karakter polos jika belum ada, lalu simpan varian ber-*headroom* lega ke **`Characters` → `New character` → `Add from project`**.
3. Kembali ke `All media`, ubah `Output count` ke **`x1`**, attach karakter lewat `+` / `Ingredients`, verifikasi tetap **`0 credits`**, lalu generate **1 gambar *start-frame* `9:16` per scene**.
   - **Wajib cantumkan warna pakaian eksplisit** setiap tokoh di setiap prompt dan `bottom 25% clean, mouths closed, no text, no letters`.
   - Pindahkan *draft* yang warnanya bergeser ke **Trash** dan generate ulang (`0` kredit).

### Tahap 3 — Voiceover ElevenLabs, Analisis Durasi, & Kalibrasi SRT Maks 2 Kata
1. Pengguna generate **1 file audio utuh** di ElevenLabs dari `naskah.txt` dan menyimpannya di folder episode.
2. Jalankan analisis audio:
   ```bash
   python ./scripts/analyze_audio.py --audio "<audio.mp3>" --script "<naskah.txt>" --out-dir "<scratch_dir>"
   ```
3. Tentukan batas *scene* tepat di **titik tengah jeda hening `-40dB`** dan hitung *frame* `24 fps`.
   - **Aturan Hemat Kredit (`<= 10s`):** Tarif `Omni 1.2 Flash` (`720p`, `x1`) adalah **`3 kredit/detik`** untuk `3s–10s`, lalu melonjak **2× lipat** (`+6 kredit/detik`) di `11s+`. Hindari *scene* di atas `10` detik!
4. **Kalibrasi Ejaan `words.json`:** Periksa `words.json` hasil `faster-whisper` terhadap `naskah.txt` (perbaiki salah dengar ASR seperti `"menemuin"`, `"jahir"`, dll., dan rapikan awal kata ke ujung jeda `-40dB`) sebelum membuat `.srt`.
5. Bangun `.srt` & `subtitles.json` (**maksimal 2 kata per tampilan**):
   ```bash
   python ./scripts/build_srt.py --words "<calibrated_words.json>" --out-srt "<output.srt>" --out-json "<scratch_dir>/subtitles.json" --max-words 2
   ```

### Tahap 4 — Pembuatan Klip Video (Pilih Engine Sesuai Kebutuhan)
Pilih salah satu dari 3 opsi strategi produksi klip `clips/scene_01.mp4 .. scene_NN.mp4`:

* **Mode v3.0 — Wan 2.2 / LTX Zero-Credit I2V (`0 Kredit` — Rekomendasi Utama):**
  Ikuti [Panduan Wan 2.2 Hugging Face](./references/wan2-2-huggingface-guide.md).
  1. Ambil keyframe `0` kredit dari Google Flow / Imagen.
  2. Buka Space `https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster` (atau Space cadangan `Lightricks/LTX-2-3`).
  3. Upload keyframe, masukkan prompt gerak komedi 2D (contoh: *"Gentle natural 2D cartoon animation of this scene. Woman scolding while placing hands on hips, husband looking down sheepishly, keep stickman lines and colors identical, no morphing, no text"*).
  4. Unduh MP4 hasil render (~35 detik proses). Output murni visual tanpa audio bising, bebas digabungkan dengan sound FX dan dubbing ElevenLabs di Tahap 5.

* **Mode v2.0 — Google Flow `Omni 1.2 Flash` (`~65–120 Kredit / Episode`):**
  Pilih model **`Omni 1.2 Flash`** di mode `Video` → `Frames` (`9:16`, `720p`, **`x1`**).
  * **WAJIB `Omni 1.2 Flash` (JANGAN pakai `Veo 3.1 - Lite`):** Berdasarkan uji produksi nyata, hasil visual & gerakan `Veo 3.1 - Lite` tidak konsisten dengan gaya kartun stickman 2D kita; `Omni 1.2 Flash` menjaga garis, warna baju, dan ekspresi tetap stabil.
  * **Aturan Hemat Kredit (`<= 10s`):** Tarif `Omni 1.2 Flash` adalah **`3 kredit/detik`** untuk `3s–10s` (mis. `5s = 15 kredit`, `8s = 24 kredit`), lalu melonjak **2× lipat** di `11s+`. Selalu jaga durasi klip `<= 10s` (ideal `4s–8s`).
  * Untuk menghemat kuota kredit Flow, padukan 3–5 adegan aksi utama via `Omni 1.2 Flash` dengan 1–2 adegan cutaway/CTA via `build_motion_clip.py` (`0 kredit`).

* **Mode v1.0 — Pure Micro-Motion FFmpeg (`0 Kredit / 0 GPU`):**
  Ubah gambar keyframe `0` kredit menjadi klip gerak kamera dinamis (`zoom-in` / `zoom-out` / `pan` + trek audio hening `48 kHz` stereo) secara instan offline:
  ```bash
  python ./scripts/build_motion_clip.py --image "<keyframe.png>" --duration 3.5 --effect zoom_in --out "<project>/clips/scene_07.mp4"
  ```
  Dapat juga dikombinasikan dengan Mode v3.0 untuk adegan cutaway/transisi singkat.

**QC Visual Wajib:** Buat *contact sheet* `tile=3xN` (awal/tengah/akhir semua klip) dan periksa konsistensi warna pakaian, ketiadaan teks acak, dan keutuhan proporsi tokoh.

### Tahap 5 — Perakitan Video Final, Audio Mixing (`FX` di Bawah Narasi), & Subtitle
Jalankan skrip FFmpeg:
```bash
python ./scripts/build_videos.py \
  --clips-dir "<project>/clips" \
  --audio "<audio.mp3>" \
  --subtitles-json "<scratch_dir>/subtitles.json" \
  --scene-frames "74,95,163,142,157,182,80" \
  --out-dir "<project>" \
  --prefix "<episode_prefix>" \
  --highlights "kata1,kata2,..."
```
Skrip ini otomatis men-trim presisi `24 fps`, menyetarakan level FX mentah tiap klip ke bed **`-41,5 LUFS`** (~25 dB di bawah voiceover) dengan `alimiter`, menerapkan `sidechaincompress` (*auto-ducking*), menormalisasi master ke **`-16 LUFS`**, serta menghasilkan `<prefix>_clean_9x16.mp4` dan `<prefix>_final_9x16.mp4`.

**Validasi:** Cek `ffprobe`, ukur LUFS akhir (`~ -16` s/d `-17 LUFS`), dan inspeksi *strip* 4 frame subtitle untuk memastikan teks di zona aman tanpa menutupi wajah karakter.

### Tahap 6 — Pembuatan Thumbnail `9:16`
1. **Ambil Frame Tajam:** Ekstrak frame dari adegan bukti/konflik utama **pada detik awal yang tenang** (mis. `-ss 0.05`, hindari tengah gerakan goyang agar properti seperti benda/HP tidak *motion blur*).
2. Render thumbnail `1080x1920` (dengan `--top-pct 0.102` agar *badge* aman di Shorts grid `9:16` maupun kartu *preview* horizontal YouTube Studio):
   ```bash
   python ./scripts/build_thumbnail.py \
     --image "<sharp_frame.png>" \
     --badge "DRAMA PASUTRI #05" \
     --line1 "ISTRI MARAH" \
     --line2-prefix "KARENA" \
     --line2-highlight "LENGKUAS" \
     --out "<project>/thumbnail_9x16.png"
   ```
   > **Aturan Seri & Badge Konsisten:** Mulai Episode #04 ke depan, WAJIB gunakan format badge **`DRAMA PASUTRI #NN`** (bukan `TIPS & TRIK`) agar seragam dan memancing daya tarik penonton pasutri 50:50 pria–wanita.
**Validasi:** Buka file PNG hasil akhir dan pastikan tidak ada *blur*, terpotong, atau tabrakan dengan kepala tokoh.

### Tahap 7 — Upload, Penjadwalan Jam Ramai, & SEO YouTube Shorts
Ikuti detail SOP pada [Panduan YouTube Shorts SEO](./references/youtube-shorts-seo.md):
1. Siapkan **Judul Hook** (`< 75` karakter + `#shorts`), **Deskripsi Ringkas** (2 baris + 4–5 hashtag), **`No, it's not made for kids`**, dan **20 Tags Skor Tinggi** (`<= 500` karakter total).
2. Buka `https://studio.youtube.com` (`Create` → `Upload videos`). Jika `setInputFiles` diblokir pada halaman terproteksi akun, minta pengguna memilih video + thumbnail secara manual di panel browser, lalu agen mengisi seluruh metadata di `Details`.
3. **Jadwalkan Jam Tayang Terbaik (WIB):** Pilih **`Schedule`** ke jendela aktif Indonesia: **`11:00 AM` WIB** (istirahat siang), **`18:30 WIB`** (30 menit sebelum *primetime* malam `19:00–21:00 WIB`), atau uji A/B antar-episode dengan jarak sehat minimal 12–18 jam.
4. Verifikasi status `Checks complete. No issues found.`, thumbnail kustom tampil aktif, dan jadwal tayang sesuai.

### Tahap 8 — Interaksi Komentar Kreator Pasca-Tayang & Evaluasi
1. **Catatan Penting Video *Scheduled*:** Saat video masih **`Scheduled`**, kolom komentar YouTube dinonaktifkan. Pasang *pinned comment* **setelah video berstatus `Public`** (bisa lewat tindak lanjut pengguna atau `/schedule`).
2. **Eksekusi Interaksi di Video `Public`:**
   - Posting 1 komentar kreator pancingan (mis. *"Yang pernah mengalami..., absen di bawah 👇😂"*), lalu klik `⋮` → **`Pin`**.
   - Baca komentar penonton asli, beri **Like + Creator Heart**, dan balas secara humoris/hangat yang memicu balasan lanjutan.
   - Biarkan komentar spam emoji massal di tab moderasi `Held for review`.
3. **Evaluasi 48 Jam:** Pantau **`Stayed to watch`** (target `> 75%`), **`Average percentage viewed`** (target `> 90%–100%+`), serta pertumbuhan komentar & subscriber untuk menentukan format episode berikutnya.

---

## Referensi & Contoh Nyata

- [Panduan Mesin Wan 2.2 Hugging Face (0 Kredit)](./references/wan2-2-huggingface-guide.md)
- [Panduan Google Flow (Kredit, Characters, Frames)](./references/google-flow-guide.md)
- [SOP Upload, SEO, Komentar, & Monetisasi YPP](./references/youtube-shorts-seo.md)
- [Template Estafet `EXECUTION_BRIEF.md` (Initiator/QC + Eksekutor)](./references/execution-brief-template.md)
- [Protokol Kolaborasi Dua Arah via GitHub (`BRIDGE_PROTOCOL.md`)](../BRIDGE_PROTOCOL.md)
- [Studi Kasus Episode #01: Handuk Basah di Kasur](./examples/episode-01-handuk-basah.md)
