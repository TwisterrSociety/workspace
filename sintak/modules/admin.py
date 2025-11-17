import os
from modules.utils import (read_txt, write_txt, append_txt_row, export_txt,
                           type_print, pause, gen_id, push_notification)
import uuid
from datetime import date

# --- main menu ---
def menu_admin(user):
    while True:
        print("\n" + "="*60)
        print("👑 ADMIN PANEL - GOD MODE")
        print("="*60)
        print("1. Manajemen User")
        print("2. Kelola Mahasiswa")
        print("3. Kelola Dosen")
        print("4. Kelola Nilai / Transkrip")
        print("5. Kelola Tugas / Absensi")
        print("6. SPP / Pembayaran")
        print("7. Bus Tracking (Rute & Status)")
        print("8. E-Library")
        print("9. Pengumuman / Notifikasi")
        print("10. Export semua data (txt)")
        print("11. Logout")
        pilih = input("Pilih: ").strip()
        if pilih == '1': manage_users()
        elif pilih == '2': manage_mahasiswa()
        elif pilih == '3': manage_dosen()
        elif pilih == '4': manage_nilai_transkrip()
        elif pilih == '5': manage_tugas_absensi()
        elif pilih == '6': manage_spp()
        elif pilih == '7': manage_bus()
        elif pilih == '8': manage_elibrary()
        elif pilih == '9': manage_notifications()
        elif pilih == '10': export_all()
        elif pilih == '11': break
        else: print("Pilihan tidak valid.")

# user management
def manage_users():
    users = read_txt('data/users.txt')
    print("[1] Tampilkan  [2] Tambah  [3] Hapus")
    c = input("Pilih: ").strip()
    if c == '1':
        for u in users:
            print(f"- {u.get('username')} | role: {u.get('role')} | identitas: {u.get('identitas')}")
    elif c == '2':
        username = input("Username: ").strip()
        if any(x.get('username')==username for x in users):
            print("Sudah ada.")
            return
        pwd = input("Password (kosong untuk generate): ").strip()
        if not pwd:
            from modules.utils import rand_password
            pwd = rand_password()
            print("Password generated:", pwd)
        role = input("Role (admin/dosen/mahasiswa): ").strip()
        ident = input("Identitas (NIM atau ID dosen) : ").strip() or "-"
        append_txt_row('data/users.txt', {"username":username,"password":pwd,"role":role,"identitas":ident})
        print("User ditambahkan.")
    elif c == '3':
        target = input("Username yang dihapus: ").strip()
        users = [u for u in users if u.get('username') != target]
        write_txt('data/users.txt', users)
        print("User dihapus.")

# mahasiswa
def manage_mahasiswa():
    rows = read_txt('data/mahasiswa.txt')
    print("[1] Tampilkan  [2] Tambah  [3] Hapus  [4] Edit")
    c = input("Pilih: ").strip()
    if c == '1':
        for r in rows:
            print(f"- {r.get('nim')} | {r.get('nama')} | {r.get('kelas')} | {r.get('jurusan')}")
    elif c == '2':
        nim = input("NIM: ").strip(); nama = input("Nama: ").strip()
        kelas = input("Kelas: ").strip(); jur = input("Jurusan: ").strip()
        ttl = input("TTL (Tempat, Tanggal Lahir): ").strip()
        jk = input("Jenis Kelamin: ").strip()
        others = {"status_pernikahan":"","warga_negara":"","agama":"","hp":"","email":"","jalur_masuk":"","tgl_masuk":"","pendidikan_sebelumnya":"","asal_pendidikan":""}
        record = {"nim":nim,"nama":nama,"kelas":kelas,"jurusan":jur,"ttl":ttl,"jk":jk,
                  "status_pernikahan":others["status_pernikahan"],"warga_negara":others["warga_negara"],
                  "agama":others["agama"],"hp":others["hp"],"email":others["email"],
                  "jalur_masuk":others["jalur_masuk"],"tgl_masuk":others["tgl_masuk"],
                  "pendidikan_sebelumnya":others["pendidikan_sebelumnya"],"asal_pendidikan":others["asal_pendidikan"]}
        append_txt_row('data/mahasiswa.txt', record)
        print("Mahasiswa ditambahkan.")
    elif c == '3':
        nim = input("NIM hapus: ").strip()
        rows = [r for r in rows if r.get('nim') != nim]
        write_txt('data/mahasiswa.txt', rows)
        print("Dihapus.")
    elif c == '4':
        nim = input("NIM edit: ").strip()
        for r in rows:
            if r.get('nim')==nim:
                field = input("Field yang diubah (nama/kelas/jurusan/hp/email): ").strip()
                if field in r:
                    r[field] = input("Nilai baru: ").strip()
        write_txt('data/mahasiswa.txt', rows)
        print("Diupdate.")

