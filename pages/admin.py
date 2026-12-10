from datetime import datetime, timezone
import streamlit as st
from bson.int64 import Int64
from database import db
from database.crud import ambil_semua, tambah_data, ubah_data

st.title("ADMIN")

admins = {
    d["admin"]["idAdmin"]: d["admin"]
    for nama in ("logAktivitasAdmin", "laporan")
    for d in db[nama].find({"admin.idAdmin": {"$exists": True, "$type": "number"}}, {"admin": 1})
}
menunggu = {d["idLaporan"]: d for d in db["laporan"].find({"statusVerifikasi": {"$eq": "Menunggu"}})}

st.subheader("Verifikasi Laporan")
if menunggu and admins:
    with st.form("form_verifikasi"):
        id_admin = st.selectbox("ID Admin", admins)
        id_laporan = st.selectbox(
            "Laporan", menunggu, format_func=lambda i: f'{i} - {menunggu[i].get("deskripsi", "-")}'
        )
        status = st.radio("Keputusan", ["Terverifikasi", "Ditolak"], horizontal=True)
        simpan = st.form_submit_button("Simpan")

    if simpan:
        ubah_data("laporan", menunggu[id_laporan]["_id"], {
            "statusVerifikasi": status,
            "idAdminVerifikator": id_admin,
            "admin": admins[id_admin],
        })
        terakhir = db["logAktivitasAdmin"].find_one(sort=[("idLog", -1)]) or {}
        tambah_data("logAktivitasAdmin", {
            "idLog": Int64(terakhir.get("idLog", 0) + 1),
            "idAdmin": id_admin,
            "namaTabel": "laporan",
            "idData": id_laporan,
            "aktivitas": "Verifikasi laporan",
            "statusSebelum": "Menunggu",
            "statusSesudah": status,
            "waktuAktivitas": datetime.now(timezone.utc),
            "admin": admins[id_admin],
        })
        st.rerun()
else:
    st.info("Tidak ada laporan yang menunggu verifikasi")

st.subheader("Log Aktivitas")
st.dataframe(
    [{k: v for k, v in d.items() if k != "admin"} for d in ambil_semua("logAktivitasAdmin", urut=[("idLog", -1)])],
    hide_index=True,
)