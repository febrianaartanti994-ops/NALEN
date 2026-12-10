import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI=os.getenv("MONGO_URI")
DB_NAME=os.getenv("DB_NAME")

client=MongoClient(
    MONGO_URI, serverSelectionTimeoutMS=5000
)

try:
    client.admin.command("ping")
    print("Koneksi berhasil")
except Exception as e:
    print("Koneksi mongodb gagal", e)
    
db=client[DB_NAME]

pengguna=db["pengguna"]
bencana=db["bencana"]
bantuan=db["bantuan"]
laporan=db["laporan"]
logAktivitasAdmin=db["logAktivitasAdmin"]