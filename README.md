# MoneyTI — Pencatat Keuangan Mahasiswa
Proyek Akhir Dasar-Dasar Pemrograman Kelompok 16 — STT Terpadu Nurul Fikri (Kelas TI02, Dosen: Bu Pudy Prima, S.T., M.Kom.)
Anggota: Syamindera Wahyu Dharmawan, Muhammad Ayyas Attauhida, Sofiyyah, Nasywah Rasyadah

# Deskripsi Singkat Aplikasi MoneyTI
MoneyTI adalah aplikasi pencatat keuangan berbasis Python yang dirancang untuk membantu mahasiswa mengelola keuangan pribadi dan untuk membantu mahasiswa yang sering tidak tahu ke mana uang sakunya habis karena tidak mencatat pengeluaran. Aplikasi ini digunakan untuk mencatat pemasukan dan pengeluaran sehari-hari, mengelompokkan transaksi berdasarkan kategori kebutuhan, serta memantau batas anggaran agar pengeluaran tidak melebihi jumlah yang telah direncanakan. 

# Tautan Aplikasi:
https://moneyti-vu4sldt4h5pu3cbmsayqqu.streamlit.app

## Fitur
1. **Pencatatan transaksi** — nama, jenis (pemasukan/pengeluaran), kategori, jumlah; input divalidasi.
2. **Ringkasan keuangan** — total pemasukan, total pengeluaran, sisa saldo.
3. **Pengeluaran per kategori** — total pengeluaran tiap kategori.
4. **Peringatan batas anggaran** — aman (< 80%), hampir habis (80–100%), melebihi batas (> 100%).

## Cara Pakai
1. Buka tautan **Aplikasi Live** di browser.
2. Masuk ke tab **Anggaran** terlebih dahulu untuk mengatur batas anggaran kategori pengeluaran.
3. Pindah ke tab **Catat** untuk mencatat pemasukan dan pengeluaran harian. 
Di tab catat ada fitur untuk memfilter daftar, mengosongkan semua transaksi atau menghapus satu transaksi yang ingin dipilih.
- **catatan saat menulis nominal di tab catat dan anggaran**: masukkan angka tanpa titik, misalnya `500000` untuk Rp500.000. (Jika ditulis dengan titik misal 10.000 hasil yang keluar nanti adalah Rp.10)
4. Buka tab **Ringkasan** untuk mengecek total pemasukan, total pengeluaran, sisa saldo, serta peringatan saldo negatif(kalau pengeluaran lebih besar dibandingkan dengan pemasukkan).
5. Buka tab **Per Kategori** untuk melihat akumulasi pengeluaran tiap kategori dan membandingkannya dengan status batas anggaran.

## Pembagian Tugas
1. Syamindera Wahyu Dharmawan (0110226088) | Analis dan Perancang | 
- `logika_transaksi.py`: konstanta, `format_rupiah()`, `ubah_ke_angka()`, `validasi_jumlah()`, `Transaksi`, `Pemasukan`, `Pengeluaran`, `buat_transaksi()` 

2. Muhammad Ayyas Attauhida (0110226158) | Pengembang Logika | 
- `logika_data.py`: `ambil_kategori()`, `validasi_jenis_kategori()`, `validasi_input()`, `tambah_transaksi()`, `tampilkan_daftar_transaksi()`, `filter_transaksi()`

3. Sofiyyah (0110226154) | Pengembang Antarmuka dan Deploy | 
- `logika_ringkasan.py`: `hitung_ringkasan()`, `hitung_pengeluaran_per_kategori()`; `app.py`; deploy 

4. Nasywah Rasyadah (0110226167) | Penguji dan Dokumentasi | 
- `logika_anggaran.py`: `cek_batas_anggaran()`, `hitung_persentase_anggaran()`; uji, README, slide |

## Referensi dan Penggunaan AI
- Streamlit Docs: Deploy your app; Welcome to Streamlit Community Cloud.
- **Penggunaan AI:** 
  1. Claude (Anthropic):
  - Digunakan untuk membantu menyusun kerangka kode awal logika dan pemecahan modul menjadi 4 file logika. Seluruh kode sudah dipelajari dan dapat dijelaskan oleh anggota kelompok.
  - Digunakan untuk memantu menyusun kerangka awal dan kode penuh antarmuka `app.py`.

  2. Gemini digunakan untuk membantu Gemini digunakan untuk membantu menambahkan fitur pada `app.py` seperti:
  - notifikasi pesan status aksi (jadi pesan statusnya tidak muncul sebentar dan hilang/diganti dengan pesan lain  pas kita tambahain transaksi atau aksi lainnya)  setelah tombol diklik, yaitu:
    1. Simpan transaksi — pesan berhasil atau gagal mencatat transaksi.
    2. Hapus satu transaksi — pesan konfirmasi kalau baris terpilih sudah dihapus.
    3. Kosongkan semua transaksi — pesan info atau sukses kalau daftar transaksi sudah dikosongkan.
    4. Simpan batas anggaran — pesan berhasil atau gagal menyimpan batas kategori.
  - Fitur hapus transaksi yang ingin dihapus
  - Catatan cara isi angka — ada teks bantuan untuk menulis nominal tanpa titik (misalnya 10000, bukan 10.000) agar kebaca sebagai 10.000.
