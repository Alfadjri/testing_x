
import tkinter as tk
from tkinter import messagebox


def tampilan_popup():
    root = tk.Tk()
    root.withdraw()

    jumlah_popup = 1
    batas_popup = 16

    while True:
        keluar = messagebox.askyesno(
            "Konfirmasi",
            f"Apakah Anda ingin keluar dari program?\n\n"
            f"Simulasi jumlah dialog: {jumlah_popup}",
            parent=root
        )

        if keluar:
            jumlah_popup = min(jumlah_popup * 2, batas_popup)

            print(f"Jumlah simulasi dialog: {jumlah_popup}")

            if not messagebox.askyesno(
                "Simulasi",
                f"Pertumbuhan dialog mencapai {jumlah_popup}.\n"
                "Lanjutkan simulasi?",
                parent=root
            ):
                break

        else:
            print("Program masih berjalan.")

    root.destroy()


if __name__ == "__main__":
    tampilan_popup()
