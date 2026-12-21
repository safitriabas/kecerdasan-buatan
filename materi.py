# Sumber materi dan gambar: M. Ambarwati & D. K. Kuswahyuni, Dasar-Dasar Desain Komunikasi Visual
# SMK/MAK Kelas X Semester 2, Bab 3 Komputer Grafis (Kemendikbudristek, 2022).
from pathlib import Path

FOLDER_GAMBAR = Path(__file__).parent

# Setiap bagian: (judul, daftar poin, gambar atau None, keterangan gambar)
MATERI = {'Dasar': {'judul': 'Level Dasar: Komputer Grafis, Bitmap, dan Vektor',
           'pengantar': 'Mengenal komputer grafis serta perbedaan dasar gambar bitmap dan vektor.',
           'bagian': [('Perkembangan teknologi desain grafis',
                       ['Kehidupan sehari-hari kita tidak lepas dari teknologi. Seiring perkembangan zaman, '
                        'kemajuannya makin pesat, salah satunya di bidang komputer grafis.',
                        'Komputer grafis sangat dibutuhkan di dunia perfilman, desain grafis, dan game. '
                        'Pemakaiannya tidak hanya di teknik informatika, tetapi juga teknik perancangan, '
                        'arsitektur, dan bidang lain.',
                        'Perangkat lunak desain tersedia untuk komputer maupun ponsel, mulai dari tingkat '
                        'pemula sampai profesional.',
                        'Persaingan kerja menuntut keahlian khusus. Menguasai komputer grafis berarti mampu '
                        'membuat desain grafis dengan baik.'],
                       'sampul.png',
                       'Sampul Bab 3: Komputer Grafis'),
                      ('Apa itu komputer grafis?',
                       ['Komputer grafis adalah bagian dari ilmu komputer yang mempelajari cara membuat '
                        'desain dan memanipulasi gambar secara digital.',
                        'Perangkat lunak berbasis vektor dan bitmap dipakai untuk desain grafis, misalnya '
                        'membuat poster atau mengolah foto.',
                        'Perangkat lunak 3D dipakai untuk modeling, yaitu membuat objek tiga dimensi.',
                        'Perangkat lunak layout dipakai untuk menata teks dan gambar, misalnya pada majalah '
                        'atau buku.',
                        'Perangkat lunak animasi membuat gambar bergerak, sedangkan perangkat lunak video '
                        'editing mengolah rekaman video.',
                        'Sebelum membuat karya, kamu perlu memahami dulu apa itu gambar bitmap dan vektor.'],
                       'ilustrasi.png',
                       'Ragam perangkat lunak desain grafis'),
                      ('Gambar bitmap (raster)',
                       ['Bitmap, disebut juga raster, adalah kumpulan titik berupa piksel (elemen gambar) '
                        'dalam suatu grid.',
                        'Setiap piksel memiliki lokasi dan warna sendiri. Secara keseluruhan, piksel-piksel '
                        'itu membentuk sebuah gambar.',
                        'Contohnya foto dari kamera, hasil scan, dan gambar yang diolah dengan Corel '
                        'Photo-Paint atau Adobe Photoshop.',
                        'Jika diperbesar terus, kotak-kotak pikselnya akan terlihat dan tepi gambar tampak '
                        'bergerigi.'],
                       'bitmap.png',
                       'Gambar 3.2 Gambar bitmap'),
                      ('Gambar vektor',
                       ['Vektor adalah kumpulan garis dan kurva, berbeda dengan bitmap yang tersusun dari '
                        'titik.',
                        'Garis-garis membentuk kurva atau bidang yang dapat diberi warna isian dan garis '
                        'tepi.',
                        'Saat diperbesar, detailnya tidak hilang dan kualitasnya tetap baik. Perhatikan '
                        'gambar penari dan pembesaran wajahnya.',
                        'Contoh pemakaiannya: logo, ikon, ilustrasi datar, dan tipografi.'],
                       'vektor.png',
                       'Gambar 3.3 dan 3.4 Vektor pada ukuran normal dan saat diperbesar'),
                      ('Tambahan: perbandingan bitmap dan vektor',
                       ['Penyusun: bitmap dari piksel, vektor dari garis dan kurva.',
                        'Saat diperbesar: bitmap bisa pecah, vektor tetap tajam.',
                        'Paling cocok: bitmap untuk foto, vektor untuk logo dan ilustrasi.',
                        'Ukuran file: bitmap membesar mengikuti jumlah piksel, vektor mengikuti kerumitan '
                        'objek.'],
                       None,
                       ''),
                      ('Rangkuman',
                       ['Komputer grafis mempelajari pembuatan dan manipulasi gambar secara digital.',
                        'Ada dua jenis gambar digital utama: bitmap (piksel) dan vektor (garis dan kurva).'],
                       None,
                       '')],
           'latihan': 'Sebutkan tiga contoh gambar bitmap dan tiga contoh gambar vektor di sekitarmu, lalu '
                      'jelaskan alasannya.'},
 'Menengah': {'judul': 'Level Menengah: Resolusi dan Format Bitmap',
              'pengantar': 'Memahami resolusi, kelebihan dan kelemahan bitmap, serta format filenya.',
              'bagian': [('Resolusi gambar',
                          ['Kehalusan bitmap bergantung pada resolusi, yaitu banyaknya piksel.',
                           'Satuannya ppi (pixel per inch) di layar atau dpi (dots per inch) pada cetakan.',
                           'Makin tinggi resolusi, gambar makin jelas dan detail.'],
                          'bitmap.png',
                          'Gambar 3.2 Piksel menyusun bentuk gambar'),
                         ('Kelebihan dan kelemahan bitmap',
                          ['Kelebihan: detail dan kaya warna, mampu menampilkan gambar secara nyata seperti '
                           'foto kamera digital.',
                           'Cocok untuk penyesuaian warna, manipulasi foto, dan digital imaging.',
                           'Kelemahan: jika diperbesar melebihi resolusinya, gambar tampak pecah atau '
                           'bergerigi.'],
                          None,
                          ''),
                         ('Format file bitmap',
                          ['JPEG/JPG: memperkecil ukuran file dengan kompresi yang membuang sebagian detail. '
                           'Cocok untuk foto.',
                           'PNG: mendukung latar belakang transparan dan kompresi tanpa mengurangi kualitas.',
                           'GIF: warna 8 bit (256 warna), bisa berupa animasi sederhana, cocok untuk ikon.',
                           'PDF: format dokumen digital yang tampilannya tetap sama saat dibuka di perangkat '
                           'lain. PDF dapat memuat bitmap maupun vektor.'],
                          None,
                          ''),
                         ('Tambahan: contoh resolusi',
                          ['Gambar 1920 × 1080 piksel memiliki 2.073.600 piksel.',
                           'Untuk cetak, umumnya dipakai sekitar 300 ppi. Foto selebar 3.000 piksel dapat '
                           'dicetak selebar kira-kira 10 inci (25 cm).',
                           'Memperbesar ukuran gambar kecil tidak menambah detail asli, sehingga hasilnya '
                           'tampak buram.'],
                          None,
                          ''),
                         ('Rangkuman',
                          ['Resolusi menentukan kehalusan bitmap.',
                           'Pilih JPEG untuk foto, PNG untuk latar transparan, GIF untuk animasi sederhana, '
                           'dan PDF untuk dokumen.'],
                          None,
                          '')],
              'latihan': 'Tentukan format yang tepat untuk foto kegiatan, logo berlatar transparan, dan '
                         'animasi ikon. Jelaskan alasannya.'},
 'Lanjut': {'judul': 'Level Lanjut: Pengolahan Vektor dan Perangkat Lunak',
            'pengantar': 'Mengolah objek vektor, mengenal formatnya, dan memilih perangkat lunak yang tepat.',
            'bagian': [('Menyusun objek vektor',
                        ['Garis dan kurva membentuk bidang yang punya warna isian (fill) dan garis tepi '
                         '(outline atau stroke).',
                         'Fill dan stroke dapat diubah kapan saja, dan objek bisa diberi efek khusus.',
                         'Cocok untuk logo, ilustrasi, dan tipografi yang perlu diubah ukurannya.'],
                        'vektor.png',
                        'Gambar 3.3 dan 3.4 Detail vektor tetap utuh saat diperbesar'),
                       ('Format file vektor',
                        ['AI (Adobe Illustrator), CDR (CorelDRAW), dan CMX (Corel Exchange).',
                         'CGM (Computer Graphics Metafile), DRW (Micrografx Draw), DXF (AutoCAD), dan WMF '
                         '(Windows Metafile).'],
                        None,
                        ''),
                       ('Perangkat lunak dan konversi',
                        ['Contoh perangkat lunak vektor: CorelDRAW, Adobe Illustrator, FreeHand, Xara, Serif '
                         'DrawPlus, AutoCAD, dan Harvard Draw.',
                         'Perangkat lunak vektor juga bisa mengolah bitmap dan mengubah gambar vektor '
                         'menjadi bitmap.'],
                        'ilustrasi.png',
                        'Perangkat lunak desain grafis'),
                       ('Kelebihan gambar vektor',
                        ['Mampu menggambarkan bentuk dan warna dengan baik serta dapat diberi berbagai efek '
                         'khusus.',
                         'Hasilnya bisa disimpan sebagai vektor maupun bitmap dalam waktu singkat, dengan '
                         'kualitas yang dapat ditentukan sendiri.',
                         'Ukurannya dapat diubah untuk kartu nama sampai baliho tanpa pecah.'],
                        None,
                        ''),
                       ('Tambahan: memilih perangkat lunak',
                        ['Logo sekolah: gunakan CorelDRAW atau Adobe Illustrator (vektor).',
                         'Retouch foto: gunakan Adobe Photoshop atau Corel Photo-Paint (bitmap).',
                         'Denah bangunan: gunakan AutoCAD.',
                         'Di ponsel: Canva untuk desain cepat, ibis Paint X untuk menggambar.'],
                        None,
                        ''),
                       ('Rangkuman',
                        ['Objek vektor diatur lewat fill dan stroke.',
                         'Pilih format dan perangkat lunak sesuai tujuan karya.'],
                        None,
                        '')],
            'latihan': 'Buat logo sederhana berbasis vektor, atur fill dan stroke-nya, lalu ekspor ke PNG. '
                       'Bandingkan keduanya saat diperbesar.'}}

SARAN_TOPIK = {
    "Komputer Grafis": "Pelajari lagi pengertian komputer grafis dan jenis perangkat lunaknya.",
    "Bitmap": "Pelajari lagi piksel, resolusi, dan format file bitmap.",
    "Vektor": "Pelajari lagi garis, kurva, fill, stroke, dan format file vektor.",
}