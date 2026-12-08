import random

menang = [[0, 1, 2], [3, 4, 5], [6, 7, 8],
          [0, 3, 6], [1, 4, 7], [2, 5, 8],
          [0, 4, 8], [2, 4, 6]]


def kosong(papan):
    hasil = []
    for i in range(9):
        if papan[i] == " ":
            hasil.append(i)
    return hasil


def cek_menang(papan, pemain):
    for g in menang:
        if papan[g[0]] == pemain and papan[g[1]] == pemain and papan[g[2]] == pemain:
            return g
    return []


def cari_menang(papan, pemain):
    # cari kotak yang bikin pemain itu langsung menang
    for i in kosong(papan):
        papan[i] = pemain
        hasil = cek_menang(papan, pemain)
        papan[i] = " "
        if len(hasil) > 0:
            return i
    return -1


def langkah_cpu(papan, level="susah"):
    # LEVEL MUDAH: CPU hanya memilih kotak kosong secara acak
    if level == "mudah":
        pilihan_kosong = kosong(papan)
        if len(pilihan_kosong) > 0:
            return random.choice(pilihan_kosong)
        return -1

    # LEVEL SUSAH: CPU menggunakan strategi prioritas (menang -> blokir -> tengah -> sudut)
    i = cari_menang(papan, "cpu")
    if i != -1:
        return i

    i = cari_menang(papan, "kamu")
    if i != -1:
        return i

    if papan[4] == " ":
        return 4

    pilihan = []
    for i in [0, 2, 6, 8]:
        if papan[i] == " ":
            pilihan.append(i)
    if len(pilihan) == 0:
        pilihan = kosong(papan)
    return random.choice(pilihan)