def bina_inventori(senarai_buku_bersih):
    """Menukar senarai buku menjadi dictionary inventori."""
    inventori = {}
    for buku in senarai_buku_bersih:
        id_buku = buku[0]
        inventori[id_buku] = (buku[1], buku[2], buku[3])
    return inventori

def kemaskini_stok(inventori, id_buku, jumlah_tambahan):
    """Mengemas kini stok buku secara dinamik (Haram Hardcoding)."""
    # Semakan 'in' sebelum ekstrak (Defensive Coding)
    if id_buku in inventori:
        tajuk, harga, stok_lama = inventori[id_buku]
        stok_baru = stok_lama + jumlah_tambahan
        inventori[id_buku] = (tajuk, harga, stok_baru)
    return inventori