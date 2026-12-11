import os
import time
import shutil
import subprocess

PURPLE = "\033[95m"
CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

SCENARIOS = {
    "1": (
        "Laporan Kolor Wanita",
        [
            "Halo, selamat siang.",
            "Ini adalah simulasi pengumuman dari pusat.",
            "Kami menerima laporan bahwa Anda telah mencuri kolor wanita.",
            "Mohon segera mengembalikan barang bukti tersebut.",
            "Terima kasih. Awokawok!"
        ]
    ),
    "2": (
        "Paket Misterius",
        [
            "Halo, selamat siang.",
            "Kami ingin mengonfirmasi paket misterius Anda.",
            "Paket tersebut berisi satu kilogram kerupuk dan tiga sandal sebelah kiri.",
            "Silakan tertawa karena ini cuma prank!"
        ]
    ),
    "3": (
        "Salah Alamat",
        [
            "Halo, permisi.",
            "Apakah benar ini rumah pemilik ayam yang suka rapat tengah malam?",
            "Maaf, sepertinya kami salah alamat.",
            "Tenang, ini hanya simulasi prank!"
        ]
    ),
    "4": (
        "Pengumuman Absurd",
        [
            "Perhatian, perhatian.",
            "Telah diumumkan bahwa Anda resmi menjadi ketua perkumpulan kaum rebahan.",
            "Rapat akan dilaksanakan di atas kasur masing-masing.",
            "Sekian pengumuman absurd hari ini!"
        ]
    )
}

def clear():
    os.system("clear")

def banner():
    print(PURPLE + r"""
╔══════════════════════════════════════╗
║          TAMA PRANK CALL             ║
║              TAMA-ID                 ║
║              VERSION 2.0             ║
╚══════════════════════════════════════╝
""" + RESET)

def speak(text):
    print(GREEN + "\n[SUARA PRANK] " + text + RESET)

    if shutil.which("termux-tts-speak"):
        subprocess.run(
            ["termux-tts-speak", "-l", "id", text],
            check=False
        )
    else:
        print(YELLOW + "[INFO] Termux:API belum tersedia." + RESET)
        print("Teks ditampilkan sebagai pengganti suara.")

def choose_scenario():
    print(CYAN + "\nPILIH SKENARIO" + RESET)

    for key, value in SCENARIOS.items():
        print(f"{key}. {value[0]}")

    choice = input("\nPilihan: ").strip()
    return SCENARIOS.get(choice)

def prank():
    clear()
    banner()

    number = input(CYAN + "Identitas nomor simulasi: " + RESET).strip()

    if not number:
        print(RED + "Nomor tidak boleh kosong!" + RESET)
        input("\nENTER untuk kembali...")
        return

    selected = choose_scenario()

    if not selected:
        print(RED + "Pilihan tidak tersedia!" + RESET)
        input("\nENTER untuk kembali...")
        return

    title, messages = selected

    clear()
    banner()

    print(YELLOW + "\nSIMULASI PANGGILAN" + RESET)
    print("Identitas:", number)
    print("Skenario:", title)

    print("\nIni bukan panggilan WhatsApp sungguhan.")
    print("Pastikan pendengar mengetahui dan menyetujui prank.")

    confirm = input(
        GREEN + "\nApakah pendengar sudah setuju? (y/n): " + RESET
    ).lower().strip()

    if confirm != "y":
        print(YELLOW + "Simulasi dibatalkan." + RESET)
        time.sleep(2)
        return

    print(CYAN + "\nSIMULASI DIMULAI" + RESET)

    for message in messages:
        speak(message)
        time.sleep(1)

    print(GREEN + "\nSIMULASI SELESAI!" + RESET)
    input("\nENTER untuk kembali ke menu...")

def main():
    while True:
        clear()
        banner()

        print("1. Mulai simulasi")
        print("2. Informasi")
        print("3. Keluar")

        choice = input("\nPilih menu: ").strip()

        if choice == "1":
            prank()

        elif choice == "2":
            clear()
            banner()
            print("TAMA PRANK CALL v2.0")
            print("Simulasi audio prank berbasis terminal.")
            print("Tidak melakukan panggilan WhatsApp.")
            input("\nENTER untuk kembali...")

        elif choice == "3":
            print(GREEN + "\nTerima kasih menggunakan TAMA-ID!" + RESET)
            break

        else:
            print(RED + "\nMenu tidak tersedia!" + RESET)
            time.sleep(1)

if __name__ == "__main__":
    main()
