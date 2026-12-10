from datetime import datetime, timezone

import streamlit as st
from bson.decimal128 import Decimal128

from database import db
from database.crud import ambil_semua, id_berikutnya, tambah_data

st.title("LAPOR BENCANA")

pengguna = {p["idPengguna"]: p["nama"] for p in db["pengguna"].find() if "idPengguna" in p}
bencana = {b["idBencana"]: b["namaBencana"] for b in db["bencana"].find()}

with st.form("form_lapor", clear_on_submit=True):
    id_pengguna = st.selectbox("Pelapor", pengguna, format_func=pengguna.get)
    id_bencana = st.selectbox("Bencana", bencana, format_func=bencana.get)
    deskripsi = st.text_area("Deskripsi").strip()
    kiri, kanan = st.columns(2)
    latitude = kiri.number_input("Latitude", -90.0, 90.0, value=None, format="%.4f")
    longitude = kanan.number_input("Longitude", -180.0, 180.0, value=None, format="%.4f")
    kirim = st.form_submit_button("Kirim Laporan")

if kirim:
    if not (id_pengguna and id_bencana and deskripsi) or latitude is None or longitude is None:
        st.error("Semua isian wajib diisi")
    else:
        id_laporan = id_berikutnya("laporan", "idLaporan", "L")
        tambah_data("laporan", {
            "idLaporan": id_laporan,
            "idPengguna": id_pengguna,
            "idBencana": id_bencana,
            "deskripsi": deskripsi,
            "latitude": Decimal128(f"{latitude:.4f}"),
            "longitude": Decimal128(f"{longitude:.4f}"),
            "statusVerifikasi": "Menunggu",
            "waktu": datetime.now(timezone.utc),
            "kebutuhans": [],
        })
        st.success(f"Laporan {id_laporan} berhasil dikirim")

st.subheader("Daftar Laporan")
st.dataframe(
    [
        {
            "ID": d.get("idLaporan"),
            "Pelapor": pengguna.get(d.get("idPengguna"), "-"),
            "Bencana": bencana.get(d.get("idBencana"), "-"),
            "Deskripsi": d.get("deskripsi"),
            "Status": d.get("statusVerifikasi"),
            "Waktu": d.get("waktu"),
            "Kebutuhan": ", ".join(
                f'{k.get("jenisKebutuhan", {}).get("namaKebutuhan", "-")} ({k.get("jumlah", 0)})'
                for k in d.get("kebutuhans", [])
            ),
        }
        for d in ambil_semua("laporan")
    ],
    hide_index=True,
)