# dosen
def manage_dosen():
    rows = read_txt('data/dosen.txt')
    print("[1] Tampilkan  [2] Tambah  [3] Hapus")
    c = input("Pilih: ").strip()
    if c=='1':
        for r in rows: print(f"- {r.get('id_dosen')} | {r.get('nama_dosen')} | {r.get('mata_kuliah')}")
    elif c=='2':
        idd = input("ID Dosen unik: ").strip(); nama = input("Nama Dosen: ").strip(); mk = input("Mata Kuliah (pisah koma): ").strip()
        append_txt_row('data/dosen.txt', {"id_dosen":idd,"nama_dosen":nama,"mata_kuliah":mk})
        # make user account for dosen
        pwd = input("Password dosen (kosong = generate): ").strip()
        if not pwd:
            from modules.utils import rand_password
            pwd = rand_password()
            print("Password generated for dosen:", pwd)
        append_txt_row('data/users.txt', {"username":idd,"password":pwd,"role":"dosen","identitas":idd})
        print("Dosen & akun dibuat.")
    elif c=='3':
        idd = input("ID Dosen hapus: ").strip()
        rows = [r for r in rows if r.get('id_dosen') != idd]
        write_txt('data/dosen.txt', rows)
        # remove user
        users = read_txt('data/users.txt')
        users = [u for u in users if not (u.get('role')=='dosen' and u.get('identitas')==idd)]
        write_txt('data/users.txt', users)
        print("Dosen dihapus.")

# nilai / transkrip
def manage_nilai_transkrip():
    rows = read_txt('data/nilai.txt')
    print("[1] Tampilkan  [2] Tambah  [3] Hapus  [4] Generate Transkrip (per NIM)")
    c = input("Pilih: ").strip()
    if c=='1':
        for r in rows: print(f"- {r.get('nim')} | {r.get('mata_kuliah')} = {r.get('nilai')} (SKS:{r.get('sks')} sem:{r.get('semester')})")
    elif c=='2':
        nim = input("NIM: "); mk = input("Mata Kuliah: "); nilai = input("Nilai: "); sks = input("SKS: "); sem = input("Semester: ")
        append_txt_row('data/nilai.txt', {"nim":nim,"mata_kuliah":mk,"nilai":nilai,"sks":sks,"semester":sem})
        print("Nilai ditambahkan.")
    elif c=='3':
        nim = input("Hapus nilai NIM: ")
        rows = [r for r in rows if r.get('nim') != nim]
        write_txt('data/nilai.txt', rows)
        print("Dihapus.")
    elif c=='4':
        nim = input("Generate transkrip untuk NIM: ").strip()
        nilai_all = [r for r in rows if r.get('nim')==nim]
        if not nilai_all:
            print("Tidak ada data nilai.")
            return
        # write transkrip lines to exports
        s = f"=== TRANSKRIP {nim} ===\n"
        total_sks = 0; total_bobot = 0.0
        for r in nilai_all:
            s += f"{r.get('semester')} | {r.get('mata_kuliah')} | {r.get('nilai')} | {r.get('sks')} SKS\n"
            try:
                sks = float(r.get('sks',0)); val = float(r.get('nilai',0))
                total_sks += sks; total_bobot += val * sks
            except: pass
        ipk = round(total_bobot/total_sks,2) if total_sks>0 else 0
        s += f"IPK: {ipk} | Total SKS: {total_sks}\n"
        export_txt(f"exports/transkrip_{nim}.txt", s)
        print("Transkrip diexport ke folder exports.")

