import random

# Papan = list 9 isi, indeks 0-8:
#  0 | 1 | 2
#  3 | 4 | 5
#  6 | 7 | 8
# Isi tiap kotak: "" (kosong), "X" (pemain), "O" (CPU)

PEMAIN = "X"
CPU = "O"

# 8 garis kemenangan: 3 baris, 3 kolom, 2 diagonal
GARIS_MENANG = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6],
]


def papan_baru():
    return [""] * 9


def cek_pemenang(papan):
    """Return (simbol_pemenang, garis) kalau ada yang menang.
    Kalau belum ada, return (None, None)."""
    for garis in GARIS_MENANG:
        a, b, c = garis
        if papan[a] != "" and papan[a] == papan[b] == papan[c]:
            return papan[a], garis
    return None, None


def papan_penuh(papan):
    return "" not in papan


def kotak_kosong(papan):
    return [i for i in range(9) if papan[i] == ""]


def langkah_mudah(papan):
    return random.choice(kotak_kosong(papan))


def langkah_cpu(papan, level):
    """Dipanggil dari views.py. level: 'mudah' atau 'susah'.
    Return indeks kotak (0-8), atau None kalau papan penuh."""
    if papan_penuh(papan):
        return None
    return langkah_mudah(papan)