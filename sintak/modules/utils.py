# modules/utils.py
import os, sys, json, uuid, time
from datetime import datetime


# ============================================================
#  BASIC ANIMATION / TERMINAL OS EFFECTS
# ============================================================

def typing(text, speed=0.02):
    """Animasi ketikan untuk Terminal OS SINTAK"""
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(speed)
    print()


def slowprint(text, speed=0.005):
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(speed)
    print()


def pause(msg="\nTekan Enter untuk kembali..."):
    input(msg)


# ============================================================
#  FILE SYSTEM / DATABASE TXT LEVEL 2
# ============================================================

def ensure_data_files():
    """Membuat folder + file database txt jika belum ada."""
    os.makedirs("data", exist_ok=True)
    os.makedirs("exports", exist_ok=True)

    files = {
        "data/users.txt": [],
        "data/mahasiswa.txt": [],
        "data/dosen.txt": [],
        "data/nilai.txt": [],
        "data/tugas.txt": [],
        "data/absensi.txt": [],
        "data/spp.txt": [],
        "data/bus_routes.txt": [],
        "data/ebooks.txt": [],
        "data/ebook_collections.txt": [],
        "data/notifications.txt": [],
        "data/krs.txt": [],
        "data/bimbingan.txt": []
    }

    for path, default in files.items():
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                for item in default:
                    f.write(json.dumps(item) + "\n")


def read_txt(path):
    """Membaca database txt menjadi list dict"""
    data = []
    if not os.path.exists(path):
        return data

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
                data.append(record)
            except:
                pass
    return data


def write_txt(path, list_of_dict):
    """Overwrite TXT dengan list dict baru."""
    with open(path, "w", encoding="utf-8") as f:
        for row in list_of_dict:
            f.write(json.dumps(row) + "\n")


def append_txt(path, dict_data):
    """Menambah 1 baris dict ke database .txt."""
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(dict_data) + "\n")


# ============================================================
#  SEARCHING & SORTING (LEVEL 2)
# ============================================================

def search(records, key, keyword):
    """Mencari keyword pada field tertentu (case-insensitive)"""
    keyword = keyword.lower()
    result = []

    for rec in records:
        if key in rec and keyword in str(rec[key]).lower():
            result.append(rec)

    return result


def multisearch(records, keys, keyword):
    """Searching pada banyak kolom (judul, pengarang, isbn, dll)"""
    keyword = keyword.lower()
    result = []

    for rec in records:
        for key in keys:
            if key in rec and keyword in str(rec[key]).lower():
                result.append(rec)
                break

    return result


def sort_data(records, key, reverse=False):
    """Sorting berdasarkan key tertentu"""
    try:
        return sorted(records, key=lambda x: x.get(key, ""), reverse=reverse)
    except:
        return records


# ============================================================
#  AUTH SYSTEM
# ============================================================

def find_user(username, password):
    users = read_txt("data/users.txt")
    for u in users:
        if u.get("username") == username and u.get("password") == password:
            return u
    return None


def user_exists(username):
    users = read_txt("data/users.txt")
    return any(u.get("username") == username for u in users)


def append_user(user_record):
    append_txt("data/users.txt", user_record)


# ============================================================
#  GENERATOR UTILITIES
# ============================================================

def rand_password():
    return uuid.uuid4().hex[:8]


def gen_id(prefix="ID"):
    return prefix + "_" + uuid.uuid4().hex[:6]


def today():
    return datetime.now().strftime("%Y-%m-%d")


# ============================================================
#  EXPORT
# ============================================================

def export_txt(filename, content):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    typing(f"📁 File berhasil diexport → {filename}")


# ============================================================
#  NOTIFIKASI
# ============================================================

def push_notification(role, message):
    """Menambahkan notifikasi ke semua user role tertentu"""
    notif = {
        "id": gen_id("NOTIF"),
        "role": role,
        "pesan": message,
        "tanggal": today()
    }
    append_txt("data/notifications.txt", notif)


def get_notifications_for(role):
    data = read_txt("data/notifications.txt")
    return [n for n in data if n.get("role") in (role, "all")]

