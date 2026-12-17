import os
from kivy import kivy_data_dir
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput

FONT = os.path.join(kivy_data_dir, "fonts", "RobotoMono-Regular.ttf")
Window.softinput_mode = "below_target"


def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


def ke_angka(teks):
    """Ubah teks ke angka bulat > 0, kalau tidak valid kembalikan None."""
    try:
        nilai = int(teks)
    except ValueError:
        return None
    return nilai if nilai > 0 else None


class Kasir:
    def __init__(self, tulis):
        self.tulis = tulis          # fungsi untuk mencetak ke layar
        self.keranjang = []         # array item belanja
        self.state = "menu"
        self.nama = ""
        self.harga = 0
        self.prompt = ""
        self.tampil_menu()

    # ---------- tampilan ----------
    def tampil_menu(self):
        self.tulis("\n=== SISTEM KASIR SEDERHANA (TERMINAL) ===")
        self.tulis("1. Tambah Item (Nama, Harga, Qty)")
        self.tulis("2. Tampilkan Daftar Belanja & Total")
        self.tulis("3. Proses Pembayaran & Cetak Struk")
        self.tulis("4. Keluar")
        self.tanya("menu", "Pilih menu [1-4]: ")

    def tanya(self, state, prompt):
        self.state = state
        self.prompt = prompt
        self.tulis(prompt, akhir="")

    def total(self):
        t = 0
        for item in self.keranjang:
            t += item["harga"] * item["qty"]
        return t

    def tabel(self):
        self.tulis("No|Item      |Qty|Harga    |Subtotal")
        for i, it in enumerate(self.keranjang, start=1):
            sub = it["harga"] * it["qty"]
            self.tulis(f"{i:<2}|{it['nama']:<10.10}|{it['qty']:<3}|"
                       f"{rupiah(it['harga']):<9}|{rupiah(sub)}")
        self.tulis(f"Total Bayar: {rupiah(self.total())}")

    # ---------- proses input ----------
    def proses(self, teks):
        teks = teks.strip()
        self.tulis(teks)  # tampilkan input di baris prompt

        if self.state == "menu":
            if teks == "1":
                self.tanya("nama", "Nama item: ")
            elif teks == "2":
                if not self.keranjang:
                    self.tulis("Keranjang masih kosong.")
                else:
                    self.tabel()
                self.tampil_menu()
            elif teks == "3":
                if not self.keranjang:
                    self.tulis("Belum ada item. Tambah item dulu.")
                    self.tampil_menu()
                else:
                    self.tulis(f"Total belanja: {rupiah(self.total())}")
                    self.tanya("bayar", "Uang dibayar: ")
            elif teks == "4":
                self.tulis("Program selesai. Terima kasih!")
                Clock.schedule_once(lambda dt: App.get_running_app().stop(), 1.5)
                self.state = "selesai"
            else:
                self.tulis("Menu tidak valid, pilih 1-4.")
                self.tanya("menu", "Pilih menu [1-4]: ")

        elif self.state == "nama":
            if teks == "":
                self.tulis("Nama item tidak boleh kosong.")
                self.tanya("nama", "Nama item: ")
            else:
                self.nama = teks
                self.tanya("harga", "Harga (Rp): ")

        elif self.state == "harga":
            h = ke_angka(teks)
            if h is None:
                self.tulis("Harga harus angka bulat lebih dari 0.")
                self.tanya("harga", "Harga (Rp): ")
            else:
                self.harga = h
                self.tanya("qty", "Qty: ")

        elif self.state == "qty":
            q = ke_angka(teks)
            if q is None:
                self.tulis("Qty harus angka bulat lebih dari 0.")
                self.tanya("qty", "Qty: ")
            else:
                self.keranjang.append(
                    {"nama": self.nama, "harga": self.harga, "qty": q})
                self.tulis("Item berhasil ditambahkan.")
                self.tampil_menu()

        elif self.state == "bayar":
            b = ke_angka(teks)
            if b is None:
                self.tulis("Uang harus angka bulat lebih dari 0.")
                self.tanya("bayar", "Uang dibayar: ")
            elif b < self.total():
                self.tulis(f"Uang kurang {rupiah(self.total() - b)}.")
                self.tanya("bayar", "Uang dibayar: ")
            else:
                self.tulis("\n===== STRUK PEMBELIAN =====")
                self.tabel()
                self.tulis(f"Bayar    : {rupiah(b)}")
                self.tulis(f"Kembalian: {rupiah(b - self.total())}")
                self.tulis("=== TERIMA KASIH ===")
                self.keranjang.clear()
                self.tampil_menu()


class KasirApp(App):
    def build(self):
        self.title = "Kasir Sederhana"
        root = BoxLayout(orientation="vertical", padding=6, spacing=6)

        self.layar = Label(text="", font_name=FONT, font_size="12sp",
                           size_hint_y=None, halign="left", valign="top")
        self.layar.bind(width=lambda w, v: setattr(w, "text_size", (v, None)))
        self.layar.bind(texture_size=lambda w, v: setattr(w, "height", v[1]))

        self.scroll = ScrollView()
        self.scroll.add_widget(self.layar)

        self.kolom = TextInput(multiline=False, size_hint_y=None, height="44dp",
                               font_name=FONT, write_tab=False)
        self.kolom.bind(on_text_validate=self.kirim)

        root.add_widget(self.scroll)
        root.add_widget(self.kolom)

        self.kasir = Kasir(self.tulis)
        Clock.schedule_once(lambda dt: setattr(self.kolom, "focus", True), 0.3)
        return root

    def tulis(self, teks, akhir="\n"):
        self.layar.text += teks + akhir
        Clock.schedule_once(lambda dt: setattr(self.scroll, "scroll_y", 0), 0.05)

    def kirim(self, instance):
        teks = instance.text
        instance.text = ""
        self.kasir.proses(teks)
        Clock.schedule_once(lambda dt: setattr(self.kolom, "focus", True), 0.1)


KasirApp().run()
