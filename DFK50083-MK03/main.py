import pembersihan
import inventori
import cadangan
import pesanan

def main():
    # Menggunakan string data mentah Kumpulan M
    data_mentah = "   b037:eTiKa tEachInG a.i.:52.00:8 , b038:cYbEr wArFaRe mOdEn:95. 00:3 , b039:pEnGuRuSaN iT:41.90:0  "

    # Panggil modul pembersihan
    senarai_buku_bersih = pembersihan.bersihkan_data(data_mentah)

    # Panggil modul inventori
    data_inventori = inventori.bina_inventori(senarai_buku_bersih)

    # Kemaskini stok secara dinamik (menggantikan hardcoding asal kamu)
    data_inventori = inventori.kemaskini_stok(data_inventori, "B038", 10)

    # Operasi Set asal kamu
    genre_haziq = {"Teknologi", "Sains", "Biografi", "Fiksyen"}
    genre_siti = {"Masakan", "Sains", "Novel", "Teknologi", "Kesihatan"}
    genre_bersama, genre_hanya_haziq, semua_genre = cadangan.analisis_genre(genre_haziq, genre_siti)

    # Proses Pesanan (diubah suai mengikut ID buku Kumpulan M supaya ada hasil)
    pesanan_pelanggan = ["B037", "B039", "B037", "B999"]
    data_inventori, jumlah_bil, buku_gagal_dibeli = pesanan.proses_pesanan(data_inventori, pesanan_pelanggan)

    # 100% Format print asal laporan akhir kamu
    print("\n" + "="*50)
    print("HASIL LAPORAN AKHIR")
    print("="*50)

    print("1. Keadaan Akhir Inventori:")
    for k, v in data_inventori.items():
        print(f"   - {k}: {v}")

    print("\n2. Hasil Analisis Set (Genre):")
    print(f"   - Genre diminati bersama: {genre_bersama}")
    print(f"   - Genre hanya diminati Haziq: {genre_hanya_haziq}")
    print(f"   - Semua genre: {semua_genre}")

    print(f"\n3. Nilai Akhir Jumlah Bil: RM{jumlah_bil:.2f}")

    print(f"4. Senarai Buku Gagal Dibeli: {buku_gagal_dibeli}")
    print("="*50)

if __name__ == "__main__":
    main()