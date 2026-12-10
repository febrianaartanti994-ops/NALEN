
from database.crud import (
    tambah_data,
    ambil_semua,
    ubah_data,
    hapus_data
)

# 1. CREATE
data = {
    "_id": "TEST001",
    "nama": "Pengujian NALEN",
    "status": "Aktif"
}

hasil = tambah_data("pengguna", data)
print("Data berhasil ditambahkan:", hasil)

# 2. READ
print("\nData pengguna:")
print(ambil_semua("pengguna"))

# 3. UPDATE
hasil = ubah_data(
    "pengguna",
    "TEST001",
    {"status": "Diperbarui"}
)
print("\nData diperbarui:", hasil)


# 4. DELETE
hasil = hapus_data("pengguna", "TEST001")
print("\nData dihapus:", hasil)