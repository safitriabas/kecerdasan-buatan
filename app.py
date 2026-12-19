import time

import pandas as pd
import streamlit as st

from materi import SARAN_TOPIK, get_materi
from model import DATA_PATH, MODEL_PATH, predict_level, train_and_save

BATAS_TOPIK_LEMAH = 60
OPSI = ["A", "B", "C", "D"]

st.set_page_config(page_title="ADAPTIF DKV", page_icon="🎨")


@st.cache_data
def muat_soal():
    df = pd.read_excel(DATA_PATH, sheet_name="Kunci_soal", header=14, nrows=10)
    return df.to_dict("records")


@st.cache_resource
def siapkan_model():
    if not MODEL_PATH.exists():
        train_and_save()
    return True


def nilai(soal, jawaban):
    """Hitung skor per topik (0-100) dan daftar soal yang salah."""
    benar, jumlah, salah = {}, {}, []
    for s in soal:
        t = s["Topik"]
        jumlah[t] = jumlah.get(t, 0) + 1
        if jawaban[s["No"]] == s["Kunci"]:
            benar[t] = benar.get(t, 0) + 1
        else:
            salah.append(s)
    skor = {t: round(benar.get(t, 0) / jumlah[t] * 100) for t in jumlah}
    total = round(sum(benar.values()) / len(soal) * 100)
    return skor, total, salah


def halaman_mulai():
    st.write(
        "Kerjakan 10 soal pilihan ganda Dasar-Dasar DKV. Berdasarkan skor per topik, "
        "sistem akan memprediksi level materi yang paling cocok."
    )
    if st.button("Mulai latihan", type="primary"):
        st.session_state["mulai"] = time.time()
        st.rerun()


def halaman_soal(soal):
    with st.form("form_soal"):
        jawaban = {}
        for s in soal:
            jawaban[s["No"]] = st.radio(
                f"{s['No']}. {s['Pertanyaan']}",
                OPSI,
                index=None,
                format_func=lambda h, s=s: f"{h}. {s['Opsi ' + h]}",
                key=f"soal_{s['No']}",
            )
        kirim = st.form_submit_button("Kirim jawaban", type="primary")

    if kirim:
        if any(v is None for v in jawaban.values()):
            st.warning("Masih ada soal yang belum dijawab.")
            return
        detik = time.time() - st.session_state["mulai"]
        waktu = max(1, round(detik / 60))  # hanya informasi, tidak dipakai model
        skor, total, salah = nilai(soal, jawaban)
        kategori, level = predict_level(
            skor["Komputer Grafis"], skor["Bitmap"], skor["Vektor"]
        )
        st.session_state["hasil"] = dict(
            skor=skor, total=total, salah=salah, waktu=waktu,
            kategori=kategori, level=level, jawaban=jawaban,
        )
        st.rerun()


def halaman_hasil():
    h = st.session_state["hasil"]
    st.subheader("Hasil evaluasi")
    c1, c2, c3 = st.columns(3)
    c1.metric("Skor total", h["total"])
    c2.metric("Waktu", f"{h['waktu']} menit")
    c3.metric("Kategori (prediksi)", h["kategori"])

    st.write("**Skor per topik**")
    st.bar_chart(pd.Series(h["skor"], name="Skor"), y_label="Skor")

    lemah = [t for t, v in h["skor"].items() if v < BATAS_TOPIK_LEMAH]
    if lemah:
        st.write("**Topik yang perlu diperkuat**")
        for t in lemah:
            st.write(f"- **{t}** ({h['skor'][t]}): {SARAN_TOPIK[t]}")

    if h["salah"]:
        with st.expander(f"Lihat {len(h['salah'])} soal yang salah"):
            for s in h["salah"]:
                pilih, kunci = h["jawaban"][s["No"]], s["Kunci"]
                st.write(
                    f"**{s['No']}. {s['Pertanyaan']}**  \n"
                    f"Jawabanmu: {pilih}. {s['Opsi ' + pilih]}  \n"
                    f"Jawaban benar: {kunci}. {s['Opsi ' + kunci]}"
                )

    m = get_materi(h["level"])
    st.divider()
    st.subheader(m["judul"])
    st.write(m["pengantar"])
    for judul, poin in m["bagian"]:
        with st.expander(judul, expanded=True):
            for p in poin:
                st.write(f"- {p}")
    st.info(f"**Latihan:** {m['latihan']}")

    if st.button("Ulangi latihan"):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()


st.title("🎨 ADAPTIF DKV")
st.caption("Pembelajaran adaptif Dasar-Dasar DKV dengan Decision Tree")

siapkan_model()
soal = muat_soal()

if "hasil" in st.session_state:
    halaman_hasil()
elif "mulai" in st.session_state:
    halaman_soal(soal)
else:
    halaman_mulai()