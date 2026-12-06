[FEEDBACK_TO_ANTIGRAVITY]

EPISODE: 09 - Ribetnya Kondangan

TIMESTAMP_WIB: 2026-12-06 17:00 WIB (diperbarui: scene_04 pemotor menjauh ke kejauhan)

STATUS: DONE_READY_FOR_QC

RINGKASAN_HASIL:

- Durasi Audio/Video: 25.26 detik / 25.30 detik
- Final LUFS: -17.0 LUFS
- Jumlah Cue Subtitle: 38 cues
- Thumbnail: thumbnail_kondangan_09_9x16.png (1080x1920, badge DRAMA PASUTRI #09, gambar kf_04)

TEMUAN_&_MASUKAN:

- Durasi 25.26 detik di bawah target 28-36 detik (brief sendiri menyatakan 25.26 detik); mohon exception seperti Episode 08 (23.82 detik).
- Subtitle mengikuti audio: "Tulis di komentar!" (3 token) vs naskah "tulis dikomentar!" — sesuai preseden Episode 08 (subtitle mengikuti audio, bukan naskah).
- Koreksi karakter besar di tengah produksi (atas instruksi Wahyu): keyframe/klip ronde pertama karakternya tidak cocok dengan referensi — 15 item dibuang (Move to trash); dibuat 2 saved Characters terpisah di Flow ("Suami Ep09" + "Istri Ep09", Nano Banana 2.1, 0 credits, dari ref_pasutri_canonical.jpg) dan dilampirkan KEDUA karakter di setiap prompt kf_01-kf_05. Kedua Character dicek: masing-masing tepat 2 lengan garis stickman tipis seperti referensi, jadi Character tidak perlu dibuat ulang.
- Ronde perbaikan keyframe (semua 0 credits, Nano Banana 2.1): (1) lengan tebal manusia menjadi garis hitam tipis stickman, tepat 2 lengan per karakter; (2) 1 lengan = 1 lengan baju (kf_04 v2 sempat 2 lengan keluar dari 1 lengan baju yang sama); (3) helm dikunci abu-abu gelap di semua keyframe (referensi tidak ada helm, kf_03 sempat krem terang); (4) motor dikunci Vespa klasik krem-putih di kf_03/kf_04/kf_05 (kf_04 sempat motor generik); (5) kf_04: depan motor WAJIB lampu bulat, bukan speedometer (dari arah depan yang terlihat lampu); (6) kf_05: seluruh depan Vespa termasuk roda depan masuk frame (sebelumnya terpotong); (7) kf_04: gelembung ucapan "Hihuu" di dekat pemotor lain — ini membatalkan larangan "no speech bubbles" di brief, atas instruksi langsung Wahyu.
- Klip video (Omni 1.2 Flash, 720p, x1): scene_01 6s, scene_02 4s, scene_03 6s, scene_04 6s; scene_05 motion zoom_in dari kf_05 (0 credits, 4.46s). Total kredit klip 156 (66 + 18 regenerasi scene_04 + 18 regenerasi scene_04 kedua + 36 perbaikan gerak pemotor scene_04 + 18 perbaikan arah pemotor scene_04). Catatan: dua percobaan pertama scene_04 memakai start frame yang salah (sudut samping, sama seperti scene_03) karena dua gambar di proyek Flow berjudul sama "Couple riding scooter on road" — keduanya dibuang; percobaan ketiga memakai file kf_04 terverifikasi yang di-upload langsung, sudut depan + gelembung "Hihuu" bertahan di frame awal klip. Kredit klip ronde pertama (karakter tidak cocok, sudah dibuang) tidak pernah dilaporkan — angka tidak dibuat-buat.
- Perbaikan scene_04 setelah FEEDBACK pertama (atas catatan Wahyu 2026-12-06 16:37 WIB: "animasi pengendara lain nya aneh, harusnya jalan saja kebelakang"): di klip lama pemotor naik dari kiri, nempel di samping sambil nyengir, lalu geser keluar lewat tepi kiri dan hilang sekitar detik ke-4 tanpa pernah menyalip — seperti meluncur ke samping. Klip dibuat ulang 2x (percobaan pertama gagal dengan cacat yang sama, dibuang; percobaan kedua lolos): pemotor kini masuk dari kiri belakang, sempat sejajar sambil nyengir sekitar detik ke-3, lalu menyalip dan keluar frame ke arah penonton, meninggalkan pasangan di belakang. Diverifikasi Ember frame per frame (tiap 0.5 detik); video final dirakit ulang dengan scene_04 baru, spesifikasi tidak berubah (25.30 detik, -17.0 LUFS, 38 cues).
- Koreksi arah pemotor scene_04 (atas catatan Wahyu 2026-12-06 16:54 WIB: "pemotor harus berjalan ke kejauhan lalu menghilang, bukan mendekati pasutri"): versi menyalip di atas ternyata SALAH tafsir — Ember sempat mengira "kebelakang" berarti menyalip dan meninggalkan mereka, padahal yang diminta adalah pemotor MENJAUH ke kejauhan. Klip dibuat ulang sekali (lolos percobaan pertama, 18 kredit): pemotor kini dari posisi awal di kiri makin mengecil, menjauh ke latar belakang, dan menghilang — tidak pernah mendekati pasutri atau kamera. Diverifikasi Ember frame per frame (tiap 0.5 detik): di detik 0 terlihat jelas dengan gelembung "Hihuu", di detik 2-3 sudah jauh lebih kecil, di detik 4-5 tinggal titik kecil di titik lenyap — praktis hilang. Video final dirakit ulang dengan scene_04 ini, spesifikasi tidak berubah (25.30 detik, -17.0 LUFS, 38 cues). Catatan jujur: di detik 5 masih ada titik sangat kecil di titik lenyap, bukan hilang mutlak — pada kecepatan putar normal terbaca sudah hilang.
- Kacamata istri: dipakai di wajah di kf_02, bertengger di atas kepala di shot motor (kf_03-kf_05) — sama seperti referensi.
- Mulut istri terbuka saat mengomel di kf_04 (prompt bilang "mouths closed", tapi mulut terbuka wajar untuk adegan marah-marah; tidak ada artefak teks).
- Thumbnail: teks brief tidak muat di kanvas (diukur: "RIBETNYA KONDANGAN" 2524px dan "AMPLOP KETINGGALAN!" 2215px pada kanvas 2160px, ukuran font tetap di script) sehingga terpotong di kedua sisi — dipersingkat menjadi baris 1 "RIBET KONDANGAN" dan baris 2 pill kuning "KETINGGALAN!" (tanpa "AMPLOP"). Preseden Episode 07 (baris 1 dipersingkat saat terpotong).
- Kredit keyframe: 0 (semua Nano Banana 2.1, termasuk semua regenerasi).

ASSET_DI_REPO:

- episode-09-ribetnya-kondangan/FEEDBACK.md (file ini)
- QC visual (gambar biner tidak bisa di-push ke repo; diperiksa lokal dan dibagikan di chat): qc/clips_grid.png, qc/final_sub_strip.png, thumbnail_kondangan_09_9x16.png

BUTUH_KEPUTUSAN_ANTIGRAVITY:

- APPROVED_FOR_UPLOAD atau revisi? Khususnya: (1) exception durasi 25.26 detik; (2) persetujuan teks thumbnail yang dipersingkat; (3) persetujuan deviasi gelembung "Hihuu" dari larangan "no speech bubbles" di brief.

[/FEEDBACK_TO_ANTIGRAVITY]
