"""Materi pembelajaran adaptif Dasar-Dasar DKV, dikelompokkan per level."""

MATERI = {
    "Dasar": {
        "judul": "Level Dasar: Mengenal Konsep Grafis Digital",
        "pengantar": "Kita mulai dari pengertian dan ciri utama tiap jenis gambar digital.",
        "bagian": [
            ("Apa itu komputer grafis?", [
                "Ilmu yang mempelajari cara membuat dan memanipulasi gambar secara digital.",
                "Hasilnya dipakai untuk logo, poster, foto, ilustrasi, hingga animasi.",
            ]),
            ("Gambar bitmap", [
                "Tersusun dari titik-titik kecil bernama piksel; disebut juga gambar raster.",
                "Bagus untuk foto karena detail warnanya kaya.",
                "Jika diperbesar berlebihan, gambar tampak pecah atau buram.",
                "Resolusi dinyatakan dalam DPI atau PPI.",
                "Contoh format: JPG, PNG, GIF, BMP. PNG mendukung latar belakang transparan.",
            ]),
            ("Gambar vektor", [
                "Dibentuk dari garis, titik, kurva, dan bentuk geometris yang dihitung secara matematis.",
                "Dapat diperbesar tanpa kehilangan ketajaman.",
                "Cocok untuk logo, ikon, dan ilustrasi.",
                "Contoh format: AI, CDR, SVG, EPS, DXF.",
            ]),
        ],
        "latihan": "Sebutkan 3 contoh benda yang lebih cocok dibuat sebagai bitmap dan 3 yang lebih cocok sebagai vektor.",
    },
    "Menengah": {
        "judul": "Level Menengah: Membandingkan Bitmap dan Vektor",
        "pengantar": "Kamu sudah paham dasarnya. Sekarang kita bandingkan keduanya dan pilih yang tepat.",
        "bagian": [
            ("Perbandingan bitmap vs vektor", [
                "Bitmap: bergantung resolusi, ukuran file naik seiring jumlah piksel, ideal untuk foto.",
                "Vektor: tidak bergantung resolusi, ukuran file umumnya kecil, ideal untuk logo dan ikon.",
                "Mengubah ukuran bitmap bisa menurunkan kualitas; vektor tidak.",
            ]),
            ("Resolusi dan kebutuhan output", [
                "Tampilan layar umumnya cukup dengan sekitar 72 PPI.",
                "Cetak berkualitas baik umumnya membutuhkan sekitar 300 DPI.",
                "Piksel yang sedikit tidak bisa 'dipaksa' tajam saat dicetak besar.",
            ]),
            ("Memilih format file", [
                "JPG: kompresi lossy, ukuran kecil, cocok untuk foto, tanpa transparansi.",
                "PNG: lossless dan mendukung transparansi, cocok untuk logo web dan tangkapan layar.",
                "GIF: terbatas 256 warna, bisa animasi sederhana.",
                "SVG/AI/CDR: format vektor yang tetap dapat diedit.",
            ]),
        ],
        "latihan": "Sebuah logo akan dipakai untuk kartu nama dan baliho. Format dan jenis grafis apa yang kamu pilih, dan mengapa?",
    },
    "Lanjut": {
        "judul": "Level Lanjut: Penerapan dan Alur Kerja Desainer",
        "pengantar": "Kamu sudah kuat di konsep. Saatnya menerapkannya pada kasus desain nyata.",
        "bagian": [
            ("Mode warna", [
                "RGB untuk media layar; CMYK untuk media cetak.",
                "Warna RGB yang sangat cerah bisa bergeser saat dicetak dalam CMYK.",
            ]),
            ("Kombinasi bitmap dan vektor", [
                "Desain nyata sering memadukan foto (bitmap) dengan teks dan bentuk (vektor).",
                "Pertahankan elemen vektor agar tetap tajam saat ukuran media berubah.",
                "Hati-hati dengan resampling: memperbesar bitmap tidak menambah detail asli.",
            ]),
            ("Alur kerja produksi", [
                "Buat logo dalam vektor, lalu ekspor ke PNG atau JPG sesuai kebutuhan media.",
                "Simpan file master dalam format vektor yang dapat diedit.",
                "Sesuaikan ekspor dengan tujuan: web (PPI rendah, file kecil) atau cetak (resolusi tinggi).",
            ]),
        ],
        "latihan": "Rancang alur kerja untuk satu identitas visual (logo, poster, dan banner web): jenis grafis, format, dan resolusi tiap output.",
    },
}

# Saran penguatan untuk topik yang skornya di bawah batas
SARAN_TOPIK = {
    "Komputer Grafis": "Ulangi pengertian komputer grafis dan fungsinya dalam desain.",
    "Bitmap": "Ulangi konsep piksel, resolusi (DPI/PPI), karakteristik bitmap, dan format yang mendukung transparansi.",
    "Vektor": "Ulangi unsur pembentuk vektor, kelebihannya dibanding bitmap, dan format file vektor.",
}


def get_materi(level):
    return MATERI[level]