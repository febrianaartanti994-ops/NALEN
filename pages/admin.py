from datetime import datetime, timezone
import streamlit as st
from bson.int64 import Int64
from database import db
from database.crud import ambil_semua, hapus_data, tambah_data, ubah_data



def catat_log(id_admin, tabel, id_data, aktivitas, sebelum, sesudah):
    terakhir = db["logAktivitasAdmin"].find_one(sort=[("idLog", -1)]) or {}
    tambah_data("logAktivitasAdmin", {
        "idLog": Int64(terakhir.get("idLog", 0) + 1),
        "idAdmin": id_admin,
        "namaTabel": tabel,
        "idData": id_data,
        "aktivitas": aktivitas,
        "statusSebelum": sebelum,
        "statusSesudah": sesudah,
        "waktuAktivitas": datetime.now(timezone.utc),
        "admin": admins[id_admin],
    })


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
        catat_log(id_admin, "laporan", id_laporan, "Verifikasi laporan", "Menunggu", status)
        st.rerun()
else:
    st.info("Tidak ada laporan yang menunggu verifikasi")

st.subheader("Hapus Data")
tabel = st.radio("Jenis data", ["laporan", "bantuan"], horizontal=True)
field_id, field_status = {
    "laporan": ("idLaporan", "statusVerifikasi"),
    "bantuan": ("idBantuan", "statusDonasi"),
}[tabel]
bisa_dihapus = {
    d[field_id]: d for d in db[tabel].find({field_status: {"$in": ["Menunggu", "Ditolak"]}})
}

if bisa_dihapus and admins:
    with st.form("form_hapus", clear_on_submit=True):
        id_admin = st.selectbox("ID Admin", admins, key="admin_hapus")
        id_data = st.selectbox("ID Data", bisa_dihapus)
        yakin = st.checkbox("Saya yakin ingin menghapus data ini")
        hapus = st.form_submit_button("Hapus")

    if hapus and not yakin:
        st.error("Centang konfirmasi terlebih dahulu")
    elif hapus:
        data = bisa_dihapus[id_data]
        hapus_data(tabel, data["_id"])
        catat_log(id_admin, tabel, id_data, "Hapus data", data[field_status], "Dihapus")
        st.rerun()
else:
    st.info("Tidak ada data yang dapat dihapus")

st.subheader("Log Aktivitas")
st.dataframe(
    [{k: v for k, v in d.items() if k != "admin"} for d in ambil_semua("logAktivitasAdmin", urut=[("idLog", -1)])],
    hide_index=True,
)
