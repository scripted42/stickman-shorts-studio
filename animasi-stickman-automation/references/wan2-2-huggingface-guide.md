# Panduan Mesin Animasi Wan 2.2 & Hugging Face Spaces (0 Kredit)

Panduan teknis resmi penggunaan generator video gratis ZeroGPU Hugging Face untuk menganimasikan keyframe 2D stickman tanpa memotong kredit Google Flow.

---

## 1. Mengapa Wan 2.2 Dipilih sebagai Mesin v3.0?

Dari hasil pengujian komparasi langsung antara berbagai model open-source I2V:
1. **Bahasa Tubuh & Emosi Paling "Relate":**
   Wan 2.2 menghasilkan dinamika interaksi komedi rumah tangga yang sangat hidup (misal: suami melangkah pasrah, istri bertolak pinggang sambil mengomel ekspresif).
2. **Karakter Murni Visual (Zero Audio Clutter):**
   Wan 2.2 adalah model difusi visual murni tanpa audio bawaan. Tidak ada noise atau suara bising aneh dari model, sehingga 100% bersih untuk digabungkan dengan Voiceover ElevenLabs, Sound FX milidetik, dan BGM di `build_videos.py`.
3. **Gratis 100% (ZeroGPU):**
   Tidak memerlukan sewa GPU berbayar atau langganan cloud.

---

## 2. Parameter & Spesifikasi Space

### Rekomendasi Utama: Wan 2.2 Fast (AOTI 4-step LoRA)
* **URL Space:** `https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster`
* **Arsitektur:** Wan 2.2 I2V (14B) terkuantisasi FP8 dengan Lightning LoRA
* **Resolusi Asli:** `480×832` (vertikal 9:16 otomatis terjaga dari gambar input)
* **Frame Rate:** `16 fps` (diperhalus / disinkronkan ke 24 fps di tahap assembly)
* **Kecepatan Render:** **~30–45 detik** per klip
* **Inference Steps:** `4` s/d `6` steps

### Rekomendasi Alternatif: Lightricks LTX-2.3 (High-Res 1024p)
* **URL Space:** `https://huggingface.co/spaces/Lightricks/LTX-2-3`
* **Resolusi Asli:** `1024×1536` @ 24 fps
* **Kecepatan Render:** ~45–55 detik
* **Karakteristik:** Sangat tajam, patuh pada prompt `"mouth closed"`, cocok untuk adegan di mana karakter tidak boleh membuka mulut sama sekali.

---

## 3. Formula Prompt I2V Stickman untuk Wan 2.2

Saat mengunggah keyframe 9:16 ke Wan 2.2 Space, gunakan struktur prompt berikut:

```text
Gentle natural 2D cartoon animation of this scene. [DESKRIPSI GERAKAN SPESIFIK], keep stickman lines and colors identical, no morphing, no realistic style, no text.
```

### Contoh Prompt per Tipe Adegan:
* **Adegan Istri Mengomel:**
  `"Gentle natural 2D cartoon animation of this scene. Woman scolding while placing hands on hips, husband looking down sheepishly, keep stickman lines and colors identical, no morphing, no text."`
* **Adegan Suami Panik / Kaget:**
  `"Gentle natural 2D cartoon animation of this scene. Husband reacting with slight startled head motion and shivering hands, sweat drops, keep stickman lines and colors identical, no text."`
* **Adegan Pamer Solusi / Memegang Benda:**
  `"Gentle natural 2D cartoon animation of this scene. Character lifting hand to show the item proudly, subtle head nod, keep stickman 2D vector style identical, no text."`

---

## 4. Alur Kerja (Workflow) Produksi dengan Wan 2.2

```mermaid
flowchart TD
    A["Google Flow (Mode Image, 0 Kredit)<br/>Generate Keyframe 9:16"] --> B["Stage Gambar ke browser_sandbox/uploads/"]
    B --> C["Hugging Face Space Wan 2.2 Fast<br/>Upload + Prompt Stickman (Gratis)"]
    C --> D["Download MP4 (480x832 / 16fps)"]
    D --> E["Pipeline FFmpeg build_videos.py<br/>Upscale 1080x1920 + Resample 24fps<br/>+ VO ElevenLabs + SFX + BGM Ducking"]
    E --> F["Video Final Shorts 9:16 Siap Upload"]
```

---

## 5. Tips Penanganan di Browser Subagent

1. **Aturan Cross-Domain Upload:**
   Folder `browser_sandbox/uploads/` otomatis dibersihkan saat berganti domain. Jika berpindah dari Google Flow ke Hugging Face, pastikan file keyframe di-copy ulang ke direktori uploads sebelum memanggil tool subagent.
2. **Koneksi / Antrean ZeroGPU:**
   Bila antrean ZeroGPU di Space utama sedang padat (> 2 menit), alihkan generasi ke Space cadangan `Lightricks/LTX-2-3` atau gunakan micro-motion script `build_motion_clip.py` untuk adegan transisi.
