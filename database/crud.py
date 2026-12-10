from database.koneksi import db


def tambah_data(nama_collection, data):
    return db[nama_collection].insert_one(data).inserted_id


def ambil_semua(nama_collection, kriteria=None, urut=None):
    return list(db[nama_collection].find(kriteria or {}, {"_id": 0}, sort=urut))


def ubah_data(nama_collection, id_data, data_baru):
    return db[nama_collection].update_one({"_id": id_data}, {"$set": data_baru}).modified_count


def hapus_data(nama_collection, id_data):
    return db[nama_collection].delete_one({"_id": id_data}).deleted_count


def id_berikutnya(nama_collection, field, awalan):
    nomor = [
        int(data[field].removeprefix(awalan))
        for data in db[nama_collection].find({}, {field: 1})
        if field in data
    ]
    return f"{awalan}{max(nomor, default=0) + 1:03d}"
