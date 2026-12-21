"""
logika_ringkasan.py
Penulis : Sofiyyah (Pengembang Antarmuka dan Deploy)
Isi     : ringkasan saldo dan ringkasan pengeluaran per kategori.
"""


def hitung_ringkasan(daftar):
    """
    Jumlahkan pemasukan & pengeluaran lalu hitung sisa saldo.
    Saldo dihitung lewat nilai_bertanda() tiap objek (polymorphism):
    Pemasukan bernilai +, Pengeluaran bernilai - (method di-override).
    Return : dict {"total_pemasukan", "total_pengeluaran", "saldo"}
    """
    total_pemasukan = 0
    total_pengeluaran = 0
    saldo = 0
    for transaksi in daftar:
        if transaksi.jenis == "pemasukan":
            total_pemasukan += transaksi.jumlah
        else:
            total_pengeluaran += transaksi.jumlah
        saldo += transaksi.nilai_bertanda()
    return {
        "total_pemasukan": total_pemasukan,
        "total_pengeluaran": total_pengeluaran,
        "saldo": saldo,
    }


def hitung_pengeluaran_per_kategori(daftar):
    """
    Total pengeluaran per kategori dengan perulangan biasa.
    Kunci dictionary = kategori, nilai = total pengeluaran kategori itu.
    Return : dict {kategori: total}
    """
    hasil = {}
    for transaksi in daftar:
        if transaksi.jenis == "pengeluaran":
            hasil[transaksi.kategori] = hasil.get(transaksi.kategori, 0) + transaksi.jumlah
    return hasil
