---
name: animasi-stickman-automation
description: >-
  End-to-end hybrid automation workflow (v4.0) for producing vertical 9:16 stickman comedy
  Shorts/TikTok videos (DRAMA PASUTRI series) with Google Flow Nano Banana 2.1 (0-credit keyframes)
  and Omni 1.2 Flash video generation, ElevenLabs Indonesian voiceover, FFmpeg precision audio/SFX
  mixing and max-2-word subtitles, 9:16 hook thumbnails (.jpg + .png), YouTube Shorts SEO/scheduling,
  creator comment engagement toward YPP monetization, and two-way GitHub bridge collaboration.
  Includes 0-credit fallback modes via FFmpeg micro-motion (build_motion_clip.py) and Wan 2.2 / LTX ZeroGPU.
---

# Animasi Stickman Automation (9:16 Hybrid Pipeline v4.0)

Workflow otomatisasi hybrid end-to-end untuk memproduksi video animasi stickman vertikal (`9:16`) dengan **Google Flow (`Nano Banana 2.1` `0 kredit` + `Omni 1.2 Flash`)** sebagai jalur utama berstandar visual stabil dan **FFmpeg `build_motion_clip.py` (`0 kredit`)** untuk penghematan kredit, siap tayang dengan metadata SEO optimal, jadwal tayang tertarget, dan interaksi komentar awal menuju monetisasi YPP.

