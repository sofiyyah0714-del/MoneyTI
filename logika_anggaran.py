#Penulis : Nasywah Rasyadah (Penguji dan Dokumentasi)
#Isi     : batas anggaran per kategori, persentase pemakaian, dan peringatan.

from logika_transaksi import KATEGORI_PENGELUARAN, format_rupiah, validasi_jumlah

AMBANG_HAMPIR_HABIS = 80  # persen

BATAS_DEFAULT = {
    "kos": 800000,
    "makan": 600000,
    "transportasi": 200000,
    "perlengkapan kuliah": 150000,
    "hiburan": 100000,
}


def atur_batas_anggaran(batas, kategori, nilai):
    """
    Set batas anggaran suatu kategori pada dict `batas` (diubah langsung).
    Return : tuple (berhasil: bool, pesan: str)
    """
    kategori = str(kategori).strip().lower()
    if kategori not in KATEGORI_PENGELUARAN:
        return False, "Kategori tidak dikenal. Pilih: " + ", ".join(KATEGORI_PENGELUARAN) + "."
    ok, pesan, angka = validasi_jumlah(nilai)
    if not ok:
        return False, pesan
    batas[kategori] = angka
    return True, "Batas " + kategori + " diatur menjadi " + format_rupiah(angka) + "."


def hitung_persentase_anggaran(terpakai, batas):
    """Persentase pemakaian anggaran. Batas <= 0 dianggap tidak ada batas (0.0)."""
    if batas <= 0:
        return 0.0
    return terpakai / batas * 100


def tentukan_status(persen):
    """Tentukan status anggaran dari persentase pemakaian."""
    if persen > 100:
        return "melebihi batas"
    if persen >= AMBANG_HAMPIR_HABIS:
        return "hampir habis"
    return "aman"


def buat_pesan(status, terpakai, batas):
    """Susun pesan peringatan sesuai status anggaran."""
    if status == "melebihi batas":
        return "PERINGATAN: melebihi batas " + format_rupiah(terpakai - batas) + "!"
    if status == "hampir habis":
        return "Hati-hati, anggaran hampir habis (sisa " + format_rupiah(batas - terpakai) + ")."
    return "Aman (sisa " + format_rupiah(batas - terpakai) + ")."


def kumpulkan_kategori(pengeluaran_per_kategori, batas_per_kategori):
    """Daftar kategori yang punya batas ATAU punya pengeluaran (tanpa duplikat)."""
    semua = list(batas_per_kategori.keys())
    for kategori in pengeluaran_per_kategori:
        if kategori not in semua:
            semua.append(kategori)
    return semua


def analisis_batas(terpakai, batas):
    """
    Hitung persen, status, dan pesan untuk satu kategori.
    batas None berarti kategori belum punya batas.
    Return : tuple (persen, status, pesan)
    """
    if batas is None:
        return 0.0, "tanpa batas", "Belum ada batas anggaran untuk kategori ini."
    persen = hitung_persentase_anggaran(terpakai, batas)
    status = tentukan_status(persen)
    return persen, status, buat_pesan(status, terpakai, batas)


def cek_satu_kategori(kategori, terpakai, batas):
    """Return : dict {kategori, terpakai, batas, persen, status, pesan}."""
    persen, status, pesan = analisis_batas(terpakai, batas)
    return {
        "kategori": kategori,
        "terpakai": terpakai,
        "batas": batas,
        "persen": round(persen, 1),
        "status": status,
        "pesan": pesan,
    }


def cek_batas_anggaran(pengeluaran_per_kategori, batas_per_kategori):
    """
    Bandingkan pengeluaran tiap kategori dengan batasnya.
    Status: 'aman' (<80%), 'hampir habis' (80-100%), 'melebihi batas' (>100%),
            'tanpa batas' (kategori belum punya batas).
    Return : list of dict (lihat cek_satu_kategori)
    """
    hasil = []
    for kategori in kumpulkan_kategori(pengeluaran_per_kategori, batas_per_kategori):
        terpakai = pengeluaran_per_kategori.get(kategori, 0)
        batas = batas_per_kategori.get(kategori)
        hasil.append(cek_satu_kategori(kategori, terpakai, batas))
    return hasil
