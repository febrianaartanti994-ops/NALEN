import streamlit as st
from database import db

st.title("SATGAS")

quests = list(
    {
        quest["idQuest"]: quest
        for laporan in db["laporan"].find({"admin.quests": {"$exists": True}}, {"admin.quests": 1})
        for quest in (laporan.get("admin") or {}).get("quests", [])
    }.values()
)

if not quests:
    st.info("Belum ada tugas satgas")
    st.stop()

pilihan = st.selectbox("Satgas", ["Semua"] + sorted({q["idSatgas"] for q in quests}))
if pilihan != "Semua":
    quests = [q for q in quests if q["idSatgas"] == pilihan]

kiri, kanan = st.columns(2)
kiri.metric("Total tugas", len(quests))
kanan.metric("Selesai", sum(q.get("statusQuest") == "Selesai" for q in quests))

st.dataframe(
    [
        {
            "ID Quest": q["idQuest"],
            "Satgas": q["idSatgas"],
            "Laporan": q.get("idLaporan"),
            "Status": q.get("statusQuest"),
            "Diterima": q.get("waktuAccept"),
            "Diselesaikan": q.get("waktuResolve"),
        }
        for q in quests
    ],
    hide_index=True,
)
