# Panduan Google Flow (`9:16` Stickman Production)

Catatan operasional ini berasal dari pengujian langsung di antarmuka proyek Google Flow (`https://flow.google.com`) selama produksi Episode #01–#04.

---

## 1. Pemilihan Model & Biaya Kredit Video

| Mode | Model | Rasio & Resolusi | Output | Biaya | Status / Rekomendasi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Image** | `Nano Banana 2.1` | `9:16` | `x2` / `x1` | **`0 credits`** | Wajib untuk Karakter & Keyframe |
| **Video** (`Frames`) | **`Omni 1.2 Flash`** | `9:16`, **`720p`** | **`x1`** | **`3 credits/dtk`** (`5s = 15 cr`, `8s = 24 cr`) | **Wajib (Kualitas Paling Konsisten)** |
| **Video** (`Frames`) | `Veo 3.1 - Lite` | `9:16` | `x1` | `10 credits` *(Flat)* | **DILARANG** *(Hasil tidak sesuai gaya stickman)* |

### 📌 Analisis Pemilihan Model:
* **`Omni 1.2 Flash` (Standar Wajib):**  
  * Paling setia mempertahankan gaya garis tipis, proporsi tokoh, warna baju, dan ekspresi komedi 2D stickman.
  * Tarif **`3 credits/detik`** untuk durasi `3s–10s`, lalu melonjak **2× lipat** (`6 credits/dtk`) jika memilih `11s+`. **Selalu setel durasi `<= 10s` (ideal `5s–8s`)!**
* **Model yang Dihindari / Usang:**  
  * `Veo 3.1 - Lite` (lebih murah tetapi hasil visual & gerak sering melenceng dari keyframe stickman — **jangan digunakan**)
  * `Omni 1.1 Flash`, `Veo 3.1 - Fast`, `Veo 3.1 - Quality` (*Leaving Dec 5*)
* **Aturan Penghematan Kredit:**
  * Selalu pastikan resolusi **`720p`** dan jumlah output **`x1`** (bukan `x2` atau `x4`).
  * Manfaatkan kombinasi hybrid: klip aksi utama menggunakan `Omni 1.2 Flash` (`5s–8s`), sedangkan adegan transisi, cutaway statis, atau CTA akhir dapat menggunakan **`scripts/build_motion_clip.py`** (`0 kredit`).

---

## 2. Mengunci Karakter Konsisten (`0 Kredit`)

1. Buka/buat proyek di Google Flow.
2. Di *prompt bar*, pilih Mode **`Image`** (`Nano Banana 2.1`, `9:16`, **`x1`**, verifikasi **`0 credits`**).
3. Generate **1 gambar desain karakter polos** per tokoh di atas latar putih krem bersih:
   * **Suami:** `Character design reference of a male stickman husband, standing full body on a clean plain warm off-white background. Simple hand-drawn stickman cartoon, thin black outlines, soft flat colors, warm illustration style. Big round white head, small dot eyes, slightly messy black hair, thin black stick limbs, white cartoon gloves, wearing a wrinkled light blue rolled-sleeve office shirt, crooked dark navy necktie, dark gray trousers, holding a small brown leather briefcase. Neutral tired expression. Clean centered framing, no text, no letters, no watermark.`
   * **Istri:** `Character design reference of a female stickman wife, standing full body on a clean plain warm off-white background. Simple hand-drawn stickman cartoon, thin black outlines, soft flat colors, warm illustration style. Big round white head, small dot eyes, black hair tied up in a high messy bun, thin black stick limbs, white cartoon gloves, wearing a cozy soft mustard-yellow casual home dress, hands on hips with a sassy dramatic expression. Clean centered framing, no text, no letters, no watermark.`
4. Buka tab **`Characters`** di sidebar kiri → **`New character`** → **`Add from project`**, lalu simpan varian ber-*headroom* lega (mis. `Suami` dan `Istri`).

---

## 3. Generate Keyframe Start-Frame per Scene (`0 Kredit`)

1. Kembali ke `All media`, ubah `Output count` ke **`x1`**, Mode **`Image`**, `9:16`.
2. Attach karakter dari `+` / `Ingredients`.
3. Wajib cantumkan di setiap prompt:
   * **Deskripsi eksplisit warna pakaian setiap tokoh** (mis. `exact soft mustard-yellow casual home dress`, `wrinkled light blue rolled-sleeve office shirt, crooked dark navy tie`) agar warna baju tidak bergeser di adegan baru.
   * **Framing TikTok Safe Zone:** `Subjects framed in the center-upper half, bottom 25% clean.`
   * **Layar HP / Papan Tanda:** Jika ada layar chat atau papan pasar, tambahkan `abstract wavy lines only, no readable letters, no text`.
   * **Penjaga gaya:** `Simple hand-drawn stickman cartoon, thin black outlines, soft flat colors, mouths closed, no text, no letters.`
4. Jika ada keyframe yang warnanya meleset, segera **Move to trash** dan generate ulang (`0 kredit`).

---

## 4. Generate Klip Video via Mode `Frames` & QC Thumbnail

1. Pastikan durasi eksak setiap *scene* sudah diukur dari audio ElevenLabs (`analyze_audio.py`).
2. Di *Settings*, pilih Mode **`Video`**, **`Video type: Frames`**, Model **`Omni 1.2 Flash`**, resolusi **`720p`**, durasi **`5s–8s`** (maks **`10s`**), **`x1`**.
3. Attach keyframe *scene* ke slot **Start frame**, bersihkan sisa prompt/attachment sebelumnya.
4. Gunakan instruksi gerak halus: `Gentle natural 2D cartoon animation of this exact scene. [aksi halus]... Keep characters and colors identical, mouths closed, no speech, no voice, no dialogue, no text.`
5. Klik Generate **1 kali saja** per scene dan tunggu selesai (`Generated video thumbnail`).
6. Unduh seluruh klip via `More options` → `Download` → **`720p Original size`** ke `clips/scene_01.mp4` ... `clips/scene_NN.mp4`.
7. **Frame untuk Thumbnail:** Ekstrak frame tenang di awal klip (`-ss 0.05`) sebelum gerakan cepat dimulai agar objek penting (mis. barang/tangan) bebas *motion blur*.
8. **Jangan sign out** dari Google Flow saat proses generasi masih berjalan.
