import os

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"), serverSelectionTimeoutMS=5000)
db = client[os.getenv("DB_NAME")]

for nama, field in {
    "pengguna": "idPengguna",
    "bencana": "idBencana",
    "laporan": "idLaporan",
    "bantuan": "idBantuan",
    "logAktivitasAdmin": "idLog",
}.items():
    db[nama].create_index([(field, 1)], unique=True, partialFilterExpression={field: {"$exists": True}})

db["bencana"].create_index([("tingkatKeparahan", 1), ("status", 1)])
db["laporan"].create_index([("statusVerifikasi", 1), ("waktu", -1)])
db["bantuan"].create_index([("tanggalDonasi", -1)])
