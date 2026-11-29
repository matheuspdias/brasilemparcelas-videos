"""Renderiza os cortes verticais de um episódio: python3 tools/render_cut.py ep01 [nome]
Saída: build/<ep>/cortes/<nome>.mp4 (1080x1920, 30 fps, legenda queimada, áudio normalizado)."""
import importlib, json, os, subprocess, sys
sys.path.insert(0, '.')
from engine.base import FPS

GAP = 0.25


def durs(ep):
    return {int(r.split('\t')[0]): float(r.rstrip('\n').split('\t')[-1]) for r in open(f'episodes/{ep}/tts.tsv') if r.strip()}


def main():
    ep = sys.argv[1]
    only = sys.argv[2] if len(sys.argv) > 2 else None
    m = importlib.import_module(f'episodes.{ep}_cortes')
    out = f'build/{ep}/cortes'
    os.makedirs(out, exist_ok=True)
    cache_d, cache_t = {}, {}
    for nome, titulo, segs in m.CORTES:
        if only and nome != only:
            continue
        tmpdir = f'{out}/{nome}_tmp'
        os.makedirs(tmpdir, exist_ok=True)
        vparts, aparts = [], []
        for k, (sep, i, fn) in enumerate(segs):
            if sep not in cache_d:
                cache_d[sep] = durs(sep)
                cache_t[sep] = json.load(open(f'episodes/{sep}/falas.json'))
            D = round((cache_d[sep][i] + GAP) * FPS) / FPS
            said = cache_t[sep][i]
            wpath = f'media/{sep}/audio/{i:03d}.words.json'
            from engine import legenda
            words = json.load(open(wpath)) if os.path.exists(wpath) else legenda.estimate(said, D)
            if not os.path.exists(wpath):
                print('aviso: sem tempos de palavra para', sep, i, flush=True)
            vp = f'{tmpdir}/v{k:02d}.mp4'
            p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                                  '-s', f'{m.VW}x{m.VH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset',
                                  'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', vp], stdin=subprocess.PIPE)
            for n in range(int(round(D * FPS))):
                t = n / FPS
                im = fn(t, D)
                from PIL import ImageDraw
                legenda.draw(ImageDraw.Draw(im), words, t, m.VW / 2, 1470)
                p.stdin.write(im.tobytes())
            p.stdin.close(); p.wait()
            ap = f'{tmpdir}/a{k:02d}.wav'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'media/{sep}/audio/{i:03d}.mp3', '-af',
                            f'apad=whole_dur={D}', '-ar', '48000', '-ac', '2', ap], check=True)
            vparts.append(vp); aparts.append(ap)
        for lst, parts in (('v.txt', vparts), ('a.txt', aparts)):
            with open(f'{tmpdir}/{lst}', 'w') as fh:
                fh.writelines(f"file '{os.path.basename(x)}'\n" for x in parts)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmpdir}/v.txt',
                        '-c', 'copy', f'{tmpdir}/v.mp4'], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmpdir}/a.txt',
                        '-c', 'pcm_s16le', f'{tmpdir}/a.wav'], check=True)
        tmp = f'{out}/{nome}.tmp.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{tmpdir}/v.mp4', '-i', f'{tmpdir}/a.wav', '-map',
                        '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp], check=True)
        os.replace(tmp, f'{out}/{nome}.mp4')
        print('pronto', nome, flush=True)


if __name__ == '__main__':
    main()
