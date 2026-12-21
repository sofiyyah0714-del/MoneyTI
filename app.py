"""
app.py - Antarmuka Streamlit MoneyTI.
File ini HANYA tampilan: semua perhitungan dan validasi ada di modul logika_*.py.
Data transaksi disimpan di st.session_state agar bertahan selama sesi.
"""
import streamlit as st

from logika_transaksi import (
    JENIS_VALID, KATEGORI_PEMASUKAN, KATEGORI_PENGELUARAN, format_rupiah,
)
from logika_data import (
    ambil_kategori, tambah_transaksi, tampilkan_daftar_transaksi, filter_transaksi,
)
from logika_ringkasan import hitung_ringkasan, hitung_pengeluaran_per_kategori
from logika_anggaran import BATAS_DEFAULT, atur_batas_anggaran, cek_batas_anggaran

SEMUA_KATEGORI = list(KATEGORI_PEMASUKAN) + list(KATEGORI_PENGELUARAN)


def siapkan_state():
    """Isi session_state saat pertama kali aplikasi dibuka."""
    if "daftar" not in st.session_state:
        st.session_state.daftar = []
    if "batas" not in st.session_state:
        st.session_state.batas = dict(BATAS_DEFAULT)
    if "notif_catat" not in st.session_state:
        st.session_state.notif_catat = None
    if "notif_batas" not in st.session_state:
        st.session_state.notif_batas = None


def set_notif(key, berhasil, pesan):
    """Simpan notifikasi agar tetap tampil setelah st.rerun()."""
    st.session_state[key] = (berhasil, pesan)


def tampil_notif(key):
    """Tampilkan lalu bersihkan notifikasi sekali pakai."""
    notif = st.session_state.get(key)
    if notif is None:
        return
    berhasil, pesan = notif
    if berhasil:
        st.success(pesan)
    else:
        st.error(pesan)
    st.session_state[key] = None


def tampil_hasil(berhasil, pesan):
    """Tampilkan pesan sukses atau error dari fungsi logika."""
    if berhasil:
        st.success(pesan)
    else:
        st.error(pesan)


def label_transaksi(idx, item):
    """Buat label unik per indeks agar nama transaksi yang sama tetap bisa dibedakan."""
    return (
        f"#{idx + 1} | {item.nama} "
        f"({item.jenis}, {item.kategori}) - {format_rupiah(item.jumlah)}"
    )


def form_transaksi():
    """Form pencatatan transaksi; penyimpanan lewat tambah_transaksi()."""
    # jenis di luar form agar pilihan kategori ikut berubah saat jenis diganti
    jenis = st.selectbox("Jenis transaksi", JENIS_VALID)
    with st.form("form_transaksi"):
        nama = st.text_input("Nama transaksi")
        kategori = st.selectbox("Kategori", ambil_kategori(jenis))
        jumlah = st.number_input("Jumlah (Rp)", min_value=0, step=1000, value=0,
        help="Masukkan angka tanpa titik (contoh: 10000, bukan 10.000).")
        st.caption("Masukkan tanpa titik, contoh: 10000 untuk Rp10.000.")
        kirim = st.form_submit_button("Simpan transaksi")
    if kirim:
        berhasil, pesan = tambah_transaksi(st.session_state.daftar, nama, jenis, kategori, jumlah)
        set_notif("notif_catat", berhasil, pesan)
        st.rerun()


def tombol_kosongkan():
    """Tombol untuk mengosongkan semua transaksi."""
    if st.button("Kosongkan semua transaksi"):
        st.session_state.daftar = []
        set_notif("notif_catat", True, "Semua transaksi berhasil dikosongkan.")
        st.rerun()


def hapus_satu_transaksi():
    """Hapus satu transaksi terpilih berdasarkan indeks asli di st.session_state.daftar."""
    daftar = st.session_state.daftar
    if len(daftar) == 0:
        return

    st.divider()
    st.markdown("**Hapus satu transaksi**")
    idx_pilih = st.selectbox(
        "Pilih transaksi yang ingin dihapus",
        options=list(range(len(daftar))),
        format_func=lambda i: label_transaksi(i, daftar[i]),
        key="pilih_hapus_transaksi",
    )

    if st.button("Hapus transaksi terpilih", key=f"btn_hapus_{idx_pilih}"):
        dihapus = daftar.pop(idx_pilih)
        st.session_state.daftar = daftar
        set_notif("notif_catat", True, f"Transaksi '{dihapus.nama}' berhasil dihapus.")
        st.rerun()


def pilih_filter(label, opsi):
    """Selectbox filter. Return None bila 'semua' dipilih."""
    pilihan = st.selectbox(label, ["semua"] + list(opsi))
    if pilihan == "semua":
        return None
    return pilihan