# tugas / absensi
def manage_tugas_absensi():
    print("[1] Tugas  [2] Absensi")
    c = input("Pilih: ").strip()
    if c=='1':
        rows = read_txt('data/tugas.txt')
        for r in rows: print(f"- {r.get('id_tugas')} | {r.get('mata_kuliah')} | {r.get('tugas')} | {r.get('status')}")
        sub = input("Tambah tugas? (y/n): ").strip().lower()
        if sub == 'y':
            import uuid
            idt = str(uuid.uuid4())[:8]; mk = input("MK: "); dos = input("Dosen ID: "); tugas = input("Nama tugas: "); des = input("Deskripsi: "); dl = input("Deadline: ")
            append_txt_row('data/tugas.txt', {"id_tugas":idt,"mata_kuliah":mk,"dosen_id":dos,"tugas":tugas,"deskripsi":des,"deadline":dl,"status":"Belum"})
            print("Tugas dibuat.")
    else:
        rows = read_txt('data/absensi.txt')
        for r in rows: print(f"- {r.get('nim')} | {r.get('mata_kuliah')} | {r.get('tanggal')} | {r.get('status')}")
        sub = input("Tambah absensi? (y/n): ").strip().lower()
        if sub=='y':
            nim = input("NIM: "); mk = input("MK: "); tgl = input("Tanggal (YYYY-MM-DD): "); st = input("Status: "); ket = input("Keterangan: ")
            append_txt_row('data/absensi.txt', {"nim":nim,"mata_kuliah":mk,"tanggal":tgl,"status":st,"keterangan":ket})
            print("Absensi dicatat.")

# spp
def manage_spp():
    rows = read_txt('data/spp.txt')
    print("[1] Tampilkan  [2] Tambah/Catat Pembayaran  [3] Update Status")
    c = input("Pilih: ").strip()
    if c=='1':
        for r in rows: print(f"- {r.get('nim')} | {r.get('tahun')} | jumlah:{r.get('jumlah')} | terbayar:{r.get('terbayar')} | status:{r.get('status')}")
    elif c=='2':
        nim = input("NIM: "); th = input("Tahun: "); jumlah = input("Jumlah: "); terbayar = input("Terbayar: ")
        status = "Lunas" if float(terbayar) >= float(jumlah) else "Belum"
        append_txt_row('data/spp.txt', {"nim":nim,"tahun":th,"jumlah":jumlah,"terbayar":terbayar,"status":status})
        print("Catatan pembayaran ditambahkan.")
    elif c=='3':
        nim = input("NIM untuk update status: ").strip()
        for r in rows:
            if r.get('nim')==nim:
                r['terbayar'] = input("Masukkan total terbayar: ")
                r['status'] = "Lunas" if float(r.get('terbayar',0)) >= float(r.get('jumlah',0)) else "Belum"
        write_txt('data/spp.txt', rows)
        print("Status diupdate.")

