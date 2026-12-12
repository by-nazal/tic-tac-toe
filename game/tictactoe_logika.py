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

def cari_langkah_menang(papan, simbol):
    """Cari kotak yang kalau diisi `simbol` langsung membuat menang."""
    for i in kotak_kosong(papan):
        papan[i] = simbol            # coba isi
        pemenang, _ = cek_pemenang(papan)
        papan[i] = ""                # kembalikan
        if pemenang == simbol:
            return i
    return None


def langkah_susah(papan):
    # 1. Kalau CPU bisa menang sekarang, ambil
    langkah = cari_langkah_menang(papan, CPU)
    if langkah is not None:
        return langkah

    # 2. Kalau pemain hampir menang, blokir
    langkah = cari_langkah_menang(papan, PEMAIN)
    if langkah is not None:
        return langkah

    # 3. Ambil tengah kalau kosong
    if papan[4] == "":
        return 4

    # 4. Ambil sudut, lalu sisi
    for i in [0, 2, 6, 8]:
        if papan[i] == "":
            return i
    for i in [1, 3, 5, 7]:
        if papan[i] == "":
            return i

def langkah_cpu(papan, level):
    """Dipanggil dari views.py. level: 'Mudah' atau 'Susah'.
    Return indeks kotak (0-8), atau None kalau papan penuh."""
    if papan_penuh(papan):
        return None
    if level.lower() == "susah":
        return langkah_susah(papan)
    return langkah_mudah(papan)