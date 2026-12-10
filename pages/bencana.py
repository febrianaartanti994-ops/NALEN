import streamlit as st
import pandas as pd
from database import db

collection_bencana = db["bencana"]

st.title("DATA BENCANA")
st.write("Data pemantauan bencana NALEN")

st.divider()

data_bencana = list(collection_bencana.find())

def dataWilayah(bencana):
    wilayah = bencana.get("wilayah", {})
    kota = wilayah.get("namaKota", "-")
    provinsi = wilayah.get("provinsi", "-")
    return f"{kota}, {provinsi}"

def jumVolunteer(bencana):
    return len(bencana.get("volunteerTugasBencanas", []))

data_tabel = []

for bencana in data_bencana:
    data_tabel.append({
        "ID Bencana": bencana.get("idBencana", "-"),
        "Nama Bencana": bencana.get("namaBencana", "-"),
        "Wilayah": dataWilayah(bencana),
        "Tanggal Terjadi": bencana.get("tanggalTerjadi"),
        "Tingkat Keparahan": bencana.get("tingkatKeparahan", "-"),
        "Status": bencana.get("status", "-"),
        "Jumlah Volunteer": jumVolunteer(bencana)
    })

df = pd.DataFrame(data_tabel)

jumlah = df["Tingkat Keparahan"].value_counts() if not df.empty else {}

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Bencana:", len(df))
col2.metric("Tingkat keparahan berat:", jumlah.get("Berat", 0))
col3.metric("Tingkat keparahan sedang:", jumlah.get("Sedang", 0))
col4.metric("Tingkat keparahan ringan:", jumlah.get("Ringan", 0))

st.divider()

st.subheader("Filter Data Bencana")
if not df.empty:
    col1, col2 = st.columns(2)
    
    with col1:
        filterKeparahan = st.selectbox(
            "Tingkat Keparahan", 
            ["Semua"] + sorted(filter(None, collection_bencana.distinct("tingkatKeparahan")))
        )
        
    with col2:
        filterStatus = st.selectbox(
            "Status Bencana", 
            ["Semua"] + sorted(filter(None, collection_bencana.distinct("status")))
        )
    
    kriteria = []
    if filterKeparahan != "Semua":
        kriteria.append({"tingkatKeparahan": filterKeparahan})
    if filterStatus != "Semua":
        kriteria.append({"status": filterStatus})
    if st.checkbox("Hanya dengan volunteer bertugas"):
        kriteria.append({"volunteerTugasBencanas": {"$elemMatch": {"statusTugas": "Bertugas"}}})

    id_cocok = collection_bencana.distinct("idBencana", {"$and": kriteria} if kriteria else {})
    df_filter = df[df["ID Bencana"].isin(id_cocok)].copy()

    df_filter["Tanggal Terjadi"] = pd.to_datetime(
        df_filter["Tanggal Terjadi"], errors="coerce"
    ).dt.strftime("%d-%m-%Y")

    st.subheader("Daftar Bencana")
    st.dataframe(df_filter, hide_index=True)
    st.caption(f"Menampilkan {len(df_filter)} data bencana")

else:
    st.info("Belum ada data bencana")
    
st.divider()

st.subheader("Detail bencana")

if data_bencana:
    pilihBencana = st.selectbox(
        "Pilih bencana", 
        options=data_bencana,
        format_func=lambda x: f'{x.get("idBencana", "-")} - {x.get("namaBencana", "-")}'
    )
    
    with st.container(border=True):
        st.markdown(f"### {pilihBencana.get('namaBencana', '-')}")
        st.write("**ID Bencana:**", pilihBencana.get("idBencana", "-"))
        st.write("**Lokasi:**", dataWilayah(pilihBencana))
        
        tanggal = pilihBencana.get("tanggalTerjadi")
        if tanggal:
            tgl_str = tanggal.strftime("%d-%m-%Y") if hasattr(tanggal, "strftime") else str(tanggal)
            st.write("**Tanggal Kejadian:**", tgl_str)
            
        st.write("**Tingkat Keparahan:**", pilihBencana.get("tingkatKeparahan", "-"))
        st.write("**Status:**", pilihBencana.get("status", "-"))
        
        st.markdown("#### Volunteer yang Bertugas")
        daftarTugas = pilihBencana.get("volunteerTugasBencanas", [])
        if daftarTugas:
            for tugas in daftarTugas:
                st.write(f"- **ID Volunteer:** {tugas.get('idVolunteer', '-')} (Status: {tugas.get('statusTugas', '-')})")
        else:
            st.info("Belum ada volunteer yang ditugaskan")
else:
    st.info("Detail bencana belum tersedia")