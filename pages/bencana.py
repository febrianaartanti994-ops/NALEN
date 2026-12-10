import streamlit as st
import pandas as pd
from database import db

collection_bencana=db["bencana"]

st.title("DATA BENCANA")
st.write("Data pemantauan bencana NALEN")

st.divider()

data_bencana=list(collection_bencana.find())

def dataWilayah(bencana):
    wilayah=bencana.get("wilayah", {})
    kota=bencana.get("kota", "-")
    provinsi=wilayah.get("provinsi","-")
    return f"{kota},{provinsi}"

def jumVolunteer(bencana):
    return len(bencana.get("volunteerTugasBencanas", []))

data_tabel=[]

for bencana in data_bencana:
    data_tabel.append({
        "ID Bencana": bencana.get("idBencana", "-"),
        "Nama Bencana": bencana.get("namaBencana", "-"),
        "Wilayah": ambil_wilayah(bencana),
        "Tanggal Terjadi": bencana.get("tanggalTerjadi"),
        "Tingkat Keparahan": bencana.get("tingkatKeparahan", "-"),
        "Status": bencana.get("status", "-"),
        "Jumlah Volunteer": jumlah_volunteer(bencana)
    })

df = pd.DataFrame(data_tabel)

totBencana=len(df)

totBerat=(
    
)