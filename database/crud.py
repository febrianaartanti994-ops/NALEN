from database.koneksi import db

def tambah_data(nama_collection, data):
    collection=db[nama_collection]
    hasil=collection.insert_one(data)
    return hasil.inserted_id

def ambil_semua(nama_collection):
    collection=db[nama_collection]
    data=list(collection.find({},{"_id:0"}))
    return data

def ubah_data(nama_collection, id_data, data_baru):
    collection=db[nama_collection]
    
    hasil=collection.update_one(
        {"_id":id_data},
        {"$set": data_baru}
    )
    return hasil.modified_count

def hapus_data(nama_collection, id_data):
    collection=db[nama_collection]
    hasil=collection.delete_one({"_id":id_data})
    
    return hasil.deleted_count

