# ======================================================================
# 1. Variabel dan Tipe Data
# ======================================================================
# a. Membuat tiga variabel bertipe data: int, float, str, dan list
# Tipe data integer (bilangan bulat)
jumlah_siswa = 30
tahun_lahir = 2000
kode_pos = 16411

# Tipe data float (bilangan desimal)
suhu_ruangan = 25.7
nilai_akhir = 85.5
harga_barang = 15000.50

# Tipe data string (teks)
nama_siswa = "Ali"
alamat = "Jalan Merdeka No. 10"
judul_buku = "Belajar Python"

# Tipe data list (kumpulan data)
daftar_buah = ["Apel", "Jeruk", "Mangga"]
nilai_siswa = [90, 85, 92]
item_belanja = ["Sabun", "Sampo", "Pasta Gigi"]

# b. Menampilkan tipe datanya dengan fungsi type()
print("--- 1. Variabel dan Tipe Data ---")
print("\nMenampilkan tipe data variabel:")
print(f"'jumlah_siswa' memiliki tipe data: {type(jumlah_siswa)}")
print(f"'suhu_ruangan' memiliki tipe data: {type(suhu_ruangan)}")
print(f"'nama_siswa' memiliki tipe data: {type(nama_siswa)}")
print(f"'daftar_buah' memiliki tipe data: {type(daftar_buah)}")

# ======================================================================
# 2. List dan Manipulasi
# ======================================================================
print("--- 2. List dan Manipulasi ---")

# a. Buat list belanja
belanjaan = ["beras", "minyak", "telur"]
print(f"List belanja awal: {belanjaan}")

# b. Kemudian tambahkan item gula dan kopi menggunakan fungsi.
belanjaan.append("gula")
belanjaan.append("kopi")
print(f"List belanja setelah ditambahkan: {belanjaan}")

# c. Tampilkan semua item dengan perulangan
print("\nItem-item yang ada di keranjang belanja:")
for item in belanjaan:
  print(f"- {item}")
  
print("\n" + "="*50 + "\n")

# ======================================================================
# 3. Dictionary
# ======================================================================
print("--- 3. Dictionary ---")

# a. Buat dictionary harga belanjaan
harga_belanjaan = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
}

# b. Hitung dan tampilkan total harga semua belanjaan.
total_harga = 0
for harga in harga_belanjaan.values():
  total_harga += harga

print(f"Total harga dari semua belanjaan adalah: Rp{total_harga:,}")

print("\n" + "="*50 + "\n")

# ======================================================================
# 4. Fungsi
# ======================================================================
print("--- 4. Fungsi ---")

# a. Buat fungsi untuk menghitung luas persegi panjang
def hitung_luas_persegi_panjang(panjang, lebar):
  """
  Fungsi untuk menghitung luas dan keliling persegi panjang.
  
  Args:
    panjang (float): Panjang persegi panjang.
    lebar (float): Lebar persegi panjang.
    
  Returns:
    tuple: Mengembalikan luas dan keliling.
  """
  luas = panjang * lebar
  keliling = 2 * (panjang + lebar)
  return luas, keliling

# Contoh penggunaan fungsi
panjang_persegi = 10
lebar_persegi = 5
luas_persegi, keliling_persegi = hitung_luas_persegi_panjang(panjang_persegi, lebar_persegi)

print(f"Sebuah persegi panjang dengan panjang {panjang_persegi} dan lebar {lebar_persegi}:")
print(f"  - Luasnya: {luas_persegi}")
print(f"  - Kelilingnya: {keliling_persegi}")

print("\n" + "="*50 + "\n")

# ======================================================================
# 5. Percabangan
# ======================================================================
print("--- 5. Percabangan ---")

# a. Minta pengguna memasukkan usia, tampilkan kategori usia
try:
  usia = int(input("Masukkan usia Anda: "))

  if 0 <= usia <= 13:
    print("Kategori usia: Anak")
  elif 14 <= usia <= 24:
    print("Kategori usia: Remaja")
  elif 25 <= usia <= 49:
    print("Kategori usia: Dewasa")
  elif usia >= 50:
    print("Kategori usia: Lansia")
  else:
    print("Usia yang Anda masukkan tidak valid.")

except ValueError:
  print("Input yang Anda masukkan bukan angka. Silakan coba lagi.")