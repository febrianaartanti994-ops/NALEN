from datetime import datetime, timezone
import streamlit as st
from bson.int64 import Int64
from database import db
from database.crud import ambil_semua, id_berikutnya, tambah_data

st.title("DONASI")

pengguna = {p["idPengguna"]: p["nama"] for p in db["pengguna"].find() if "idPengguna" in p}
bencana = {b["idBencana"]: b["namaBencana"] for b in db["bencana"].find()}

with st.form("form_donasi", clear_on_submit=True):
    id_pengguna = st.selectbox("Donatur", pengguna, format_func=pengguna.get)
    id_bencana = st.selectbox("Bencana", bencana, format_func=bencana.get)
    nominal = st.number_input("Nominal (Rp)", min_value=0, step=10000)
    kirim = st.form_submit_button("Kirim Donasi")

if kirim:
    if not (id_pengguna and id_bencana and nominal):
        st.error("Semua isian wajib diisi")
    else:
        id_bantuan = id_berikutnya("bantuan", "idBantuan", "BN")
        tambah_data("bantuan", {
            "idBantuan": id_bantuan,
            "idPengguna": id_pengguna,
            "idBencana": id_bencana,
            "jenisDonasi": "Uang",
            "tanggalDonasi": datetime.now(timezone.utc),
            "statusDonasi": "Menunggu",
            "bantuanUang": {"idBantuan": id_bantuan, "jumlahNominal": Int64(nominal)},
            "distribusiBantuans": [],
        })
        st.success(f"Donasi {id_bantuan} berhasil dicatat")

data_uang = ambil_semua("bantuan", {"bantuanUang.jumlahNominal": {"$gt": 0}})
st.metric("Total donasi uang", f'Rp {sum((d.get("bantuanUang") or {}).get("jumlahNominal", 0) for d in data_uang):,}'.replace(",", "."))

st.subheader("Daftar Donasi")
minimal = st.number_input("Nominal minimal (Rp)", min_value=0, step=10000)
kriteria = {"bantuanUang.jumlahNominal": {"$gte": minimal}} if minimal else {}
st.dataframe(
    [
        {
            "ID": d.get("idBantuan"),
            "Donatur": pengguna.get(d.get("idPengguna"), "-"),
            "Bencana": bencana.get(d.get("idBencana"), "-"),
            "Jenis": d.get("jenisDonasi"),
            "Nominal": (d.get("bantuanUang") or {}).get("jumlahNominal"),
            "Tanggal": d.get("tanggalDonasi"),
            "Status": d.get("statusDonasi"),
        }
        for d in ambil_semua("bantuan", kriteria, [("tanggalDonasi", -1)])
    ],
    hide_index=True,
)