def tampil_daftar():
    """Daftar transaksi dengan filter jenis dan kategori."""
    jenis = pilih_filter("Filter jenis", JENIS_VALID)
    kategori = pilih_filter("Filter kategori", SEMUA_KATEGORI)
    hasil = filter_transaksi(st.session_state.daftar, jenis, kategori)
    if len(hasil) == 0:
        st.info("Belum ada transaksi yang cocok.")
    else:
        st.dataframe(tampilkan_daftar_transaksi(hasil))


def tampil_catat():
    """Fitur 1: pencatatan transaksi + daftar transaksi + hapus satuan."""
    st.subheader("Catat Transaksi")
    tampil_notif("notif_catat")
    form_transaksi()
    tombol_kosongkan()
    st.subheader("Daftar Transaksi")
    tampil_daftar()
    hapus_satu_transaksi()


def tampil_ringkasan():
    """Fitur 2: total pemasukan, total pengeluaran, sisa saldo."""
    st.subheader("Ringkasan Keuangan")
    ringkasan = hitung_ringkasan(st.session_state.daftar)
    st.metric("Total pemasukan", format_rupiah(ringkasan["total_pemasukan"]))
    st.metric("Total pengeluaran", format_rupiah(ringkasan["total_pengeluaran"]))
    st.metric("Sisa saldo", format_rupiah(ringkasan["saldo"]))
    if ringkasan["saldo"] < 0:
        st.warning("Saldo negatif: pengeluaranmu lebih besar dari pemasukan.")


def tampil_per_kategori():
    """Fitur 3: total pengeluaran per kategori."""
    st.subheader("Pengeluaran per Kategori")
    per_kategori = hitung_pengeluaran_per_kategori(st.session_state.daftar)
    if len(per_kategori) == 0:
        st.info("Belum ada pengeluaran.")
        return
    baris = []
    for kategori, total in per_kategori.items():
        baris.append({"Kategori": kategori, "Total": format_rupiah(total)})
    st.table(baris)


def form_batas():
    """Form mengatur batas anggaran satu kategori."""
    with st.form("form_batas"):
        kategori = st.selectbox("Kategori", KATEGORI_PENGELUARAN)
        nilai = st.number_input("Batas anggaran (Rp)", min_value=0, step=10000, value=0,
        help="Masukkan angka tanpa titik (contoh: 500000, bukan 500.000).")
        st.caption("Masukkan tanpa titik, contoh: 500000 untuk Rp500.000.")
        kirim = st.form_submit_button("Simpan batas")
    if kirim:
        berhasil, pesan = atur_batas_anggaran(st.session_state.batas, kategori, nilai)
        set_notif("notif_batas", berhasil, pesan)
        st.rerun()


def teks_batas(batas):
    """Teks batas anggaran; '-' bila kategori belum punya batas."""
    if batas is None:
        return "-"
    return format_rupiah(batas)


def baris_anggaran(hasil):
    """Ubah hasil cek_batas_anggaran() menjadi baris tabel."""
    baris = []
    for h in hasil:
        baris.append({
            "Kategori": h["kategori"],
            "Terpakai": format_rupiah(h["terpakai"]),
            "Batas": teks_batas(h["batas"]),
            "Pemakaian (%)": h["persen"],
            "Status": h["status"],
        })
    return baris


def tampil_peringatan(hasil):
    """Tampilkan pesan merah/kuning untuk kategori yang bermasalah."""
    for h in hasil:
        if h["status"] == "melebihi batas":
            st.error(h["kategori"] + ": " + h["pesan"])
        elif h["status"] == "hampir habis":
            st.warning(h["kategori"] + ": " + h["pesan"])


def tampil_anggaran():
    """Fitur 4: atur batas anggaran dan tampilkan peringatan."""
    st.subheader("Peringatan Batas Anggaran")
    tampil_notif("notif_batas")
    form_batas()
    per_kategori = hitung_pengeluaran_per_kategori(st.session_state.daftar)
    hasil = cek_batas_anggaran(per_kategori, st.session_state.batas)
    st.table(baris_anggaran(hasil))
    tampil_peringatan(hasil)


def main():
    """Susun halaman: judul dan 4 tab fitur."""
    st.set_page_config(page_title="MoneyTI", page_icon="💰")
    st.title("MoneyTI")
    st.caption("Pencatat pemasukan, pengeluaran, dan anggaran keuangan mahasiswa")
    siapkan_state()

    tab1, tab2, tab3, tab4 = st.tabs(["Catat", "Ringkasan", "Per Kategori", "Anggaran"])
    with tab1:
        tampil_catat()
    with tab2:
        tampil_ringkasan()
    with tab3:
        tampil_per_kategori()
    with tab4:
        tampil_anggaran()


main()