# modules/mahasiswa.py
from modules.utils import read_txt, append_txt_row, write_txt, search_ebooks, export_txt, push_notification, read_notifications_for
from datetime import date

def menu_mahasiswa(user):
    nim = user.get('identitas') or user.get('username')
    while True:
        print("\n" + "="*45)
        print(f"🎓 MAHASISWA PANEL | {user.get('username')} (NIM: {nim})")
        print("="*45)
        print("1. Lihat Nilai & IPK")
        print("2. Lihat Tugas")
        print("3. Lihat Absensi")
        print("4. Export Data Saya (txt)")
        print("5. Transkrip (print/export)")
        print("6. KRS / Perwalian (ajukan)")
        print("7. Bimbingan TA (ajukan)")
        print("8. Cek SPP / Cicilan")
        print("9. E-Library (search buku)")
        print("10. Bus Tracking (lihat rute/status)")
        print("11. Profil Saya")
        print("12. Notifikasi")
        print("13. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == '1': lihat_nilai_ipk(nim)
        elif pilih == '2': lihat_tugas(nim)
        elif pilih == '3': lihat_absensi(nim)
        elif pilih == '4': export_data_me(nim, user.get('username'))
        elif pilih == '5': export_transkrip(nim)
        elif pilih == '6': ajukan_krs(nim)
        elif pilih == '7': ajukan_bimbingan(nim)
        elif pilih == '8': cek_spp(nim)
        elif pilih == '9': elibrary_search()
        elif pilih == '10': lihat_bus()
        elif pilih == '11': lihat_profil(nim)
        elif pilih == '12': lihat_notif(user.get('role') or 'mahasiswa')
        elif pilih == '13': break
        else: print("Pilihan tidak valid.")

def lihat_nilai_ipk(nim):
    rows = read_txt('data/nilai.txt')
    my = [r for r in rows if r.get('nim')==nim]
    if not my:
        print("Belum ada nilai.")
        return
    total_sks = 0; total_bobot=0.0
    print("Daftar nilai:")
    for r in my:
        print(f"- {r.get('mata_kuliah')} : {r.get('nilai')} (SKS {r.get('sks')})")
        try:
            sks = float(r.get('sks',0)); val=float(r.get('nilai',0))
            total_sks += sks; total_bobot += val * sks
        except: pass
    ipk = round(total_bobot/total_sks,2) if total_sks>0 else 0
    print(f"IPK: {ipk} | Total SKS: {total_sks}")

def lihat_tugas(nim):
    rows = read_txt('data/tugas.txt')
    for t in rows:
        print(f"- [{t.get('status')}] {t.get('tugas')} ({t.get('mata_kuliah')}) Deadline: {t.get('deadline')}")

def lihat_absensi(nim):
    rows = read_txt('data/absensi.txt')
    hadir = sum(1 for r in rows if r.get('nim')==nim and r.get('status','').lower()=='hadir')
    izin = sum(1 for r in rows if r.get('nim')==nim and r.get('status','').lower()=='izin')
    alfa = sum(1 for r in rows if r.get('nim')==nim and r.get('status','').lower()=='alfa')
    print(f"Kehadiran: Hadir={hadir}, Izin={izin}, Alfa={alfa}")

def export_data_me(nim, username):
    nilai = read_txt('data/nilai.txt'); tugas = read_txt('data/tugas.txt'); absn = read_txt('data/absensi.txt')
    s = f"=== LAPORAN MAHASISWA {nim} ===\nTanggal export: {date.today().isoformat()}\n\n"
    s += "NILAI:\n"
    for r in nilai:
        if r.get('nim')==nim: s += f"{r.get('mata_kuliah')} = {r.get('nilai')}\n"
    s += "\nTUGAS:\n"
    for r in tugas: s += f"{r.get('tugas')} ({r.get('mata_kuliah')}) - Status: {r.get('status')}\n"
    s += "\nABSENSI:\n"
    for r in absn:
        if r.get('nim')==nim: s += f"{r.get('tanggal')} | {r.get('mata_kuliah')} | {r.get('status')}\n"
    export_txt(f"exports/laporan_{username}.txt", s)

def export_transkrip(nim):
    rows = read_txt('data/nilai.txt')
    my = [r for r in rows if r.get('nim')==nim]
    if not my:
        print("Belum ada nilai.")
        return
    s = f"=== TRANSKRIP {nim} ===\n"
    total_sks=0; total_bobot=0.0
    for r in my:
        s += f"{r.get('semester','-')} | {r.get('mata_kuliah')} | {r.get('nilai')} | {r.get('sks')} SKS\n"
        try:
            sks = float(r.get('sks',0)); val=float(r.get('nilai',0))
            total_sks += sks; total_bobot += val * sks
        except: pass
    ipk = round(total_bobot/total_sks,2) if total_sks>0 else 0
    s += f"IPK: {ipk} | Total SKS: {total_sks}\n"
    export_txt(f"exports/transkrip_{nim}.txt", s)
    print("Transkrip diexport.")

def ajukan_krs(nim):
    sem = input("Semester yang diajukan (contoh: 3): ").strip()
    mk_list = input("Masukkan MK (pisah koma): ").strip()
    append_txt_row('data/krs_requests.txt', {"nim":nim,"semester":sem,"list_mk":mk_list,"status":"Pending"})
    print("KRS diajukan. Tunggu verifikasi dosen/ admin.")

def ajukan_bimbingan(nim):
    dos = input("Masukkan ID Dosen pembimbing: ").strip()
    topik = input("Topik bimbingan: ").strip()
    idb = gen_bimbingan_id()
    append_txt_row('data/bimbingan.txt', {"id_bim":idb,"nim":nim,"dosen_id":dos,"topik":topik,"tanggal_request":date.today().isoformat(),"status":"Pending","catatan":""})
    print("Bimbingan diajukan (ID:", idb, ").")

def gen_bimbingan_id():
    import random, string
    return "BIM" + ''.join(random.choice(string.digits) for _ in range(6))

def cek_spp(nim):
    rows = read_txt('data/spp.txt')
    my = [r for r in rows if r.get('nim')==nim]
    if not my:
        print("Belum ada catatan SPP.")
        return
    for r in my:
        print(f"- Tahun:{r.get('tahun')} | Jumlah:{r.get('jumlah')} | Terbayar:{r.get('terbayar')} | Status:{r.get('status')}")

def elibrary_search():
    q = input("Cari buku (judul/pengarang/penerbit/subjek/nomor_panggil/isbn): ").strip()
    results = search_ebooks(q, field="all")
    if not results:
        print("Tidak ditemukan.")
        return
    cols = read_txt('data/ebook_collections.txt')
    for b in results:
        print(f"\nJudul: {b.get('judul')} | Edisi: {b.get('edisi')} | Publikasi: {b.get('publikasi')} | ISBN: {b.get('isbn')} | Call: {b.get('nomor_panggil')} | Bahasa: {b.get('bahasa')} | Subjek: {b.get('subjek')}")
        # list collections
        for c in cols:
            if c.get('isbn') == b.get('isbn'):
                print(f"  * Barcode:{c.get('barcode')} | Lokasi:{c.get('lokasi')} | Akses:{c.get('akses')} | Status:{c.get('status')}")

def lihat_bus():
    rows = read_txt('data/bus_routes.txt')
    for r in rows:
        print(f"- {r.get('route_id')} | {r.get('from')} -> {r.get('to')} | {r.get('departure_time')}-{r.get('arrival_time')} | status:{r.get('status')}")

def lihat_profil(nim):
    rows = read_txt('data/mahasiswa.txt')
    for r in rows:
        if r.get('nim')==nim:
            print("=== PROFIL MAHASISWA ===")
            for k,v in r.items():
                print(f"{k}: {v}")
            return
    print("Profil tidak ditemukan.")

def lihat_notif(role):
    notes = read_notifications_for(role)
    if not notes:
        print("Belum ada notifikasi.")
        return
    for n in notes:
        print(f"- {n.get('date')} | {n.get('title')} | {n.get('message')}")
