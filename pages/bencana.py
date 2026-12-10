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

totBencana = len(df)
totBerat = len(df[df["Tingkat Keparahan"] == "Berat"]) if not df.empty else 0
totSedang = len(df[df["Tingkat Keparahan"] == "Sedang"]) if not df.empty else 0
totRingan = len(df[df["Tingkat Keparahan"] == "Ringan"]) if not df.empty else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Bencana:", totBencana)
col2.metric("Tingkat keparahan berat:", totBerat)
col3.metric("Tingkat keparahan sedang:", totSedang)
col4.metric("Tingkat keparahan ringan:", totRingan)

st.divider()

st.subheader("Filter Data Bencana")
if not df.empty:
    col1, col2 = st.columns(2)
    
    with col1:
        filterKeparahan = st.selectbox(
            "Tingkat Keparahan", 
            ["Semua"] + sorted(df["Tingkat Keparahan"].dropna().unique().tolist())
        )
        
    with col2:
        filterStatus = st.selectbox(
            "Status Bencana", 
            ["Semua"] + sorted(df["Status"].dropna().unique().tolist())
        )
    
    df_filter = df.copy()

    if filterKeparahan != "Semua":
        df_filter = df_filter[df_filter["Tingkat Keparahan"] == filterKeparahan]
    
    if filterStatus != "Semua":
        df_filter = df_filter[df_filter["Status"] == filterStatus]

    df_filter["Tanggal Terjadi"] = pd.to_datetime(
        df_filter["Tanggal Terjadi"], errors="coerce"
    ).dt.strftime("%d-%m-%Y")

    st.subheader("Daftar Bencana")
    st.dataframe(df_filter, use_container_width=True, hide_index=True)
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
                volunteer = tugas.get("volunteer", {})
                st.write(f"- **ID Volunteer:** {tugas.get('idVolunteer', '-')} (Status: {tugas.get('statusTugas', '-')})")
        else:
            st.info("Belum ada volunteer yang ditugaskan")
else:
    st.info("Detail bencana belum tersedia")