> **Ringkasan Standar Wajib v4.0 (Terbukti di Ep #06–#11):**
> - **Durasi `24–30 detik`** + **Seamless Loop** + **Visual Storytelling on Mute** (judul *Curiosity Gap* + emoji `#shorts`).
> - **Rasio WAJIB `9:16`** di mode Image & Video Google Flow; **2 Character terpisah** (`Suami` bapak-bapak sedikit buncit, `Istri` cemol hitam + daster kuning mustard), **tepat 2 lengan garis stickman tipis**, **figuran wajib stickman**, dan **properti (tas, barang) konsisten** dari awal sampai akhir.
> - **Audio Bersih Narator Tunggal (Anti-Menumpuk):** WAJIB mute/buang suara bicara karakter AI dari klip Flow; hanya suara narator ElevenLabs (+ FX lingkungan non-vokal `-41.5 LUFS`).
> - **Thumbnail & Upload:** Cek nomor episode aktual `#NN`, teks singkat 2–4 kata di `--top-pct 0.102`, wajib simpan **`.jpg` + `.png`**, set **Country `Indonesia`**, **Category `Comedy`**, **Video language `Indonesian`**, **`Not made for kids`**, dan upload **`subs.srt`**.

### Tiga Pilihan Mesin Produksi Video (Engine Modes):
* **Mode Utama — Google Flow (`Nano Banana 2.1` + `Omni 1.2 Flash`):** Jalur produksi resmi berstandar visual paling konsisten. Gunakan **`Omni 1.2 Flash`** (`720p`, `x1`, `<= 10s`), dipadukan dengan `build_motion_clip.py` (`0 kredit`) untuk adegan transisi/cutaway guna menghemat kredit. (**DILARANG** memakai `Veo 3.1 - Lite`).
* **Mode Cadangan Cloud (`0 Kredit`) — Wan 2.2 / LTX ZeroGPU:** Cadangan bila kuota Flow habis (memiliki risiko kuota harian ZeroGPU terbatas dan pergeseran gaya/karakter).
* **Mode Offline (`0 Kredit / 0 GPU`) — Pure FFmpeg Micro-Motion:** Efek kamera gerak `zoom-in` / `pan` (`build_motion_clip.py`) langsung dari keyframe tanpa GPU.

## Prasyarat

- **Google Flow** (`https://flow.google.com`) sudah login oleh pengguna di panel browser (memiliki kredit aktif; mode `Image` `Nano Banana 2.1` bernilai `0 kredit`).
- **ElevenLabs** untuk generate 1 file audio narasi Bahasa Indonesia (`.mp3` / `.wav`).
- **Lingkungan Lokal**: Python 3.10+, `ffmpeg` & `ffprobe` (dengan `libass` dan `libx264`), serta paket Python di [requirements.txt](./requirements.txt) (`faster-whisper`, `Pillow`).
- **YouTube Studio** (`https://studio.youtube.com`) sudah login oleh pengguna di panel browser untuk upload, penjadwalan, dan interaksi komentar kreator.

> **Aturan Keamanan & Privasi:** Jangan pernah mengetik email/password pengguna, melewati CAPTCHA, atau membuka menu akun pribadi. Jika halaman terproteksi akun memblokir upload otomatis (`setInputFiles`), minta pengguna memilih file secara langsung di panel browser lalu lanjutkan pengisian metadata.

---

## Ringkasan Tahapan (Step-by-Step)

### Tahap 1 — Konsep Naskah Viral, Struktur Cerita 6-Langkah, & Desain Karakter
1. **Struktur Cerita 6-Langkah + Seamless Loop (Anti-Template & Anti-Swipe):**
   - **Langkah 1 — Kejutan/Konflik Detik ke-1 (0–1s):** Mulai langsung di hal paling mengejutkan secara visual & suara (tanpa intro/sapaan). Penonton harus langsung *melihat* masalahnya bahkan sebelum mendengar narasinya (*visual storytelling on mute*).
   - **Langkah 2–3 — Taruhan & Eskalasi Masalah:** Jelaskan siapa dan apa taruhannya dalam 1 kalimat singkat, lalu tingkatkan masalahnya secara cepat (*rapid escalation*). Gunakan struktur *recipe* yang terbukti viral, misalnya: *"Di rumah ini ada satu aturan aneh..."* atau *"Trik rahasia suami biar..."* (trik/celah cerdik yang berujung twist).
   - **Langkah 4–5 — Twist & Jawaban di Akhir:** Simpan *twist* tak terduga dan *payoff* jawaban sebagai hadiah di akhir cerita, bukan di awal.
   - **Langkah 6 — Seamless Loop (Wajib untuk Tembus >30K View Gate):** Kalimat terakhir **menyambung kembali ke kalimat pertama** agar penonton mengulang video tanpa sadar (*APV > 100%*). **Hindari** penutup klise *"Tulis di komentar!"* di 2 detik terakhir jika memutus *loop*; alihkan pancingan komentar ke teks layar singkat (~detik 18–20) dan *pinned comment*!
   - Variasikan lokasi (ruang tamu, dapur, kamar mandi, pasar, mall, parkiran, jalan raya) dan dinamika emosi tokoh.
2. **Panjang Ideal & Struktur (Target 24–30 Detik, 5–6 Scene Eskalasi Cepat):**
   - Jaga durasi total ketat di kisaran **24–30 detik** (bukti data channel: Ep #06 `29,8s` meraih `98,2%` APV, Ep #08 `23,9s` tembus `28K+` views, Ep #09 `25,3s` meraih `80,2%` stayed-to-watch & `103,9%` APV replay, jauh mengungguli video `35–47 detik`).
   - **Hook Universal 50:50 Suami–Istri:** Demografi channel `50,6%` pria & `49,4%` wanita usia `25–44 tahun` (`15,8%` co-view di TV). Kalimat pembuka & judul WAJIB menyentuh konflik rumah tangga universal yang dipahami suami maupun istri di detik ke-1 (hindari istilah niche gaming/terlalu sempit sebagai kalimat pembuka).
   - **CTA Pemancing Komentar Lebih Awal (Detik 18–20):** Tempatkan atau perkuat pertanyaan pemancing komentar di sekitar **detik ke-18–20** (mis. saat ekspresi *poker face* suami tampil atau lewat teks layar singkat), jangan hanya di 2 detik terakhir agar penonton sempat memproses pertanyaan sebelum *swipe*.
3. **Ejaan TTS Bersih:** Tulis `"oke"` (bukan `"ok"`), `"hapemu"` / ejaan fonetik alami, dan pakai baris kosong antarkalimat agar ElevenLabs memberi jeda napas alami (hindari tag `[pause]`).
4. **2 Karakter Terpisah & Gaya Simple Kanonik:** Pertahankan gaya stickman simple bersih (terbukti mendorong retensi tinggi): *Suami* bapak-bapak sedikit buncit dengan ekspresi datar *poker face*; *Istri* rambut cepol/cemol hitam tinggi + busana kuning mustard. Keduanya wajib konsisten memakai **tepat 2 lengan garis hitam tipis stickman** (tanpa anomali lengan ketiga/lengan tebal). **Outfit tokoh menyesuaikan latar adegan** lalu dikunci konsisten di semua scene episode tersebut.

### Tahap 2 — Referensi Karakter & Keyframe `9:16` (`0 Kredit`) di Google Flow
Ikuti detail UI pada [Panduan Google Flow](./references/google-flow-guide.md):
1. Buka atau buat proyek di `https://flow.google.com`.
2. Di mode **`Image`**, pilih **`Nano Banana 2.1`**, rasio **`9:16`**, Output count **`x1`** (wajib **`0 credits`**). **Pecah dan simpan 2 karakter terpisah** (1 gambar solo `Suami`, 1 gambar solo `Istri`) ke **`Characters` → `New character` → `Add from project`** sebelum membuat keyframe scene.
3. Di `All media`, tetap pakai **`x1`** (`0 credits`), attach karakter lewat `+` / `Ingredients`, lalu generate **1 gambar *start-frame* `9:16` per scene**.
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
Pilih strategi produksi klip `clips/scene_01.mp4 .. scene_NN.mp4`:

* **Mode Utama — Google Flow `Omni 1.2 Flash` + Hybrid Motion (`~65–120 Kredit / Episode`):**
  Pilih model **`Omni 1.2 Flash`** di mode `Video` → `Frames` (`9:16`, `720p`, **`x1`**).
  * **WAJIB `Omni 1.2 Flash` (DILARANG pakai `Veo 3.1 - Lite`):** Hasil uji produksi membuktikan `Veo 3.1 - Lite` tidak konsisten dengan gaya kartun stickman 2D kita; `Omni 1.2 Flash` menjaga garis, warna baju, dan ekspresi tetap stabil.
  * **Aturan Hemat Kredit (`<= 10s`):** Tarif `Omni 1.2 Flash` adalah **`3 kredit/detik`** untuk `3s–10s` (mis. `5s = 15 kredit`, `8s = 24 kredit`), lalu melonjak **2× lipat** di `11s+`. Selalu jaga durasi klip `<= 10s` (ideal `4s–8s`).
  * **ANTI AUDIO MENUMPUK (WAJIB MULAI EPISODE #12+):** Di setiap prompt video Flow wajib sertakan `mouths closed, no speech, no talking, no voices`. Saat perakitan video, **DILARANG keras membiarkan suara obrolan/gumaman AI dari klip Flow menumpuk dengan narator ElevenLabs** — mute/buang audio klip yang mengandung suara bicara agar audio narator tunggal bersih 100%.
  * Untuk menghemat kuota kredit Flow, padukan 3–5 adegan aksi utama via `Omni 1.2 Flash` dengan 1–2 adegan cutaway/CTA via `build_motion_clip.py` (`0 kredit`).

* **Mode Cadangan (`0 Kredit`) — Wan 2.2 / LTX ZeroGPU I2V:**
  Cadangan opsional bila kredit Flow habis; ikuti [Panduan Wan 2.2 Hugging Face](./references/wan2-2-huggingface-guide.md). Perhatikan risiko antrean/limit kuota harian ZeroGPU dan potensi pergeseran bentuk tokoh.

* **Mode v1.0 — Pure Micro-Motion FFmpeg (`0 Kredit / 0 GPU`):**
  Ubah gambar keyframe `0` kredit menjadi klip gerak kamera dinamis (`zoom-in` / `zoom-out` / `pan` + trek audio hening `48 kHz` stereo) secara instan offline:
  ```bash
  python ./scripts/build_motion_clip.py --image "<keyframe.png>" --duration 3.5 --effect zoom_in --out "<project>/clips/scene_07.mp4"
  ```
  Dapat juga dikombinasikan dengan Mode Utama (`Omni 1.2 Flash`) untuk adegan cutaway/transisi singkat hemat kredit.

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
**Validasi:** Buka file hasil akhir dan pastikan tidak ada *blur*, terpotong, atau tabrakan dengan kepala/tangan tokoh. Simpan juga salinan **`.jpg`** (`1080x1920`, `< 2 MB`) di samping `.png` karena picker thumbnail Shorts YouTube Studio sering menolak `.png` (`invalid format`).

### Tahap 7 — Upload, Penjadwalan Jam Ramai, & SEO YouTube Shorts
Ikuti detail SOP pada [Panduan YouTube Shorts SEO](./references/youtube-shorts-seo.md):
1. Siapkan **Judul Curiosity Gap + Emoji** (`55–75` karakter, mis. membuka celah rasa penasaran *"Alasan..." / "Aturan Aneh..."* + `😭😂 #shorts` agar kuat di pencarian & browse; hindari judul yang hanya menamai topik tanpa rasa ingin tahu), **Deskripsi Ringkas** (2 baris + 4–5 hashtag), **`No, it's not made for kids`**, dan **17–20 Tags Skor Tinggi** (`<= 500` karakter total).
2. Buka `https://studio.youtube.com` (`Create` → `Upload videos`). Jika `setInputFiles` diblokir pada halaman terproteksi akun, minta pengguna memilih video + thumbnail (`.jpg`) secara manual di panel browser, lalu agen mengisi seluruh metadata di `Details`. **Wajib set Video language (`Indonesian`) dan upload file `subs.srt`** di tab Subtitles agar YouTube memahami topik video secara akurat.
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
