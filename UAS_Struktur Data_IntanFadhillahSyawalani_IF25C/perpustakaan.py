import csv
import os
from collections import deque

# =========================
# LINKED LIST
# =========================

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def to_list(self):
        result = []
        current = self.head

        while current:
            result.append(current.data)
            current = current.next

        return result


antrian_peminjaman = deque()


FILE_NAME = "buku.csv"


def buat_file_jika_belum_ada():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "ID",
                "Judul",
                "Penulis",
                "Tahun",
                "Kategori",
                "Status"
            ])


def baca_data():
    linked_list = LinkedList()

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            linked_list.append(row)

    return linked_list.to_list()


def simpan_data(data):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "ID",
            "Judul",
            "Penulis",
            "Tahun",
            "Kategori",
            "Status"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for item in data:
            writer.writerow(item)


def tambah_buku():
    print("\n=== TAMBAH BUKU ===")

    id_buku = input("ID Buku : ")
    judul = input("Judul : ")
    penulis = input("Penulis : ")
    tahun = input("Tahun : ")
    kategori = input("Kategori : ")

    data = baca_data()

    buku_baru = {
        "ID": id_buku,
        "Judul": judul,
        "Penulis": penulis,
        "Tahun": tahun,
        "Kategori": kategori,
        "Status": "Tersedia"
    }

    data.append(buku_baru)

    simpan_data(data)

    print("Buku berhasil ditambahkan!")


def tampilkan_buku():
    data = baca_data()

    print("\n=== DAFTAR BUKU ===")

    if len(data) == 0:
        print("Belum ada data.")
        return

    for buku in data:
        print(
            f"{buku['ID']} | "
            f"{buku['Judul']} | "
            f"{buku['Penulis']} | "
            f"{buku['Tahun']} | "
            f"{buku['Kategori']} | "
            f"{buku['Status']}"
        )


def cari_buku():
    data = baca_data()

    keyword = input("\nMasukkan Judul Buku: ").lower()

    ditemukan = False

    for buku in data:
        if keyword in buku["Judul"].lower():

            print("\nBuku ditemukan:")
            print(buku)

            ditemukan = True

    if not ditemukan:
        print("Buku tidak ditemukan.")


def update_buku():
    data = baca_data()

    id_buku = input("\nMasukkan ID Buku yang ingin diubah: ")

    for buku in data:
        if buku["ID"] == id_buku:

            print("Data ditemukan!")

            buku["Judul"] = input("Judul Baru : ")
            buku["Penulis"] = input("Penulis Baru : ")
            buku["Tahun"] = input("Tahun Baru : ")
            buku["Kategori"] = input("Kategori Baru : ")

            simpan_data(data)

            print("Data berhasil diupdate!")
            return

    print("ID tidak ditemukan.")


def hapus_buku():
    data = baca_data()

    id_buku = input("\nMasukkan ID Buku yang akan dihapus: ")

    data_baru = []

    ditemukan = False

    for buku in data:
        if buku["ID"] != id_buku:
            data_baru.append(buku)
        else:
            ditemukan = True

    simpan_data(data_baru)

    if ditemukan:
        print("Data berhasil dihapus.")
    else:
        print("ID tidak ditemukan.")


def sort_judul():
    data = baca_data()

    n = len(data)

    for i in range(n):
        for j in range(0, n - i - 1):

            if data[j]["Judul"] > data[j + 1]["Judul"]:
                data[j], data[j + 1] = data[j + 1], data[j]

    print("\n=== DATA TERURUT BERDASARKAN JUDUL ===")

    for buku in data:
        print(
            f"{buku['ID']} | "
            f"{buku['Judul']} | "
            f"{buku['Status']}"
        )

def pinjam_buku():
    data = baca_data()

    id_buku = input("\nMasukkan ID Buku: ")
    nama = input("Nama Peminjam: ")

    for buku in data:
        if buku["ID"] == id_buku:

            if buku["Status"] == "Dipinjam":
                print("Buku sedang dipinjam.")
                return

            buku["Status"] = "Dipinjam"

            antrian_peminjaman.append(nama)

            simpan_data(data)

            print("Buku berhasil dipinjam.")
            return

    print("ID buku tidak ditemukan.")

def kembalikan_buku():
    data = baca_data()

    id_buku = input("\nMasukkan ID Buku: ")

    for buku in data:
        if buku["ID"] == id_buku:

            buku["Status"] = "Tersedia"

            simpan_data(data)

            print("Buku berhasil dikembalikan.")
            return

    print("ID tidak ditemukan.")

def lihat_antrian():
    print("\n=== ANTRIAN PEMINJAMAN ===")

    if len(antrian_peminjaman) == 0:
        print("Tidak ada antrian.")
        return

    for i, nama in enumerate(antrian_peminjaman, start=1):
        print(f"{i}. {nama}")

def menu():

    buat_file_jika_belum_ada()

    while True:

        print("\n")
        print("=" * 40)
        print("SISTEM MANAJEMEN PERPUSTAKAAN")
        print("=" * 40)

        print("1. Tambah Buku")
        print("2. Tampilkan Buku")
        print("3. Cari Buku")
        print("4. Update Buku")
        print("5. Hapus Buku")
        print("6. Urutkan Judul Buku")
        print("7. Pinjam Buku")
        print("8. Kembalikan Buku")
        print("9. Lihat Antrian")
        print("0. Keluar")

        pilihan = input("Pilih Menu: ")

        if pilihan == "1":
            tambah_buku()

        elif pilihan == "2":
            tampilkan_buku()

        elif pilihan == "3":
            cari_buku()

        elif pilihan == "4":
            update_buku()

        elif pilihan == "5":
            hapus_buku()

        elif pilihan == "6":
            sort_judul()

        elif pilihan == "7":
            pinjam_buku()

        elif pilihan == "8":
            kembalikan_buku()

        elif pilihan == "9":
            lihat_antrian()

        elif pilihan == "0":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid.")


menu()