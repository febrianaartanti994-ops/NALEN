import streamlit as st
from database.koneksi import db

col_logo, col_title = st.columns([1, 5])

with col_logo:
    st.image("aset/logo.png",width=100)

with col_title:
    st.title("NALEN")
    st.caption("Disaster Management Information System")

st.write("Selamat datang di dashboard NALEN")
st.write("Network for Aid, Logistics, Emergency & Navigation")

st.divider()
st.subheader("Ringkasan Database")

ringkasan = {
    "Total pengguna": "pengguna",
    "Total bencana": "bencana",
    "Total bantuan": "bantuan",
    "Total laporan": "laporan",
    "Total aktivitas admin": "logAktivitasAdmin",
}
for kolom, (label, nama) in zip(st.columns(len(ringkasan)), ringkasan.items()):
    kolom.metric(label, db[nama].count_documents({}))

st.divider()

st.subheader("Status database")
st.success("Terhubung")
st.write("Nama database:", db.name)

st.write("Nama collection:",", ".join(db.list_collection_names()))

st.caption("Tugas Basis data menggunakan python & MongoDB")