"""Roda DENTRO da Action `align`. Para cada pedido em align_in/*.json ({"eps": ["ep01", ...]}), transcreve
media/<ep>/audio/NNN.mp3 com faster-whisper (palavras com tempo) e alinha com o texto do roteiro
(episodes/<ep>/falas.json). Grava media/<ep>/audio/NNN.words.json = [[palavra, inicio, fim], ...]."""
import difflib, glob, json, os, re, unicodedata
from faster_whisper import WhisperModel

model = WhisperModel('small', device='cpu', compute_type='int8')


def norm(w):
    w = unicodedata.normalize('NFKD', w.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in w if not unicodedata.combining(c)))


def align(script, heard):
    sw = script.split()
    sn = [norm(w) for w in sw]
    hn = [norm(w) for w, _, _ in heard]
    times = [None] * len(sw)
    sm = difflib.SequenceMatcher(a=sn, b=hn, autojunk=False)
    for a, b, size in sm.get_matching_blocks():
        for k in range(size):
            times[a + k] = (heard[b + k][1], heard[b + k][2])
    # palavras sem par (números falados por extenso etc.): reparte o tempo entre os vizinhos conhecidos
    end_all = heard[-1][2] if heard else 0.0
    i = 0
    while i < len(sw):
        if times[i] is None:
            j = i
            while j < len(sw) and times[j] is None:
                j += 1
            t0 = times[i - 1][1] if i > 0 else 0.0
            t1 = times[j][0] if j < len(sw) else end_all
            n = j - i
            step = max(t1 - t0, 0.01) / n
            for k in range(n):
                times[i + k] = (t0 + k * step, t0 + (k + 1) * step)
            i = j
        else:
            i += 1
    return [[w, round(a, 3), round(b, 3)] for w, (a, b) in zip(sw, times)]


for f in sorted(glob.glob('align_in/*.json')):
    for ep in json.load(open(f))['eps']:
        falas = json.load(open(f'episodes/{ep}/falas.json'))
        for mp3 in sorted(glob.glob(f'media/{ep}/audio/[0-9][0-9][0-9].mp3')):
            i = int(os.path.basename(mp3)[:3])
            out = mp3[:-4] + '.words.json'
            if os.path.exists(out) or i >= len(falas):
                continue
            segs, _ = model.transcribe(mp3, language='pt', word_timestamps=True, beam_size=5)
            heard = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
            json.dump(align(falas[i], heard), open(out, 'w'), ensure_ascii=False)
            print('ok', ep, i, len(heard), flush=True)
    os.remove(f)
