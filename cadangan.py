def analisis_genre(genre_haziq, genre_siti):
    """Melakukan analisis set bagi genre buku."""
    genre_bersama = genre_haziq.intersection(genre_siti)
    genre_hanya_haziq = genre_haziq.difference(genre_siti)
    semua_genre = genre_haziq.union(genre_siti)
    
    return genre_bersama, genre_hanya_haziq, semua_genre