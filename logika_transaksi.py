"""
logika_transaksi.py
Penulis : Syamindera Wahyu Dharmawan (Analis dan Perancang)
Isi     : konstanta jenis/kategori, format_rupiah(), validasi jumlah, class
          Transaksi beserta turunannya (Pemasukan, Pengeluaran), dan buat_transaksi().
"""
import math

JENIS_VALID = ("pemasukan", "pengeluaran")
KATEGORI_PENGELUARAN = ("kos", "makan", "transportasi", "perlengkapan kuliah", "hiburan")
KATEGORI_PEMASUKAN = ("uang saku", "beasiswa", "lainnya")


def format_rupiah(angka):
    """Ubah angka menjadi teks rupiah, contoh: 1500000 -> 'Rp1.500.000'."""
    return "Rp" + f"{angka:,.0f}".replace(",", ".")


def ubah_ke_angka(nilai):
    """Ubah teks/angka menjadi float. Return None bila bukan angka yang sah."""
    try:
        angka = float(nilai)
    except (ValueError, TypeError):
        return None
    if not math.isfinite(angka):
        return None
    return angka


def validasi_jumlah(nilai):
    """
    Validasi jumlah uang (harus angka > 0).
    Return : tuple (valid: bool, pesan: str, jumlah: float)
    """
    if isinstance(nilai, str) and nilai.strip() == "":
        return False, "Jumlah tidak boleh kosong.", 0
    angka = ubah_ke_angka(nilai)
    if angka is None:
        return False, "Jumlah harus berupa angka (contoh: 50000).", 0
    if angka <= 0:
        return False, "Jumlah harus lebih dari 0.", 0
    return True, "OK", angka


class Transaksi:
    """Entitas utama: satu catatan transaksi keuangan."""

    def __init__(self, nama, jenis, kategori, jumlah):
        """Simpan data transaksi sebagai atribut objek."""
        self.nama = nama
        self.jenis = jenis
        self.kategori = kategori
        self.jumlah = jumlah

    def nilai_bertanda(self):
        """Pengaruh transaksi terhadap saldo (induk: bernilai positif)."""
        return self.jumlah

    def ke_dict(self):
        """Representasi baris tabel (dipakai konsol maupun st.dataframe)."""
        return {
            "Nama": self.nama,
            "Jenis": self.jenis,
            "Kategori": self.kategori,
            "Jumlah": format_rupiah(self.jumlah),
        }


class Pemasukan(Transaksi):
    """Class turunan: jenis otomatis 'pemasukan'."""

    def __init__(self, nama, kategori, jumlah):
        """Jenis otomatis 'pemasukan'."""
        super().__init__(nama, "pemasukan", kategori, jumlah)


class Pengeluaran(Transaksi):
    """Class turunan: jenis otomatis 'pengeluaran', mengurangi saldo."""

    def __init__(self, nama, kategori, jumlah):
        """Jenis otomatis 'pengeluaran'."""
        super().__init__(nama, "pengeluaran", kategori, jumlah)

    def nilai_bertanda(self):  # override method induk
        """Pengeluaran mengurangi saldo, jadi bernilai negatif."""
        return -self.jumlah


def buat_transaksi(data):
    """Buat objek Pemasukan/Pengeluaran dari dict hasil validasi_input()."""
    if data["jenis"] == "pemasukan":
        return Pemasukan(data["nama"], data["kategori"], data["jumlah"])
    return Pengeluaran(data["nama"], data["kategori"], data["jumlah"])
