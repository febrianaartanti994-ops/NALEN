import streamlit as st
from database.koneksi import db

col_logo, col_title = st.columns([1, 5])

with col_logo:
    st.image("aset/logo.png",width=100)

with col_title:
    st.title("NALEN")
    st.caption("Disaster Management Information System")

st.write("Selamat datang di dashboard NALEN")
st.write("Network for Aid, Logistics,Emergency & Navigation")

st.divider()
total_pengguna=db["pengguna"].count_documents({})
total_bencana=db["bencana"].count_documents({})
total_bantuan=db["bantuan"].count_documents({})
total_laporan=db["laporan"].count_documents({})
total_aktivitas=db["logAktivitasAdmin"].count_documents({})

st.subheader("Ringkasan Database")

col1, col2, col3, col4, col5=st.columns(5)

with col1:
    st.metric("Total pengguna:", total_pengguna)
with col2:
    st.metric("Total bencana:", total_bencana)
with col3:
    st.metric("Total bantuan:", total_bantuan)
with col4:
    st.metric("Total laporan:", total_laporan)
with col5:
    st.metric("Total aktivitas admin:", total_aktivitas)

st.divider()

st.subheader("Status database")
st.success("Terhubung")
st.write("Nama database:", db.name)

st.write("Nama collection:"," ," .join(db.list_collection_names()))

st.caption("Tugas Basis data menggunakan python & MongoDB")