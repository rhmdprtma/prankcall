
import os
import time
import random

PURPLE = "\033[95m"
CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

def clear():
    os.system("clear")

def banner():
    print(PURPLE + r"""
╔══════════════════════════════════════╗
║          TAMA PRANK CALL             ║
║              TAMA-ID                 ║
║             VERSION 1.0              ║
╚══════════════════════════════════════╝
""" + RESET)

def prank_call():
    clear()
    banner()

    number = input(CYAN + "[?] Nomor WhatsApp target: " + RESET).strip()

    if not number:
        print(RED + "Nomor tidak boleh kosong!" + RESET)
        time.sleep(2)
        return

    print(YELLOW + "\n[!] SIMULASI PANGGILAN" + RESET)
    print("[!] Nomor:", number)
    print("\nPenerima harus menyetujui sebelum audio prank diputar.")
    input(GREEN + "\nTekan ENTER untuk memulai simulasi..." + RESET)

    clear()
    banner()

    print(GREEN + "\n       SIMULASI PANGGILAN" + RESET)
    print(CYAN + f"\n       {number}" + RESET)
    print(YELLOW + "\n       PANGGILAN TERHUBUNG" + RESET)

    input("\nTekan ENTER jika penerima sudah menyetujui audio...")

    messages = [
        "Halo, selamat siang.",
        "Ini dari pusat.",
        "Kami menerima laporan bahwa Anda telah mencuri kolor wanita.",
        "Mohon segera mengembalikan barang bukti tersebut.",
        "Terima kasih. Awokawok!"
    ]

    for message in messages:
        print(GREEN + "\n[SUARA PRANK] " + message + RESET)
        time.sleep(2)

    print(CYAN + "\n[SIMULASI SELESAI]" + RESET)
    input("\nTekan ENTER untuk kembali...")

while True:
    clear()
    banner()
    print("1. Mulai Prank Call (Simulasi)")
    print("2. Keluar")

    choice = input("\nPilih menu: ")

    if choice == "1":
        prank_call()
    elif choice == "2":
        print(GREEN + "\nTerima kasih sudah menggunakan TAMA PRANK CALL!" + RESET)
        break
    else:
        print(RED + "\nPilihan tidak tersedia!" + RESET)
        time.sleep(1)
