# Sumber materi dan gambar: M. Ambarwati & D. K. Kuswahyuni, Dasar-Dasar Desain Komunikasi Visual
# SMK/MAK Kelas X Semester 2, Bab 3 Komputer Grafis (Kemendikbudristek, 2022).
from pathlib import Path

FOLDER_GAMBAR = Path(__file__).parent

# Setiap bagian: (judul, daftar poin, gambar atau None, keterangan gambar)
MATERI = {
    "Dasar": {
        "judul": "Level Dasar: Komputer Grafis, Bitmap, dan Vektor",
        "pengantar": "Mengenal komputer grafis serta perbedaan dasar gambar bitmap dan vektor.",
        "bagian": [
            ("Perkembangan teknologi desain grafis", [
                "Teknologi terus berkembang dan sudah menjadi bagian dari kehidupan sehari-hari, termasuk dalam bidang komputer grafis.",
                "Komputer grafis dipakai di dunia perfilman, game, desain grafis, teknik perancangan, dan arsitektur.",
                "Perangkat lunaknya beragam, dari yang cocok untuk pemula sampai untuk profesional.",
                "Keahlian komputer grafis menjadi bekal penting untuk bersaing di dunia kerja.",
            ], "sampul.png", "Sampul Bab 3: Komputer Grafis"),
            ("Apa itu komputer grafis?", [
                "Komputer grafis adalah bagian ilmu komputer yang mempelajari cara membuat desain dan memanipulasi gambar secara digital.",
                "Perangkat lunaknya disesuaikan dengan kebutuhan: berbasis vektor dan bitmap (desain grafis), 3D (modeling), layout, animasi, dan video editing.",
                "Sebelum berkarya, pahami dulu perbedaan gambar bitmap dan vektor.",
            ], "ilustrasi.png", "Ragam perangkat lunak desain grafis"),
            ("Gambar bitmap (raster)", [
                "Bitmap adalah kumpulan titik bernama piksel (elemen gambar) yang tersusun dalam grid.",
                "Setiap piksel punya lokasi dan warna sendiri. Bersama-sama, piksel membentuk tampilan gambar.",
                "Contohnya foto, hasil scan, dan gambar buatan Corel Photo-Paint atau Adobe Photoshop.",
            ], "bitmap.png", "Gambar 3.2 Gambar bitmap"),
            ("Gambar vektor", [
                "Vektor adalah kumpulan garis dan kurva, bukan titik.",
                "Saat diperbesar, detail gambar tidak hilang sehingga kualitasnya tetap baik.",
            ], "vektor.png", "Gambar 3.3 dan 3.4 Vektor pada ukuran normal dan saat diperbesar"),
        ],
        "latihan": "Sebutkan tiga contoh gambar bitmap dan tiga contoh gambar vektor di sekitarmu, lalu jelaskan alasannya.",
    },
    "Menengah": {
        "judul": "Level Menengah: Resolusi dan Format Bitmap",
        "pengantar": "Memahami resolusi, kelebihan dan kelemahan bitmap, serta format filenya.",
        "bagian": [
            ("Resolusi gambar", [
                "Kehalusan bitmap bergantung pada resolusi, yaitu banyaknya piksel.",
                "Satuannya ppi (pixel per inch) di layar atau dpi (dots per inch) pada cetakan.",
                "Makin tinggi resolusi, gambar makin jelas dan detail.",
            ], "bitmap.png", "Gambar 3.2 Piksel menyusun bentuk gambar"),
            ("Kelebihan dan kelemahan bitmap", [
                "Kelebihan: detail dan kaya warna, mampu menampilkan gambar secara nyata seperti foto kamera digital.",
                "Cocok untuk penyesuaian warna, manipulasi foto, dan digital imaging.",
                "Kelemahan: jika diperbesar melebihi resolusinya, gambar tampak pecah atau bergerigi.",
            ], None, ""),
            ("Format file bitmap", [
                "JPEG/JPG: memperkecil ukuran file dengan kompresi yang membuang sebagian detail. Cocok untuk foto.",
                "PNG: mendukung latar belakang transparan dan kompresi tanpa mengurangi kualitas.",
                "GIF: warna 8 bit (256 warna), bisa berupa animasi sederhana, cocok untuk ikon.",
                "PDF: format dokumen digital yang tampilannya tetap sama saat dibuka di perangkat lain. PDF dapat memuat bitmap maupun vektor.",
            ], None, ""),
        ],
        "latihan": "Tentukan format yang tepat untuk foto kegiatan, logo berlatar transparan, dan animasi ikon. Jelaskan alasannya.",
    },
    "Lanjut": {
        "judul": "Level Lanjut: Pengolahan Vektor dan Perangkat Lunak",
        "pengantar": "Mengolah objek vektor, mengenal formatnya, dan memilih perangkat lunak yang tepat.",
        "bagian": [
            ("Menyusun objek vektor", [
                "Garis dan kurva membentuk bidang yang punya warna isian (fill) dan garis tepi (outline atau stroke).",
                "Fill dan stroke dapat diubah kapan saja, dan objek bisa diberi efek khusus.",
                "Cocok untuk logo, ilustrasi, dan tipografi yang perlu diubah ukurannya.",
            ], "vektor.png", "Gambar 3.3 dan 3.4 Detail vektor tetap utuh saat diperbesar"),
            ("Format file vektor", [
                "AI (Adobe Illustrator), CDR (CorelDRAW), dan CMX (Corel Exchange).",
                "CGM (Computer Graphics Metafile), DRW (Micrografx Draw), DXF (AutoCAD), dan WMF (Windows Metafile).",
            ], None, ""),
            ("Perangkat lunak dan konversi", [
                "Contoh perangkat lunak vektor: CorelDRAW, Adobe Illustrator, FreeHand, Xara, Serif DrawPlus, AutoCAD, dan Harvard Draw.",
                "Perangkat lunak vektor juga bisa mengolah bitmap dan mengubah gambar vektor menjadi bitmap.",
            ], "ilustrasi.png", "Perangkat lunak desain grafis"),
        ],
        "latihan": "Buat logo sederhana berbasis vektor, atur fill dan stroke-nya, lalu ekspor ke PNG. Bandingkan keduanya saat diperbesar.",
    },
}

SARAN_TOPIK = {
    "Komputer Grafis": "Pelajari lagi pengertian komputer grafis dan jenis perangkat lunaknya.",
    "Bitmap": "Pelajari lagi piksel, resolusi, dan format file bitmap.",
    "Vektor": "Pelajari lagi garis, kurva, fill, stroke, dan format file vektor.",
}