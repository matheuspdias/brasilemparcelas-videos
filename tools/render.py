"""Renderiza um episódio: uma cena por fala, duração = áudio da fala + pausa.
uso: python3 tools/render.py ep01 [--only 3,4] [--estimate]
Saída: build/<ep>/video.mp4 (1920x1080, 30 fps, com narração).
"""
import importlib
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, '.')
from engine.base import W, H, FPS

GAP = 0.35  # respiro entre falas (s)


def durations(ep, n, estimate):
    tsv = f'episodes/{ep}/tts.tsv'
    if not estimate and os.path.exists(tsv):
        d = {}
        for r in open(tsv):
            if r.strip():
                i, _, _, dur = r.rstrip('\n').split('\t')
                d[int(i)] = float(dur)
        if len(d) == n:
            return [d[i] for i in range(n)]
        raise SystemExit(f'tts.tsv tem {len(d)} de {n} falas')
    import json
    import glob
    spec = json.load(open(sorted(glob.glob(f'tts_in/{ep}_*.json'))[-1]))
    return [len(j['text'].split()) / 2.6 for j in spec['jobs']]


def render_scene(args):
    ep, i, D, out = args
    m = importlib.import_module(f'episodes.{ep}_scenes')
    f = m.SCENES[i]
    tmp = out[:-4] + '.tmp.mp4'
    nframes = int(round(D * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast',
                          '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for k in range(nframes):
        t = k / FPS
        im = f(t, D)
        b = im.tobytes()
        p.stdin.write(b)
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f'ffmpeg falhou na cena {i}')
    os.replace(tmp, out)
    return i


def main():
    ep = sys.argv[1]
    only = None
    if '--only' in sys.argv:
        only = {int(x) for x in sys.argv[sys.argv.index('--only') + 1].split(',')}
    estimate = '--estimate' in sys.argv
    m = importlib.import_module(f'episodes.{ep}_scenes')
    n = len(m.SCENES)
    durs = durations(ep, n, estimate)
    out = f'build/{ep}'
    os.makedirs(f'{out}/scenes', exist_ok=True)
    jobs = []
    for i in range(n):
        if only and i not in only:
            continue
        jobs.append((ep, i, round((durs[i] + GAP) * FPS) / FPS, f'{out}/scenes/{i:03d}.mp4'))
    with ProcessPoolExecutor(max_workers=os.cpu_count()) as ex:
        for i in ex.map(render_scene, jobs):
            print('cena', i, 'ok', flush=True)
    if only:
        return
    with open(f'{out}/list.txt', 'w') as fh:
        for i in range(n):
            fh.write(f"file 'scenes/{i:03d}.mp4'\n")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/list.txt',
                    '-c', 'copy', f'{out}/video_mudo.mp4'], check=True)
    if estimate:
        return
    # áudio: cada fala + pausa, em sequência
    parts = []
    for i in range(n):
        wav = f'{out}/a{i:03d}.wav'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'media/{ep}/audio/{i:03d}.mp3',
                        '-af', f'apad=whole_dur={round((durs[i] + GAP) * FPS) / FPS}', '-ar', '44100', '-ac', '2', wav], check=True)
        parts.append(wav)
    with open(f'{out}/alist.txt', 'w') as fh:
        for w in parts:
            fh.write(f"file '{os.path.basename(w)}'\n")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/alist.txt',
                    '-c', 'pcm_s16le', f'{out}/narracao.wav'], check=True)
    tmp = f'{out}/video.tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{out}/video_mudo.mp4', '-i', f'{out}/narracao.wav',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                    '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, f'{out}/video.mp4')
    print('pronto:', f'{out}/video.mp4')


if __name__ == '__main__':
    main()
