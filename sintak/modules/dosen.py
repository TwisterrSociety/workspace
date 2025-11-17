# modules/dosen.py
from modules.utils import read_txt, append_txt_row, write_txt, export_txt
import uuid
from datetime import date

def menu_dosen(user):
    id_dosen = user.get('identitas', '')
    while True:
        print("=" * 50)
        print(f"👨‍🏫 DOSEN PANEL | {user['username']} (ID: {id_dosen})")
        print("=" * 50)
        print("1. Input Nilai Mahasiswa")
        print("2. Input Absensi")
        print("3. Buat Tugas")
        print("4. Lihat Nilai Kelas")
        print("5. Export Nilai (txt)")
        print("6. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == '1':
            input_nilai(id_dosen)
        elif pilih == '2':
            input_absensi(id_dosen)
        elif pilih == '3':
            buat_tugas(id_dosen)
        elif pilih == '4':
            lihat_nilai_kelas(id_dosen)
        elif pilih == '5':
            export_nilai_dosen(id_dosen)
        elif pilih == '6':
            break
        else:
            print("Pilihan tidak valid.")

# ------------------------------
# Mata kuliah dosen yang diampu
# ------------------------------
def allowed_matkul_for_dosen(id_dosen):
    data = read_txt('data/dosen.txt')
    for d in data:
        if d['id_dosen'] == id_dosen:
            return [m.strip() for m in d['mata_kuliah'].split(',')]
    return []

# ------------------------------
# Input nilai mahasiswa
# ------------------------------
def input_nilai(id_dosen):
    allowed = allowed_matkul_for_dosen(id_dosen)
    if not allowed:
        print("❌ Anda belum memiliki mata kuliah terdaftar.")
        return
    print("Mata kuliah Anda:", ", ".join(allowed))
    mk = input("Masukkan nama mata kuliah: ").strip()
    if mk not in allowed:
        print("❌ Tidak diizinkan menilai mata kuliah ini.")
        return
    nim = input("Masukkan NIM Mahasiswa: ").strip()
    nilai = input("Masukkan nilai: ").strip()
    sks = input("Masukkan jumlah SKS: ").strip()
    append_txt_row('data/nilai.txt', {'nim': nim, 'mata_kuliah': mk, 'nilai': nilai, 'sks': sks})
    print("✅ Nilai mahasiswa berhasil ditambahkan.")

# ------------------------------
# Input absensi
# ------------------------------
def input_absensi(id_dosen):
    allowed = allowed_matkul_for_dosen(id_dosen)
    if not allowed:
        print("❌ Tidak ada mata kuliah terdaftar.")
        return
    print("Mata kuliah Anda:", ", ".join(allowed))
    mk = input("Masukkan nama mata kuliah: ").strip()
    if mk not in allowed:
        print("❌ Tidak diizinkan untuk mata kuliah ini.")
        return
    nim = input("Masukkan NIM Mahasiswa: ").strip()
    tanggal = input("Tanggal (YYYY-MM-DD) [kosongkan untuk hari ini]: ").strip()
    if not tanggal:
        tanggal = date.today().isoformat()
    status = input("Status (Hadir/Izin/Alfa): ").strip()
    ket = input("Keterangan (opsional): ").strip()
    append_txt_row('data/absensi.txt', {'nim': nim, 'mata_kuliah': mk, 'tanggal': tanggal, 'status': status, 'keterangan': ket})
    print("✅ Absensi berhasil dicatat.")

# ------------------------------
# Buat tugas baru
# ------------------------------
def buat_tugas(id_dosen):
    allowed = allowed_matkul_for_dosen(id_dosen)
    if not allowed:
        print("❌ Anda belum memiliki mata kuliah terdaftar.")
        return
    print("Mata kuliah Anda:", ", ".join(allowed))
    mk = input("Masukkan nama mata kuliah: ").strip()
    if mk not in allowed:
        print("❌ Tidak diizinkan membuat tugas untuk mata kuliah ini.")
        return
    id_tugas = str(uuid.uuid4())[:8]
    tugas = input("Nama tugas: ").strip()
    deskripsi = input("Deskripsi tugas: ").strip()
    deadline = input("Deadline (YYYY-MM-DD): ").strip()
    append_txt_row('data/tugas.txt', {
        'id_tugas': id_tugas,
        'mata_kuliah': mk,
        'dosen_id': id_dosen,
        'tugas': tugas,
        'deskripsi': deskripsi,
        'deadline': deadline,
        'status': 'Belum'
    })
    print("✅ Tugas berhasil dibuat.")

# ------------------------------
# Lihat nilai kelas
# ------------------------------
def lihat_nilai_kelas(id_dosen):
    allowed = allowed_matkul_for_dosen(id_dosen)
    nilai = read_txt('data/nilai.txt')
    print("\nDaftar Nilai Mahasiswa:")
    for n in nilai:
        if n['mata_kuliah'] in allowed:
            print(f"{n['nim']} | {n['mata_kuliah']} = {n['nilai']} (SKS {n['sks']})")

# ------------------------------
# Export nilai dosen ke txt
# ------------------------------
def export_nilai_dosen(id_dosen):
    allowed = allowed_matkul_for_dosen(id_dosen)
    nilai = read_txt('data/nilai.txt')
    isi = f"=== LAPORAN NILAI DOSEN {id_dosen} ===\n"
    for n in nilai:
        if n['mata_kuliah'] in allowed:
            isi += f"{n['nim']} | {n['mata_kuliah']} = {n['nilai']} (SKS {n['sks']})\n"
    path = f"exports/laporan_nilai_{id_dosen}.txt"
    export_txt(path, isi)
