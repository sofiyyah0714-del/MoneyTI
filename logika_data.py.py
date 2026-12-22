#Penulis : Muhammad Ayyas Attauhida (Pengembang Logika)
#Isi     : ambil_kategori(), validasi input, menambah transaksi ke daftar, serta menampilkan/memfilter daftar.

from logika_transaksi import (
    JENIS_VALID, KATEGORI_PEMASUKAN, KATEGORI_PENGELUARAN,
    validasi_jumlah, buat_transaksi,
)


def ambil_kategori(jenis):
    """Daftar kategori yang sah untuk jenis transaksi tertentu."""
    if jenis == "pemasukan":
        return KATEGORI_PEMASUKAN
    return KATEGORI_PENGELUARAN


def validasi_jenis_kategori(jenis, kategori):
    """
    Cek jenis valid dan kategori sesuai jenis.
    Return : tuple (valid: bool, pesan: str)
    """
    if jenis not in JENIS_VALID:
        return False, "Jenis harus 'pemasukan' atau 'pengeluaran'."
    kategori_sah = ambil_kategori(jenis)
    if kategori not in kategori_sah:
        return False, "Kategori untuk " + jenis + " harus salah satu dari: " + ", ".join(kategori_sah) + "."
    return True, "OK"


def validasi_input(nama, jenis, kategori, jumlah):
    """
    Validasi seluruh input transaksi.
    Return : tuple (valid: bool, pesan: str, data: dict | None)
             data berisi nilai yang sudah dibersihkan bila valid.
    """
    nama = str(nama).strip()
    jenis = str(jenis).strip().lower()
    kategori = str(kategori).strip().lower()

    if nama == "":
        return False, "Nama transaksi tidak boleh kosong.", None
    ok, pesan = validasi_jenis_kategori(jenis, kategori)
    if not ok:
        return False, pesan, None
    ok, pesan, angka = validasi_jumlah(jumlah)
    if not ok:
        return False, pesan, None
    return True, "OK", {"nama": nama, "jenis": jenis, "kategori": kategori, "jumlah": angka}


def tambah_transaksi(daftar, nama, jenis, kategori, jumlah):
    """
    Validasi input lalu simpan transaksi baru ke `daftar` (list of Transaksi).
    Return : tuple (berhasil: bool, pesan: str)
    """
    valid, pesan, data = validasi_input(nama, jenis, kategori, jumlah)
    if not valid:
        return False, pesan
    daftar.append(buat_transaksi(data))
    return True, "Transaksi '" + data["nama"] + "' berhasil dicatat."


def tampilkan_daftar_transaksi(daftar):
    """Ubah daftar objek Transaksi menjadi list of dict (siap ditampilkan)."""
    baris = []
    for transaksi in daftar:
        baris.append(transaksi.ke_dict())
    return baris


def filter_transaksi(daftar, jenis=None, kategori=None):
    """Ambil transaksi yang cocok dengan jenis dan/atau kategori (None = abaikan)."""
    hasil = []
    for transaksi in daftar:
        if jenis is not None and transaksi.jenis != jenis:
            continue
        if kategori is not None and transaksi.kategori != kategori:
            continue
        hasil.append(transaksi)
    return hasil
