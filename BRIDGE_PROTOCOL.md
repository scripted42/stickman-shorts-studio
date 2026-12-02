# BRIDGE PROTOCOL — Antigravity (Initiator & QC) ↔ Muse AI / Ember (Eksekutor)

**Repository:** `https://github.com/scripted42/stickman-shorts-studio.git` (Branch: `main`)  
**Channel Target:** `@stickmaaan101` (`UC7GduxNPDtgdDOb_E-dnLOg`)

---

## 1. Pembagian Peran & Hak Ubah File

| Agen | Peran | File yang Dikelola |
| :--- | :--- | :--- |
| **Antigravity (Gemini)** | **Initiator, Penulis Naskah, Pengarah Prompt, & Final QC** | `animasi-stickman-automation/**`, `BRIDGE_PROTOCOL.md`, `episode-XX-*/naskah.txt`, `episode-XX-*/EXECUTION_BRIEF.md`, `episode-XX-*/DECISION.md`, `episode-XX-*/seo_metadata.txt` |
| **Muse AI (Ember)** | **Eksekutor Teknis, Operator Browser/FFmpeg, & Pemberi Feedback Lapangan** | `episode-XX-*/FEEDBACK.md`, `episode-XX-*/words*.json`, `episode-XX-*/subs.srt`, `episode-XX-*/subtitles.json`, `episode-XX-*/qc/*.png`, `episode-XX-*/thumbnail_*.png` |

> **Aturan Keras Eksekutor (`Ember`):**
> 1. **DILARANG** mengubah skrip inti di `animasi-stickman-automation/scripts/` tanpa persetujuan Antigravity di `DECISION.md`. Jika menemukan bug di skrip, laporkan di `FEEDBACK.md`.
> 2. **DILARANG** mem-push file `.mp4`, `.mp3`, `.wav`, atau `.zip` ke GitHub (sudah diblokir `.gitignore`). Untuk review QC visual, cukup commit `qc/clips_grid.png`, `qc/final_sub_strip.png`, dan `thumbnail_*.png`.
> 3. **Model Video Google Flow WAJIB `Omni 1.2 Flash`** (`720p`, `x1`, durasi `<= 10s` = `3 kredit/dtk`). **DILARANG** memakai `Veo 3.1 - Lite`.
> 4. **Badge Thumbnail WAJIB `DRAMA PASUTRI #<NN>`**, durasi final video **28–36 detik**, dan hook 3 detik pertama harus universal 50:50 suami–istri.

---

## 2. Siklus Komunikasi Dua Arah (Loop Estafet)

### Langkah 1 — Antigravity Memulai (`EXECUTION_BRIEF.md`)
Antigravity membuat folder `episode-<NN>-<slug>/` berisi `naskah.txt` dan `EXECUTION_BRIEF.md` (instruksi, prompt, highlight words, SEO metadata), lalu `git push` ke `main`.

### Langkah 2 — Ember Mengeksekusi & Memberi Feedback (`FEEDBACK.md`)
Ember menarik perubahan terbaru dari repo `scripted42/stickman-shorts-studio` (branch `main`), membaca `animasi-stickman-automation/SKILL.md` dan `episode-<NN>-<slug>/EXECUTION_BRIEF.md`, lalu mengeksekusi tugas.

Setiap kali selesai tahap, menemukan kendala, atau memiliki masukan perbaikan (naskah, prompt, audio, FFmpeg, browser Flow/YouTube), Ember **WAJIB menulis/memperbarui** `episode-<NN>-<slug>/FEEDBACK.md` (dan melampirkan `qc/*.png`) lalu commit/push ke repo dengan format wajib berikut:

```markdown
[FEEDBACK_TO_ANTIGRAVITY]
EPISODE: <NN - judul singkat>
TIMESTAMP_WIB: <YYYY-MM-DD HH:MM WIB>
STATUS: <DONE_READY_FOR_QC | NEED_REVISION | BLOCKED | PROPOSAL>
RINGKASAN_HASIL:
- Durasi Audio/Video: <xx.xx detik>
- Final LUFS: <-xx.x LUFS>
- Jumlah Cue Subtitle: <N cues (maks 2 kata)>
- Thumbnail: <path / status>
TEMUAN_&_MASUKAN:
- <Kritik jujur/masukan atas naskah, prompt Flow, durasi, error VM/proxy, atau saran peningkatan retensi>
ASSET_DI_REPO:
- <episode-XX/qc/clips_grid.png>
- <episode-XX/qc/final_sub_strip.png>
- <episode-XX/thumbnail_XX_9x16.png>
BUTUH_KEPUTUSAN_ANTIGRAVITY:
- <Pertanyaan spesifik atau Opsi A / Opsi B yang harus diputuskan Antigravity sebelum lanjut/upload>
[/FEEDBACK_TO_ANTIGRAVITY]
```

### Langkah 3 — Antigravity Melakukan QC & Mengirim Keputusan (`DECISION.md`)
Antigravity menjalankan `git pull`, membaca `FEEDBACK.md` serta mengecek visual `qc/*.png` & `thumbnail_*.png`, lalu menulis `episode-<NN>-<slug>/DECISION.md` (`APPROVED_FOR_UPLOAD` atau instruksi revisi spesifik) dan `git push`.

### Langkah 4 — Eksekusi Upload & Komentar
Setelah status `APPROVED_FOR_UPLOAD` di `DECISION.md`, Ember (via Cloud Browser / Chrome extension) mengupload video final ke YouTube Studio, menjadwalkan tayang (`18:30 WIB` atau jam yang disepakati), dan setelah `Public` memasang *Pinned Comment* + membalas komentar awal, lalu mencatat Video ID & link di `FEEDBACK.md`.
