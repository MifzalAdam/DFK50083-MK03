def proses_pesanan(inventori, pesanan_pelanggan):
    """Memproses transaksi pesanan pelanggan."""
    jumlah_bil = 0.0
    buku_gagal_dibeli = []

    for id_pesanan in pesanan_pelanggan:
        if id_pesanan not in inventori:
            print(f"Ralat: Buku {id_pesanan} tidak wujud!")
            buku_gagal_dibeli.append(id_pesanan)
        
        else:
            tajuk, harga, stok = inventori[id_pesanan]
            
            if stok > 0:
                jumlah_bil += harga                    
                stok_baru = stok - 1                  
                inventori[id_pesanan] = (tajuk, harga, stok_baru)
                
            else:
                print(f"Maaf, Buku {tajuk} telah habis stok!")
                buku_gagal_dibeli.append(id_pesanan)
                
    return inventori, jumlah_bil, buku_gagal_dibeli