# bus tracking
def manage_bus():
    rows = read_txt('data/bus_routes.txt')
    print("[1] Tampilkan Rute  [2] Tambah/Update Rute  [3] Hapus Rute")
    c = input("Pilih: ").strip()
    if c=='1':
        for r in rows:
            print(f"- {r.get('route_id')} | {r.get('from')} -> {r.get('to')} | {r.get('departure_time')} - {r.get('arrival_time')} | status:{r.get('status')}")
    elif c=='2':
        rid = input("route_id (unik): ").strip(); fr = input("From: ").strip(); to = input("To: ").strip()
        dep = input("Departure (HH:MM): ").strip(); arr = input("Arrival (HH:MM): ").strip(); st = input("Status (OnTime/Delayed/Cancelled): ").strip(); ket = input("Keterangan: ").strip()
        append_txt_row('data/bus_routes.txt', {"route_id":rid,"from":fr,"to":to,"departure_time":dep,"arrival_time":arr,"status":st,"keterangan":ket})
        print("Route updated.")
    elif c=='3':
        rid = input("route_id hapus: ").strip()
        rows = [r for r in rows if r.get('route_id') != rid]
        write_txt('data/bus_routes.txt', rows)
        print("Rute dihapus.")

# e-library
def manage_elibrary():
    print("[1] Tampilkan Koleksi Buku  [2] Tambah Buku  [3] Tambah Koleksi Barcode")
    c = input("Pilih: ").strip()
    if c=='1':
        books = read_txt('data/ebooks.txt')
        cols = read_txt('data/ebook_collections.txt')
        for b in books:
            print(f"- {b.get('judul')} | ISBN:{b.get('isbn')} | Edisi:{b.get('edisi')} | Call:{b.get('nomor_panggil')} | Subjek:{b.get('subjek')}")
            # list collections
            for col in cols:
                if col.get('isbn') == b.get('isbn'):
                    print(f"   * Barcode:{col.get('barcode')} | Lokasi:{col.get('lokasi')} | Akses:{col.get('akses')} | Status:{col.get('status')}")
    elif c=='2':
        isbn = input("ISBN: ").strip(); judul = input("Judul: ").strip(); edisi = input("Edisi: ").strip()
        publik = input("Publikasi: ").strip(); call = input("Nomor panggil: ").strip(); lang = input("Bahasa: ").strip(); subj = input("Subjek: ").strip()
        append_txt_row('data/ebooks.txt', {"isbn":isbn,"judul":judul,"edisi":edisi,"publikasi":publik,"nomor_panggil":call,"bahasa":lang,"subjek":subj})
        print("Buku ditambahkan.")
    elif c=='3':
        barcode = input("Barcode: ").strip(); isbn = input("ISBN buku: ").strip(); lokasi = input("Lokasi: ").strip()
        akses = input("Akses (DapatDipinjam/Tidak): ").strip(); status = input("Status (Available/CheckedOut): ").strip()
        append_txt_row('data/ebook_collections.txt', {"barcode":barcode,"isbn":isbn,"lokasi":lokasi,"akses":akses,"status":status})
        print("Koleksi ditambahkan.")

# notifications
def manage_notifications():
    print("[1] Tampilkan  [2] Buat Pengumuman")
    c = input("Pilih: ").strip()
    if c=='1':
        notes = read_txt('data/notifications.txt')
        for n in notes:
            print(f"- {n.get('date')} | {n.get('role_or_all')} | {n.get('title')} | {n.get('message')}")
    elif c=='2':
        role = input("Kepada (role/admin/dosen/mahasiswa/all): ").strip()
        title = input("Judul: ").strip(); msg = input("Pesan: ").strip()
        push_notification(role, title, msg)
        print("Pengumuman dipublikasikan.")

# export all (admin)
def export_all():
    # concatenate key data into single text
    parts = []
    for fname in ['data/mahasiswa.txt','data/dosen.txt','data/nilai.txt','data/absensi.txt','data/spp.txt','data/ebooks.txt']:
        if not fname or not os.path.exists(fname):
            continue
        parts.append(f"--- CONTENT: {fname} ---")
        with open(fname,'r',encoding='utf-8') as f:
            parts.append(f.read())
    content = "\n".join(parts)
    export_txt('exports/all_data_dump.txt', content)
    print("Export lengkap (exports/all_data_dump.txt).")
