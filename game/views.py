from django.shortcuts import render, redirect
from .tictactoe_logika import cek_pemenang, langkah_cpu

LEVEL_VALID = ('Mudah', 'Susah')


def index(request):
    # Inisialisasi state awal di session
    if 'papan' not in request.session:
        request.session['papan'] = [''] * 9

    # Pastikan dictionary skor ada dan memiliki key lengkap ('X', 'O', 'Seri')
    skor = request.session.get('skor')
    if not isinstance(skor, dict):
        skor = {}
    skor.setdefault('X', 0)
    skor.setdefault('O', 0)
    skor.setdefault('Seri', 0)
    request.session['skor'] = skor

    if 'level' not in request.session:
        request.session['level'] = 'Susah'
    if 'status' not in request.session:
        request.session['status'] = 'Giliran Kamu (X)'
    if 'selesai' not in request.session:
        request.session['selesai'] = False
    if 'garis_menang' not in request.session:
        request.session['garis_menang'] = []

    papan = request.session['papan']
    level = request.session['level']
    status = request.session['status']
    selesai = request.session['selesai']
    garis_menang = request.session['garis_menang']

    if request.method == 'POST':
        # Ganti tingkat kesulitan (Mudah / Susah)
        if 'level' in request.POST:
            level_baru = request.POST.get('level')
            if level_baru in LEVEL_VALID:
                level = level_baru
            request.session['level'] = level
            papan = [''] * 9
            selesai = False
            garis_menang = []
            status = 'Giliran Kamu (X)'

        # Pemain (X) mengklik kotak papan
        elif 'kotak' in request.POST and not selesai:
            try:
                idx = int(request.POST.get('kotak', -1))
            except ValueError:
                idx = -1

            if 0 <= idx <= 8 and papan[idx] == '':
                papan[idx] = 'X'
                pemenang, kombinasi = cek_pemenang(papan)

                if pemenang == 'X':
                    status = 'Selamat! Kamu Menang!'
                    skor['X'] += 1
                    selesai = True
                    garis_menang = kombinasi
                elif '' not in papan:
                    status = 'Permainan Seri!'
                    skor['Seri'] += 1
                    selesai = True
                else:
                    # Giliran CPU (O)
                    posisi_cpu = langkah_cpu(papan, level)
                    if posisi_cpu is not None:
                        papan[posisi_cpu] = 'O'
                    pemenang, kombinasi = cek_pemenang(papan)

                    if pemenang == 'O':
                        status = 'CPU Menang! Coba Lagi.'
                        skor['O'] += 1
                        selesai = True
                        garis_menang = kombinasi
                    elif '' not in papan:
                        status = 'Permainan Seri!'
                        skor['Seri'] += 1
                        selesai = True
                    else:
                        status = 'Giliran Kamu (X)'

        request.session['papan'] = papan
        request.session['skor'] = skor
        request.session['status'] = status
        request.session['selesai'] = selesai
        request.session['garis_menang'] = garis_menang
        request.session.modified = True
        return redirect('index')

    context = {
        'papan': papan,
        'skor': skor,
        'level': level,
        'status': status,
        'selesai': selesai,
        'garis_menang': garis_menang,
    }
    return render(request, 'game/index.html', context)


def lanjut(request):
    request.session['papan'] = [''] * 9
    request.session['status'] = 'Giliran Kamu (X)'
    request.session['selesai'] = False
    request.session['garis_menang'] = []
    request.session.modified = True
    return redirect('index')


def reset_skor(request):
    request.session['papan'] = [''] * 9
    request.session['skor'] = {'X': 0, 'O': 0, 'Seri': 0}
    request.session['status'] = 'Giliran Kamu (X)'
    request.session['selesai'] = False
    request.session['garis_menang'] = []
    request.session.modified = True
    return redirect('index')