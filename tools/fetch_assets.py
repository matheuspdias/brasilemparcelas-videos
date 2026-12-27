"""Roda DENTRO da Action `fetch-assets`. Para cada busca em assets_in/<ep>_*.json, procura no Wikimedia Commons,
fica só com licenças livres (CC0, CC BY, CC BY-SA, domínio público), baixa até n fotos em 1600 px para
media/<ep>/img/<chave>_<k>.jpg e registra autor e licença em media/<ep>/img/credits.json."""
import glob, json, os, re, time, urllib.parse, urllib.request

API = 'https://commons.wikimedia.org/w/api.php'
UA = {'User-Agent': 'brasilemparcelas-videos/1.0 (https://github.com/matheuspdias/brasilemparcelas-videos)'}
OK = re.compile(r'^(CC0|CC BY(-SA)? [0-9.]+|Public domain|PD.*)', re.I)


def get(params):
    url = API + '?' + urllib.parse.urlencode(params)
    for k in range(8):  # o Commons às vezes responde "too busy"
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            j = json.load(r)
        if 'error' not in j:
            break
        time.sleep(4 + 3 * k)
    return j


def plain(html):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html or '')).strip()


for f in sorted(glob.glob('assets_in/*.json')):
    spec = json.load(open(f))
    ep, n = spec['ep'], spec.get('n', 4)
    out = f'media/{ep}/img'
    os.makedirs(out, exist_ok=True)
    cpath = f'{out}/credits.json'
    credits = json.load(open(cpath)) if os.path.exists(cpath) else {}
    for key, q in spec['queries'].items():
        j = get({'action': 'query', 'generator': 'search', 'gsrsearch': q + ' filetype:bitmap', 'gsrnamespace': 6,
                 'gsrlimit': 25, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size', 'iiurlwidth': 1600,
                 'format': 'json'})
        pages = sorted(j.get('query', {}).get('pages', {}).values(), key=lambda p: p.get('index', 99))
        print(key, 'resultados', len(pages), str(j)[:200] if not pages else [(plain(((p.get('imageinfo') or [{}])[0]).get('extmetadata', {}).get('LicenseShortName', {}).get('value')), ((p.get('imageinfo') or [{}])[0]).get('width')) for p in pages[:6]], flush=True)
        k = 0
        for p in pages:
            ii = (p.get('imageinfo') or [{}])[0]
            md = ii.get('extmetadata', {})
            lic = plain(md.get('LicenseShortName', {}).get('value'))
            if not OK.match(lic) or ii.get('width', 0) < 1200 or ii.get('width', 0) < ii.get('height', 1):
                continue
            name = f'{key}_{k}.jpg'
            try:
                with urllib.request.urlopen(urllib.request.Request(ii['thumburl'], headers=UA), timeout=60) as r:
                    open(f'{out}/{name}', 'wb').write(r.read())
            except Exception as e:
                print('erro', key, e); continue
            credits[name] = {'titulo': p['title'], 'autor': plain(md.get('Artist', {}).get('value')),
                             'licenca': lic, 'pagina': ii.get('descriptionurl')}
            print('ok', name, lic, credits[name]['autor'][:40], flush=True)
            k += 1
            time.sleep(0.5)
            if k >= n:
                break
    for key, u in spec.get('urls', {}).items():  # fotos com URL direta (ex.: Unsplash), com crédito informado
        try:
            with urllib.request.urlopen(urllib.request.Request(u['url'], headers=UA), timeout=60) as r:
                open(f'{out}/{key}.jpg', 'wb').write(r.read())
            credits[key + '.jpg'] = {'titulo': u.get('titulo', key), 'autor': u['autor'], 'licenca': u['licenca'],
                                     'pagina': u.get('pagina', '')}
            print('ok', key, flush=True)
        except Exception as e:
            print('erro', key, e)
    json.dump(credits, open(cpath, 'w'), ensure_ascii=False, indent=1)
    os.remove(f)
