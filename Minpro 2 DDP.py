
from prettytable import PrettyTable
import stdiomask

users = {
    "staff": {"password": 12345, "role": "Staff"},
    "anggota": {"password": 67890, "role": "Anggota"},
}

jadwal_piket = {
    1: {"Nama": "Arham", "Hari": "Senin", "Tugas": "Bersihkan Kulkas"},
    2: {"Nama": "Milo", "Hari": "Selasa", "Tugas": "Sikat WC"},
    3: {"Nama": "Dika", "Hari": "Rabu", "Tugas": "Pel Lantai"},
    4: {"Nama": "Agun", "Hari": "Kamis", "Tugas": "Cuci Alat Masak"},
    5: {"Nama": "Ade", "Hari": "Jumat", "Tugas": "Buang Sampah"},
}

#Func menampilkan jadwal/read
def tampilkan_jadwal():
    if not jadwal_piket:
        print("Jadwal masih kosong.")
        return
    table = PrettyTable()
    table.field_names = ["ID", "Nama", "Hari", "Tugas"]
    for i, data in jadwal_piket.items():
        table.add_row([i, data["Nama"], data["Hari"], data["Tugas"]])
    print(table)

#tambah jadwal/create
def tambah_jadwal():
    try:
        nama = input("Masukkan Nama: ")
        hari = input("Masukkan Hari: ")
        tugas = input("Masukkan Tugas: ")
        new_id = max(jadwal_piket.keys(), default=0) + 1
        jadwal_piket[new_id] = {"Nama": nama, "Hari": hari, "Tugas": tugas}
        print("✅ Jadwal berhasil ditambahkan!")
    except Exception as e:
        print("Terjadi kesalahan:", e)
    except KeyboardInterrupt:
        print("\nJangan klik ctrl+c yah")
    except EOFError:
        print("\nJangan klik ctrl+z yah")

#ubah jadwal/update
def ubah_jadwal():
    try:
        tampilkan_jadwal()
        idx = int(input("Masukkan ID yang ingin diubah: "))
        if idx in jadwal_piket:
            nama = input("Nama baru: ")
            hari = input("Hari baru: ")
            tugas = input("Tugas baru: ")
            jadwal_piket[idx] = {"Nama": nama, "Hari": hari, "Tugas": tugas}
            print("✅ Jadwal berhasil diubah!")
        else:
            print("ID tidak ditemukan.")
    except ValueError:
        print("⚠ ID harus berupa angka!")
    except Exception as e:
        print("Terjadi kesalahan:", e)
    except KeyboardInterrupt:
        print("\nJangan klik ctrl+c yah")
    except EOFError:
            print("\nJangan klik ctrl+z yah")

#hapus jadwal/delete
def hapus_jadwal():
    try:
        tampilkan_jadwal()
        idx = int(input("Masukkan ID yang ingin dihapus: "))
        if idx in jadwal_piket:
            del jadwal_piket[idx]
            print("✅ Jadwal berhasil dihapus!")
        else:
            print("ID tidak ditemukan.")
    except ValueError:
        print("⚠ ID harus berupa angka!")
    except Exception as e:
        print("Terjadi kesalahan:", e)
    except KeyboardInterrupt:
        print("\nJangan klik ctrl+c yah")
    except EOFError:
        print("\nJangan klik ctrl+z yah")

#func untuk login
def login():
    print("=== Sistem Login Jadwal Piket Asrama ===")
    attempts = 3

    while attempts > 0:
        username = input("Username (staff/anggota): ").lower()
        try:
            pw_input = stdiomask.getpass("Password (hanya angka): ")
            password = int(pw_input) 
        except ValueError:
            print("⚠ Password harus berupa angka!\n")
            attempts -= 1
            print(f"Sisa kesempatan: {attempts}")
            continue
        except Exception as e:
            print("Terjadi kesalahan saat input password:", e)
            attempts -= 1
            print(f"Sisa kesempatan: {attempts}")
        except KeyboardInterrupt:
            print("\nJangan klik ctrl+c yah")
        except EOFError:
            print("\nJangan klik ctrl+z yah")
            continue

        if username in users and users[username]["password"] == password:
            print(f"✅ Login berhasil sebagai {users[username]['role']}")
            return users[username]["role"]
        else:
            attempts -= 1
            print("❌ Username atau password salah.")
            print(f"Sisa kesempatan: {attempts}\n")

    print("❌ Kesempatan login habis. Program dihentikan.")
    return None

#func menu utama nya
def main():
    role = login()
    if not role:
        return

    while True:
        print("\n=== Menu Jadwal Piket Asrama ===")
        print("1. Lihat Jadwal Piket")
        if role == "Staff":
            print("2. Tambah Jadwal Piket")
            print("3. Ubah Jadwal Piket")
            print("4. Hapus Jadwal Piket")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tampilkan_jadwal()
        elif pilihan == "2" and role == "Staff":
            tambah_jadwal()
        elif pilihan == "3" and role == "Staff":
            ubah_jadwal()
        elif pilihan == "4" and role == "Staff":
            hapus_jadwal()
        elif pilihan == "0":
            print("Keluar dari program. 👋")
            break
        else:
            print("❌ Pilihan tidak valid atau tidak punya akses.")

main()
