FastPrint Junior Programmer Test 

Repositori ini berisi hasil pengerjaan tes seleksi Junior Programmer untuk FastPrint. Proyek ini adalah aplikasi berbasis web menggunakan Django yang mengintegrasikan data dari API eksternal dan menyediakan fungsi manajemen produk (CRUD).

Fitur Utama
- Sinkronisasi Data API: Mengambil data produk secara otomatis dari API FastPrint menggunakan autentikasi dinamis (Username & Password MD5).
- Manajemen Produk (CRUD):
  - Create**: Menambah produk baru dengan kategori dan status.
  - Read: Menampilkan daftar produk dengan filter otomatis (Hanya menampilkan produk dengan status 'bisa dijual').
  - Update**: Mengubah detail produk yang sudah ada.
  - *elete**: Menghapus produk dengan konfirmasi JavaScript (Window Confirm).
- Validasi Input**: Menjamin harga hanya berupa angka dan form tidak boleh kosong.
- UI Bersih**: Menggunakan tabel yang rapi dan tombol aksi yang jelas.



Arsitektur Teknologi
- Backend**: Python 3.11 & Django 5.x
- Database**: SQLite3 (Dipilih karena portabilitas tinggi untuk keperluan review test).
- Library**: `requests` (API), `hashlib` (MD5), `cryptography` (Dependencies).


Cara Menjalankan Proyek:

1. Persiapan Lingkungan
Pastikan Python 3.11+ sudah terinstall di komputer Anda. Clone repositori ini:
git clone <link-repository-anda>
cd "untitled folder 2"

2. Instalasi Dependencies
Install framework Django dan library pendukung lainnya:
pip install django requests cryptography

3. Setup Database
Jalankan migrasi untuk membuat struktur tabel di SQLite:
python manage.py migrate

4. Import Data dari API FastPrint
Jalankan script khusus untuk menarik data dari API pusat ke database lokal Anda:
python import_data.py
Catatan: Script ini sudah dikonfigurasi untuk menangani format username dinamis dengan suffix C18 agar autentikasi berhasil.

5. Jalankan Aplikasi
python manage.py runserver
Buka browser dan akses: http://127.0.0.1:8000/


Struktur Proyek:
inventory/: App utama yang menangani logika Produk, Kategori, dan Status.
fastprint_test/: Folder konfigurasi utama Django (Settings, URLs).
import_data.py: Script standalone untuk sinkronisasi API.
templates/: Folder file HTML (UI).


Penjelasan Teknis 
Keamanan Hapus: Menggunakan atribut onclick="return confirm()" pada frontend untuk mencegah penghapusan data yang tidak disengaja.
Optimasi Database: Menggunakan get_or_create pada saat import data untuk mencegah duplikasi data Kategori dan Status.
Filter Bisnis: Sesuai instruksi tes, halaman utama secara otomatis menyaring data menggunakan .filter(status__nama_status='bisa dijual').


Dikembangkan oleh: Calvin Hosea
Posisi: Junior Programmer Test