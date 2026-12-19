"""Penyimpanan akun dan riwayat hasil kuis.

Online (Streamlit Cloud): Supabase lewat REST API, data permanen.
Lokal (tanpa secrets): SQLite di file lokal.db, hanya untuk uji coba di laptop.
"""
import hashlib
import hmac
import re
import secrets
import sqlite3
from pathlib import Path

import requests
import streamlit as st

LOKAL = Path(__file__).parent / "lokal.db"
ITERASI = 200_000
TIMEOUT = 15
KOLOM_RIWAYAT = "waktu,benar,total,kategori,level,skor_kg,skor_bitmap,skor_vektor"


# ---------- konfigurasi ----------
def _supabase():
    try:
        s = st.secrets["supabase"]
        return s["url"].rstrip("/"), s["key"]
    except Exception:
        return None


def pakai_supabase():
    return _supabase() is not None


def _req(metode, tabel, headers=None, **kw):
    url, key = _supabase()
    h = {"apikey": key}
    if not key.startswith("sb_"):  # kunci lama berbentuk JWT
        h["Authorization"] = f"Bearer {key}"
    h.update(headers or {})
    r = requests.request(metode, f"{url}/rest/v1/{tabel}", headers=h, timeout=TIMEOUT, **kw)
    r.raise_for_status()
    return r


def _sql(query, args=(), ambil=False):
    c = sqlite3.connect(LOKAL)
    try:
        c.execute("create table if not exists pengguna (username text primary key, nama text, sandi text)")
        c.execute(
            "create table if not exists hasil (id integer primary key autoincrement, username text, "
            "waktu text default (datetime('now')), benar int, total int, kategori text, level text, "
            "skor_kg int, skor_bitmap int, skor_vektor int)"
        )
        cur = c.execute(query, args)
        rows = cur.fetchall() if ambil else None
        names = [d[0] for d in cur.description] if ambil else None
        c.commit()
        return [dict(zip(names, r)) for r in rows] if ambil else None
    finally:
        c.close()


# ---------- kata sandi ----------
def _hash(sandi, garam=None):
    garam = garam or secrets.token_hex(16)
    h = hashlib.pbkdf2_hmac("sha256", sandi.encode(), bytes.fromhex(garam), ITERASI).hex()
    return f"{garam}${h}"


def _cocok(sandi, tersimpan):
    garam = tersimpan.split("$", 1)[0]
    return hmac.compare_digest(_hash(sandi, garam), tersimpan)


# ---------- akun ----------
def _ambil(username):
    if pakai_supabase():
        d = _req("GET", "pengguna", params={"username": f"eq.{username}",
                                            "select": "username,nama,sandi"}).json()
        return d[0] if d else None
    d = _sql("select username,nama,sandi from pengguna where username=?", (username,), ambil=True)
    return d[0] if d else None


def daftar(username, nama, sandi):
    """Mengembalikan (data_pengguna, pesan). data_pengguna None jika gagal."""
    username, nama = (username or "").strip().lower(), (nama or "").strip()
    if not nama or len(nama) > 40:
        return None, "Nama wajib diisi (maksimal 40 karakter)."
    if not re.fullmatch(r"[a-z0-9_]{3,20}", username):
        return None, "Username 3-20 karakter: huruf kecil, angka, atau garis bawah."
    if len(sandi or "") < 6:
        return None, "Kata sandi minimal 6 karakter."
    if _ambil(username):
        return None, "Username sudah dipakai, coba yang lain."
    rec = {"username": username, "nama": nama, "sandi": _hash(sandi)}
    if pakai_supabase():
        _req("POST", "pengguna", json=rec, headers={"Prefer": "return=minimal"})
    else:
        _sql("insert into pengguna (username,nama,sandi) values (?,?,?)",
             (rec["username"], rec["nama"], rec["sandi"]))
    return {"username": username, "nama": nama}, "Akun dibuat."


def masuk(username, sandi):
    """Mengembalikan data pengguna jika cocok, selain itu None."""
    u = _ambil((username or "").strip().lower())
    if u and _cocok(sandi or "", u["sandi"]):
        return {"username": u["username"], "nama": u["nama"]}
    return None


# ---------- hasil kuis ----------
def simpan_hasil(username, h):
    rec = {
        "username": username, "benar": h["benar"], "total": h["total"],
        "kategori": h["kategori"], "level": h["level"],
        "skor_kg": h["skor"]["Komputer Grafis"], "skor_bitmap": h["skor"]["Bitmap"],
        "skor_vektor": h["skor"]["Vektor"],
    }
    if pakai_supabase():
        _req("POST", "hasil", json=rec, headers={"Prefer": "return=minimal"})
    else:
        _sql("insert into hasil (username,benar,total,kategori,level,skor_kg,skor_bitmap,skor_vektor) "
             "values (:username,:benar,:total,:kategori,:level,:skor_kg,:skor_bitmap,:skor_vektor)", rec)


def riwayat(username):
    if pakai_supabase():
        return _req("GET", "hasil", params={"username": f"eq.{username}", "select": KOLOM_RIWAYAT,
                                            "order": "waktu.desc", "limit": "50"}).json()
    return _sql(f"select {KOLOM_RIWAYAT} from hasil where username=? order by waktu desc, id desc limit 50",
                (username,), ambil=True)