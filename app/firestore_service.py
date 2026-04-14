from app.firebase_config import db

def get_collection_data(collection_name: str):
    docs = db.collection(collection_name).stream()
    results = []

    for doc in docs:
        data = doc.to_dict()
        data["id"] = doc.id
        results.append(data)

    return results

def get_master_by_codes(collection_name: str, codes: list[str]):
    if not codes:
        return []

    docs = db.collection(collection_name).stream()
    results = []
    code_set = set(codes)

    for doc in docs:
        data = doc.to_dict()
        if data.get("kode") in code_set:
            results.append({
                "kode": data.get("kode"),
                "nama": data.get("nama")
            })

    return results

def get_all_aturan_skincare():
    return get_collection_data("aturan_skincare")

def get_all_aturan_solusi():
    return get_collection_data("aturan_solusi")

def get_skincare_by_codes(codes: list[str]):
    return get_master_by_codes("skincare", codes)

def get_solusi_by_codes(codes: list[str]):
    return get_master_by_codes("solusi", codes)

def get_jenis_kulit_by_codes(codes: list[str]):
    return get_master_by_codes("jenis_kulit", codes)