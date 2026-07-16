def bersihkan_data(data_mentah):
    """Membersihkan string data mentah dan membina senarai bersih."""
    data_bersih_awal = data_mentah.strip()
    senarai_buku_mentah = data_bersih_awal.split(",")
    senarai_buku_bersih = []
    
    for buku in senarai_buku_mentah:
        maklumat = buku.split(":")
        
        id_buku = maklumat[0].strip().upper()                  
        tajuk_buku = maklumat[1].strip().title()               
        
        # Ditambah try-except untuk keselamatan (Defensive Coding)
        try:
            # Khusus Kumpulan M: buang ruang kosong pada harga "95. 00" -> "95.00"
            harga_str = maklumat[2].replace(" ", "").strip()
            harga = float(harga_str)                  
        except ValueError:
            harga = 0.0
            
        try:
            stok = int(maklumat[3].strip())                        
        except ValueError:
            stok = 0
            
        senarai_buku_bersih.append([id_buku, tajuk_buku, harga, stok])
        
    return senarai_buku_bersih