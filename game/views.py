import random
from django.shortcuts import render, redirect
from .tictactoe_logika import (
    papan_baru, cek_pemenang, papan_penuh, kotak_kosong, PEMAIN, CPU
)

STATUS_AWAL = f'Giliran Kamu ({PEMAIN})'


def index(request):
    # Inisialisasi state awal di session
    request.session.setdefault('papan', papan_baru())
    request.session.setdefault('skor', {PEMAIN: 0, CPU: 0, 'Seri': 0})
    request.session.setdefault('level', 'Susah')
    request.session.setdefault('status', STATUS_AWAL)
    request.session.setdefault('selesai', False)
    request.session.setdefault('garis_menang', [])

    papan = request.session['papan']
    skor = request.session['skor']
    level = request.session['level']
    status = request.session['status']
    selesai = request.session['selesai']
    garis_menang = request.session['garis_menang']

    if request.method == 'POST':
        # Ganti tingkat kesulitan (Mudah / Susah)
        if 'level' in request.POST:
            level = request.POST.get('level')
            papan = papan_baru()
            selesai = False
            garis_menang = []
            status = STATUS_AWAL

        # Pemain mengklik kotak papan
        elif 'kotak' in request.POST and not selesai:
            try:
                idx = int(request.POST.get('kotak'))
            except (TypeError, ValueError):
                idx = -1

            if 0 <= idx <= 8 and papan[idx] == '':
                papan[idx] = PEMAIN
                pemenang, garis = cek_pemenang(papan)

                if pemenang == PEMAIN:
                    status = 'Selamat! Kamu Menang!'
                    skor[PEMAIN] += 1
                    selesai = True
                    garis_menang = garis
                elif papan_penuh(papan):
                    status = 'Permainan Seri!'
                    skor['Seri'] += 1
                    selesai = True
                else:
                    # Giliran CPU (SEMENTARA: acak, belum ada langkah_cpu)
                    papan[random.choice(kotak_kosong(papan))] = CPU
                    pemenang, garis = cek_pemenang(papan)

                    if pemenang == CPU:
                        status = 'CPU Menang! Coba Lagi.'
                        skor[CPU] += 1
                        selesai = True
                        garis_menang = garis
                    elif papan_penuh(papan):
                        status = 'Permainan Seri!'
                        skor['Seri'] += 1
                        selesai = True
                    else:
                        status = STATUS_AWAL

        request.session['papan'] = papan
        request.session['skor'] = skor
        request.session['level'] = level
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
    request.session['papan'] = papan_baru()
    request.session['status'] = STATUS_AWAL
    request.session['selesai'] = False
    request.session['garis_menang'] = []
    request.session.modified = True
    return redirect('index')


def reset_skor(request):
    request.session['papan'] = papan_baru()
    request.session['skor'] = {PEMAIN: 0, CPU: 0, 'Seri': 0}
    request.session['status'] = STATUS_AWAL
    request.session['selesai'] = False
    request.session['garis_menang'] = []
    request.session.modified = True
    return redirect('index')