# Studi Kasus Episode #01: Handuk Basah di Kasur

Referensi nyata hasil eksekusi penuh workflow **Animasi Stickman Automation** beserta hasil metrik awal dan jadwal lanjutan seri.

* **Channel:** `@stickmaaan101`
* **Video URL:** `https://youtube.com/shorts/ESc_EZtLs0s`
* **Durasi Final:** `37,21 detik` (`893 frames` @ `24 fps`, `720x1280`, `H.264/AAC`)
* **Total Kredit Google Flow:** `120 kredit` (`0` kredit untuk 2 karakter + 7 keyframe gambar; `120` kredit untuk 7 klip video `Omni 1.2 Flash` `720p` `x1`)

---

## 1. Naskah Final (7 Scene)

```text
Jika kamu pulang kerja, lalu istrimu marah-marah, karena kamu naruh handuk basah di kasur, ini yang harus kamu lakuin.

Pertama, jangan pernah bilang, "nanti juga kering sendiri." Itu tiket resmi tidur di teras.

Kedua, langsung ambil handuk itu dengan wajah penuh dosa, seolah habis mecahin barang keramat.

Ketiga, cepat jemur di luar, lalu langsung cuci piring biar dia bingung mau ngomel apa.

Terakhir, tutup dengan pertanyaan sakti: "Mau dibeliin bakso atau kopi?" Dijamin damai.

Mau coba? Tulis pendapatmu di kolom komentar.
```

---

## 2. Pemetaan Durasi Audio vs Panjang Klip Flow

| Scene | Rentang Audio (detik) | Durasi Audio | Frame (`24fps`) | Klip Flow (`Omni 1.2 Flash`) | Kredit |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | `0.000 -> 3.083` | `3.08s` | `74` | `4s` | `12` |
| 2 | `3.083 -> 7.042` | `3.96s` | `95` | `4s` | `12` |
| 3 | `7.042 -> 13.833` | `6.79s` | `163` | `7s` | `21` |
| 4 | `13.833 -> 19.750` | `5.92s` | `142` | `6s` | `18` |
| 5 | `19.750 -> 26.292` | `6.54s` | `157` | `7s` | `21` |
| 6 | `26.292 -> 33.875` | `7.58s` | `182` | `8s` | `24` |
| 7 | `33.875 -> 37.208` | `3.33s` | `80` | `4s` | `12` |
| **Total** | `0.000 -> 37.208` | **`37.21s`** | **`893`** | **7 Klip** | **`120`** |

---

## 3. Pencampuran Audio & Subtitle

* **Subtitle:** `48` *cue* `.srt`, masing-masing maksimal `2` kata, dirakit menjadi `.ass` (`Segoe UI Black`, ukuran `54`, `MarginV=285`, sorotan kuning `#FFD83B` pada kata kunci).
* **Audio Mix:**
  * Level FX mentah tiap klip Flow (`-21,4` hingga `-39,7 LUFS`) diseimbangkan ke bed `-41,5 LUFS` (~25 dB di bawah narasi), dibatasi puncak dengan `alimiter=limit=0.125`, diberi *fade* tepi `25 ms`, dan di-*ducking* otomatis (`sidechaincompress`) oleh narasi ElevenLabs (`-17,8 LUFS` → `+1,3 dB`).
  * Master akhir dinormalisasi dengan `loudnorm` menjadi **`-16,9 LUFS`** (`LRA: 4,0 LU`).

---

## 4. Thumbnail, SEO, & Metrik Performa Awal (7 Jam 16 Menit)

* **Thumbnail (`1080x1920`):** Frame Scene 2 (`t=1.5s`) + badge `TIPS & TRIK #01` + headline `ISTRI MARAH` / `KARENA [HANDUK]`.
  * *Catatan perbaikan Ep #02 & #03:* Posisi badge diturunkan sedikit ke `--top-pct 0.102` agar tidak terpotong pada kartu preview horizontal dashboard YouTube Studio, dan frame sumber diambil di `t=0.05s` agar bebas *motion blur*.
* **Metrik Terpantau (`Nov 30, 2026 · 01:10 AM – 08:26 AM WIB`):**
  * **Views:** `6,9K` (`4K` engaged views, naik dari `20` views video lama)
  * **Stayed to watch:** `79,5%` vs **Swiped away:** `20,5%`
  * **Average percentage viewed:** `95,7%` (`42,8` jam tayang)
  * **Subscribers baru:** `+16` (`176` → `192`)
  * **Likes & Komentar:** `137` likes, `2` komentar awal (lalu diberi *Like + Creator Heart + Balasan* + dipasang *Pinned Comment* pancingan).

---

## 5. Perbandingan Produksi 3 Episode Pertama (`390` dari `1.050` Kredit Awal)

| Episode | Tema & Lokasi | Durasi | Kredit Flow | Jadwal Tayang (WIB) |
| :--- | :--- | :---: | :---: | :--- |
| **#01** (`ESc_EZtLs0s`) | Handuk basah di kasur *(Rumah)* | `37,21s` | `120` | `30 Nov 2026 · 01:11` (`Public`) |
| **#02** (`WcndS-bkqto`) | Chat panjang dibalas "OK" *(Rumah)* | `36,20s` | `120` | `30 Nov 2026 · 11:00` (`Scheduled`) |
| **#03** (`DfD8jmzWWmU`) | Lengkuas dikira jahe *(Pasar — Sarkas Parah)* | `46,30s` | `150` | `01 Des 2026 · 18:30` (`Scheduled`) |
