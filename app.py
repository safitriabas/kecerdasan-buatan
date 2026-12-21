import html

import pandas as pd
import streamlit as st

import db
from materi import FOLDER_GAMBAR, MATERI, SARAN_TOPIK
from model import DATA_PATH, MODEL_PATH, predict_level, train_and_save

st.set_page_config(page_title="PikselKurva", page_icon="🎨", layout="wide")
S = st.session_state
OPSI = ["A", "B", "C", "D"]
LEMAH = 60
LEVEL = {"Rendah": "Dasar", "Sedang": "Menengah", "Tinggi": "Lanjut"}
WARNA = {"Rendah": "#E5484D", "Sedang": "#F5A524", "Tinggi": "#21A66E"}
KET = {
    "Rendah": "Kamu masih perlu memperkuat dasar-dasarnya.",
    "Sedang": "Kamu sudah paham dasarnya, tinggal memperkuat beberapa topik.",
    "Tinggi": "Pemahamanmu sudah kuat.",
}
# Level materi yang direkomendasikan per kategori. Daftar kosong = terkunci.
REKOMENDASI = {
    "Rendah": ["Dasar", "Menengah", "Lanjut"],
    "Sedang": ["Menengah", "Lanjut"],
    "Tinggi": [],
}

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap');
html,body,[class*="css"],.stApp{font-family:'Plus Jakarta Sans',sans-serif}
.block-container{max-width:1180px;padding-top:2rem}
h1,h2,h3,h4{letter-spacing:-.02em;font-weight:800;color:#1A1A2E}
.hero{font-size:3rem;line-height:1.1}
.pill{display:inline-block;padding:.3rem .9rem;border-radius:999px;font-size:.75rem;font-weight:700;background:#ECEAFF;color:#5B4CF0}
.pill.o{background:#FFEBDF;color:#FF7A3D}.pill.k{background:#FFF4DC;color:#1A1A2E}.pill.g{background:#E3F6EE;color:#21A66E}
.kartu{background:#fff;border:1px solid #EDE8E0;border-radius:20px;padding:1.4rem 1.6rem;margin-bottom:1rem}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:20px;background:#fff;border-color:#EDE8E0}
.seg{display:flex;gap:6px;margin:0 0 1rem}.seg i{flex:1;height:6px;border-radius:9px;background:#E8E2D9}
.seg i.d{background:#21A66E}.seg i.c{background:#5B4CF0}
.stButton>button{border-radius:12px;font-weight:700;padding:.55rem 1.3rem;border:1px solid #E8E2D9}
.stButton>button[kind="primary"]{background:#5B4CF0;border:0;color:#fff}
.stButton>button:disabled{background:#B5AEF8;color:#fff;border:0}
div[role="radiogroup"]>label{background:#fff;border:1px solid #E8E2D9;border-radius:16px;padding:.9rem 1.1rem;width:100%;margin-bottom:.6rem}
div[role="radiogroup"]>label:has(input:checked){border-color:#5B4CF0;background:#ECEAFF}
.bar{height:9px;border-radius:9px;background:#E8E2D9;overflow:hidden}.bar b{display:block;height:100%;border-radius:9px}
.baris{display:flex;align-items:center;gap:1rem;margin:.9rem 0}.baris span{flex:0 0 30%}.baris .bar{flex:1}
.baris em{flex:0 0 3rem;font-style:normal;font-weight:800;text-align:right}
.mini{flex:1;border-radius:16px;padding:1rem 1.2rem}.mini small{display:block;color:#6B6B80}.mini b{font-size:2rem}
@media(max-width:768px){
.hero{font-size:2rem}
.block-container{padding:1rem .8rem}
div[style*="display:flex"]{flex-wrap:wrap !important}
div[style*="display:flex"]>div{min-width:200px;flex:1 1 200px}
.baris{flex-wrap:wrap}
.baris span{flex:0 0 100%}
.baris em{flex:0 0 auto}
}
</style>"""


def H(x):
    st.markdown(x, unsafe_allow_html=True)


def pergi(k):
    st.switch_page(P[k])


@st.cache_data
def muat_soal():
    return pd.read_excel(DATA_PATH, sheet_name="Kunci_soal", header=14, nrows=10).to_dict("records")


@st.cache_resource
def siapkan_model():
    if not MODEL_PATH.exists():
        train_and_save()
    return True


def hitung(soal, jawab):
    jml, ok, salah = {}, {}, []
    for s in soal:
        t = s["Topik"]
        jml[t] = jml.get(t, 0) + 1
        if jawab[s["No"]] == s["Kunci"]:
            ok[t] = ok.get(t, 0) + 1
        else:
            salah.append(s)
    skor = {t: round(ok.get(t, 0) / jml[t] * 100) for t in jml}
    return dict(skor=skor, ok=ok, jml=jml, salah=salah, benar=sum(ok.values()), jawab=dict(jawab))


def kirim(soal):
    h = hitung(soal, S.jawab)
    h["total"] = h["benar"] * 10
    h["kategori"], h["level"] = predict_level(
        h["skor"]["Komputer Grafis"], h["skor"]["Bitmap"], h["skor"]["Vektor"]
    )
    h["tersimpan"] = False
    try:
        db.simpan_hasil(S.user["username"], h)
        h["tersimpan"] = True
    except Exception:
        pass
    S.hasil = h


def ulang():
    for k in list(S.keys()):
        if k != "user":
            del S[k]
    pergi("kuis")


def keluar():
    for k in list(S.keys()):
        del S[k]
    st.rerun()


def halaman_masuk():
    H('<span class="pill">PIKSELKURVA</span><h1>Masuk untuk mulai belajar</h1>'
      '<p>Hasil kuismu disimpan di akun, jadi riwayat belajarmu tidak hilang.</p>')
    _, tengah, _ = st.columns([1, 1.6, 1])
    galat = "Tidak bisa terhubung ke penyimpanan data. Coba lagi sebentar lagi."
    with tengah:
        t_masuk, t_daftar = st.tabs(["Masuk", "Daftar"])
        with t_masuk:
            with st.form("f_masuk"):
                u = st.text_input("Username")
                p = st.text_input("Kata sandi", type="password")
                ok = st.form_submit_button("Masuk", type="primary", width="stretch")
            if ok:
                try:
                    user = db.masuk(u, p)
                except Exception as e:
                    st.error(galat)
                    st.caption(f"Detail teknis: {type(e).__name__}: {str(e)[:300]}")
                else:
                    if user:
                        S.user = user
                        st.rerun()
                    st.error("Username atau kata sandi salah.")
        with t_daftar:
            with st.form("f_daftar"):
                nama = st.text_input("Nama atau panggilan")
                u2 = st.text_input("Username (huruf kecil, angka, garis bawah)")
                p2 = st.text_input("Kata sandi (minimal 6 karakter)", type="password")
                ok2 = st.form_submit_button("Buat akun", type="primary", width="stretch")
            if ok2:
                try:
                    user, pesan = db.daftar(u2, nama, p2)
                except Exception as e:
                    st.error(galat)
                    st.caption(f"Detail teknis: {type(e).__name__}: {str(e)[:300]}")
                else:
                    if user:
                        S.user = user
                        st.rerun()
                    st.error(pesan)


def svg_bitmap():
    r = "".join(
        f'<rect x="{x*18}" y="{y*18}" width="18" height="18" fill="#5B4CF0" opacity="{.35 + ((x*3 + y*5) % 4) * .2:.2f}"/>'
        for x in range(7) for y in range(7) if abs(x - 3) + abs(y - 3) <= 4
    )
    return f'<svg viewBox="0 0 126 126" width="150">{r}</svg>'


def svg_vektor():
    h = "".join(
        f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="#fff" stroke="#1A1A2E"/>'
        for x, y in [(63, 13), (13, 63), (113, 63), (63, 113)]
    )
    return (f'<svg viewBox="0 0 126 126" width="150"><circle cx="63" cy="63" r="50" fill="#FF7A3D" '
            f'stroke="#1A1A2E" stroke-dasharray="4 3"/>{h}</svg>')


def beranda():
    a, b = st.columns([1.1, 1])
    with a:
        H('<span class="pill">DDKV · KELAS X SMK · KOMPUTER GRAFIS</span>'
          '<h1 class="hero">Belajar Bitmap &amp; Vektor yang menyesuaikan kamu</h1>')
        st.write("Kerjakan kuis singkat, lalu biarkan sistem membaca tingkat pemahamanmu dengan "
                 "kecerdasan buatan. Materi dan latihan berikutnya disusun sesuai kebutuhanmu, "
                 "bukan sama rata untuk semua orang.")
        if st.button("Mulai kuis", type="primary"):
            pergi("kuis")
        H('<p style="margin-top:1.5rem"><b style="font-size:2rem">3</b> topik materi &nbsp;·&nbsp; '
          '<b style="font-size:2rem">10</b> soal pilihan ganda &nbsp;·&nbsp; '
          '<b style="font-size:2rem">3</b> tingkat pemahaman</p>')
    with b:
        kotak = lambda bg, svg, tag, cls, tx: (
            f'<div style="flex:1;background:{bg};border-radius:18px;padding:1.2rem;text-align:center">'
            f'{svg}<br><span class="pill {cls}">{tag}</span><p>{tx}</p></div>')
        H('<div class="kartu" style="display:flex;gap:1rem">'
          + kotak("#ECEAFF", svg_bitmap(), "BITMAP", "", "Tersusun dari kotak-kotak piksel. Zoom, dan tepinya bergerigi.")
          + kotak("#FFEBDF", svg_vektor(), "VEKTOR", "o", "Dibentuk dari titik dan kurva matematis. Zoom, tetap tajam.")
          + "</div>")
    langkah = [
        ("01", "Pelajari materi", "Baca penjelasan tentang bitmap dan vektor.", "#ECEAFF"),
        ("02", "Kerjakan kuis", "10 soal pilihan ganda, 4 pilihan jawaban tiap soal.", "#FFEBDF"),
        ("03", "Prediksi AI", "Decision Tree membaca nilai tiap topik.", "#FFF4DC"),
        ("04", "Dapat rekomendasi", "Materi dan saran belajar sesuai hasilmu.", "#E3F6EE"),
    ]
    st.subheader("Alur belajarmu")
    H('<div style="display:flex;gap:1rem">' + "".join(
        f'<div style="flex:1;background:{c};border-radius:20px;padding:1.4rem"><b>{n}</b><h4>{j}</h4><p>{d}</p></div>'
        for n, j, d, c in langkah) + "</div>")


def materi():
    S.setdefault("lv", "Dasar")
    H('<span class="pill">MATERI</span><h1>Materi Pembelajaran</h1>')
    disarankan = REKOMENDASI[S.hasil["kategori"]] if S.get("hasil") else []
    kiri, kanan = st.columns([1, 2.4])
    with kiri:
        with st.container(border=True):
            st.caption("Daftar materi (✓ = disarankan untukmu)")
            for lv in MATERI:
                tanda = "✓ " if lv in disarankan else ""
                if st.button(f"{tanda}{MATERI[lv]['judul']}", key=f"m_{lv}", width="stretch",
                             type="primary" if S.lv == lv else "secondary"):
                    S.lv = lv
                    st.rerun()
    m = MATERI[S.lv]
    with kanan:
        H(f'<div class="kartu"><h3>{m["judul"]}</h3><p>{m["pengantar"]}</p></div>')
        for judul, poin, gambar, ket in m["bagian"]:
            with st.container(border=True):
                H(f'<h4>{judul}</h4><ul>' + "".join(f"<li>{p}</li>" for p in poin) + "</ul>")
                if gambar:
                    lebar = 340 if gambar == "sampul.png" else 560
                    st.image(str(FOLDER_GAMBAR / gambar), caption=ket, width=lebar)
        st.info(f"**Latihan:** {m['latihan']}")
        st.caption("Sumber: Ambarwati & Kuswahyuni, Dasar-Dasar DKV SMK/MAK Kelas X Semester 2 (Kemendikbudristek, 2022).")
        if st.button("Lanjut ke Kuis", type="primary"):
            pergi("kuis")


def kuis():
    soal = muat_soal()
    S.setdefault("jawab", {})
    S.setdefault("no", 1)
    n = S.no
    s = soal[n - 1]
    H(f'<span class="pill o">KUIS EVALUASI · 10 SOAL PILIHAN GANDA</span><h1>Soal {n} dari 10</h1>')
    kiri, kanan = st.columns([2.3, 1])
    with kiri:
        seg = "".join(f'<i class="{"c" if i == n else "d" if i in S.jawab else ""}"></i>' for i in range(1, 11))
        with st.container(border=True):
            H(f'<div class="seg">{seg}</div><span class="pill">{s["Topik"].upper()}</span>'
              f'<h3 style="margin:1rem 0">{s["Pertanyaan"]}</h3>')
            pil = st.radio("Jawaban", OPSI, key=f"r{n}", label_visibility="collapsed",
                           index=OPSI.index(S.jawab[n]) if n in S.jawab else None,
                           format_func=lambda h: f"{h}.  {s['Opsi ' + h]}")
            if pil:
                S.jawab[n] = pil
            a, b = st.columns(2)
            if n > 1 and a.button("← Sebelumnya"):
                S.no = n - 1
                st.rerun()
            if n < 10 and b.button("Soal berikutnya →", type="primary"):
                S.no = n + 1
                st.rerun()
    with kanan:
        css = ""
        with st.container(border=True):
            st.caption("Navigasi soal")
            for r in range(2):
                cols = st.columns(5)
                for c in range(5):
                    i = r * 5 + c + 1
                    with cols[c]:
                        with st.container(key=f"nav{i}"):
                            if st.button(str(i), key=f"go{i}"):
                                S.no = i
                                st.rerun()
                    bg, fg = (("#5B4CF0", "#fff") if i == n else
                              ("#E3F6EE", "#21A66E") if i in S.jawab else ("#F4F0E9", "#6B6B80"))
                    css += f".st-key-nav{i} button{{background:{bg};color:{fg};border:0;width:100%}}"
            st.html(f"<style>{css}</style>")
            st.write(f"🟢 Sudah dijawab ({len(S.jawab)})  \n🟣 Sedang dikerjakan  \n⚪ Belum dijawab ({10 - len(S.jawab)})")
            if st.button("Kirim Jawaban", type="primary", disabled=len(S.jawab) < 10, width="stretch"):
                kirim(soal)
                pergi("hasil")


def perlu_kuis():
    st.info("Kerjakan kuis dulu untuk melihat halaman ini.")
    if st.button("Ke halaman kuis", type="primary"):
        pergi("kuis")


def hasil():
    h = S.get("hasil")
    if not h:
        return perlu_kuis()
    w = WARNA[h["kategori"]]
    ring = (f'<svg viewBox="0 0 180 180" width="200"><circle cx="90" cy="90" r="70" fill="none" stroke="#E8E2D9" stroke-width="14"/>'
            f'<circle cx="90" cy="90" r="70" fill="none" stroke="{w}" stroke-width="14" stroke-linecap="round" '
            f'stroke-dasharray="{440 * h["total"] / 100:.0f} 440" transform="rotate(-90 90 90)"/>'
            f'<text x="90" y="98" text-anchor="middle" font-size="44" font-weight="800" fill="#1A1A2E">{h["total"]}</text>'
            f'<text x="90" y="122" text-anchor="middle" font-size="13" fill="#6B6B80">dari 100</text></svg>')
    H('<span class="pill k">HASIL EVALUASI</span><h1>Kuis selesai, ini hasilmu</h1>')
    if h.get("tersimpan"):
        st.caption("✅ Hasil tersimpan di akunmu. Lihat semua hasilmu di halaman Riwayat.")
    else:
        st.warning("Hasil belum bisa disimpan ke akun karena koneksi ke penyimpanan data bermasalah.")
    kiri, kanan = st.columns([1, 1.7])
    with kiri:
        H(f'<div class="kartu" style="text-align:center">{ring}<p><b>Benar {h["benar"]} dari 10 soal</b></p>'
          f'<div class="mini" style="background:#FFF4DC"><small>PREDIKSI TINGKAT PEMAHAMAN</small>'
          f'<b>{h["kategori"].upper()}</b></div><p>{KET[h["kategori"]]}</p></div>')
    with kanan:
        baris = ""
        for t, v in h["skor"].items():
            c = WARNA["Tinggi"] if v == 100 else WARNA["Sedang"] if v >= LEMAH else WARNA["Rendah"]
            baris += (f'<div class="baris"><span>{t}</span><div class="bar"><b style="width:{v}%;background:{c}"></b></div>'
                      f'<em>{h["ok"].get(t, 0)}/{h["jml"][t]}</em></div>')
        H(f'<div class="kartu"><h3>Hasil per topik</h3>{baris}</div>')
        kotak = [("Nilai Pengenalan", "Komputer Grafis", "#ECEAFF"), ("Nilai Bitmap", "Bitmap", "#FFEBDF"),
                 ("Nilai Vektor", "Vektor", "#FAF7F2")]
        mini = "".join(f'<div class="mini" style="background:{bg}"><small>{lb}</small><b>{h["skor"][t]}</b></div>'
                       for lb, t, bg in kotak)
        H(f'<div class="kartu"><h3>Data yang dibaca Decision Tree</h3><div style="display:flex;gap:1rem">{mini}</div>'
          f'<p style="color:#6B6B80;margin-top:1rem">Identitas pengguna tidak dipakai dalam prediksi. '
          f'Hasil dikelompokkan menjadi Rendah, Sedang, atau Tinggi.</p></div>')
    if h["salah"]:
        with st.expander(f"Lihat {len(h['salah'])} soal yang salah"):
            for s in h["salah"]:
                p, k = h["jawab"][s["No"]], s["Kunci"]
                st.write(f"**{s['No']}. {s['Pertanyaan']}**  \nJawabanmu: {p}. {s['Opsi ' + p]}  \n"
                         f"Jawaban benar: {k}. {s['Opsi ' + k]}")
    a, b, _ = st.columns([1, 1.6, 3])
    if a.button("Ulangi kuis"):
        ulang()
    if b.button("Lihat rekomendasi belajar →", type="primary"):
        pergi("rekomendasi")


def rekomendasi():
    h = S.get("hasil")
    if not h:
        return perlu_kuis()
    kat = h["kategori"]
    wajib = REKOMENDASI[kat]
    H(f'<span class="pill g">REKOMENDASI PEMBELAJARAN</span><h1>Langkah belajar untukmu</h1>'
      f'<p>Kategori hasil prediksi kamu: <b>{kat}</b>.</p>')
    if not wajib:
        st.success("🔒 Rekomendasi terkunci. Nilaimu sudah tinggi, artinya kamu sudah memahami materi yang ada.")
        for lv in MATERI:
            with st.container(border=True):
                st.markdown(f"🔒 **{MATERI[lv]['judul']}**")
                st.button("Terkunci", key=f"kunci_{lv}", disabled=True)
    else:
        st.write(f"Pelajari {len(wajib)} level berikut secara berurutan:")
        for i, lv in enumerate(wajib, 1):
            with st.container(border=True):
                st.markdown(f"**{i}. {MATERI[lv]['judul']}**  \n{MATERI[lv]['pengantar']}")
                st.markdown(f"*Latihan:* {MATERI[lv]['latihan']}")
                if st.button("Buka materi", key=f"bk_{lv}", type="primary"):
                    S.lv = lv
                    pergi("materi")
        lemah = [t for t, v in h["skor"].items() if v < LEMAH]
        if lemah:
            st.subheader("Topik yang perlu diperhatikan")
            for t in lemah:
                st.write(f"- **{t}** ({h['ok'].get(t, 0)} dari {h['jml'][t]} benar). {SARAN_TOPIK[t]}")
    a, b, _ = st.columns([1, 1.4, 3])
    if a.button("Ulangi kuis"):
        ulang()
    if b.button("Kembali ke Beranda"):
        pergi("beranda")


def riwayat():
    u = S.user
    H(f'<span class="pill g">RIWAYAT</span><h1>Halo, {html.escape(u["nama"])}</h1>')
    try:
        data = db.riwayat(u["username"])
    except Exception:
        st.error("Riwayat belum bisa dimuat. Coba muat ulang halaman.")
        data = []
    if not data:
        st.info("Belum ada hasil tersimpan. Kerjakan kuis dulu, nanti hasilnya muncul di sini.")
        if st.button("Mulai kuis", type="primary"):
            pergi("kuis")
    else:
        df = pd.DataFrame(data)
        c1, c2, c3 = st.columns(3)
        c1.metric("Kuis dikerjakan", len(df))
        c2.metric("Skor terakhir", int(df.iloc[0]["total"]))
        c3.metric("Kategori terakhir", df.iloc[0]["kategori"])
        if len(df) > 1:
            st.write("**Perkembangan skor** (kiri = paling lama)")
            st.line_chart(df["total"].iloc[::-1].reset_index(drop=True), y_label="Skor")
        waktu = pd.to_datetime(df["waktu"], utc=True, format="ISO8601").dt.tz_convert("Asia/Makassar")
        tabel = pd.DataFrame({
            "Waktu (WITA)": waktu.dt.strftime("%d-%m-%Y %H:%M"),
            "Skor": df["total"], "Benar": df["benar"], "Kategori": df["kategori"], "Level": df["level"],
            "Pengenalan": df["skor_kg"], "Bitmap": df["skor_bitmap"], "Vektor": df["skor_vektor"],
        })
        st.dataframe(tabel, hide_index=True, width="stretch")
    if st.button("Keluar dari akun"):
        keluar()


P = {
    "beranda": st.Page(beranda, title="Beranda", url_path="beranda", default=True),
    "materi": st.Page(materi, title="Materi", url_path="materi"),
    "kuis": st.Page(kuis, title="Kuis", url_path="kuis"),
    "hasil": st.Page(hasil, title="Hasil", url_path="hasil"),
    "rekomendasi": st.Page(rekomendasi, title="Rekomendasi", url_path="rekomendasi"),
    "riwayat": st.Page(riwayat, title="Riwayat", url_path="riwayat"),
}
siapkan_model()
st.html(CSS)
if "user" not in S:
    halaman_masuk()
    st.stop()
pg = st.navigation(list(P.values()), position="top")
pg.run()