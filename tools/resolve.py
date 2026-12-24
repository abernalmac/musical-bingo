import json, sys, time, unicodedata, urllib.parse, urllib.request
sys.path.insert(0, __file__.rsplit('/',1)[0])
from candidates import EN, ES, CA
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c)[0] in 'LN')
def search(artist, title):
    q = urllib.parse.urlencode({'term': f'{artist} {title}', 'entity':'song','limit':25,'country':'ES'})
    for _ in range(3):
        try:
            return json.load(urllib.request.urlopen('https://itunes.apple.com/search?'+q, timeout=20))['results']
        except Exception as e: time.sleep(3)
    return []
out=[]
for lang, lst in (('en',EN),('es',ES),('ca',CA)):
    for cand in lst:
        artist, title = cand[:2]
        prefer = cand[2].lower() if len(cand) > 2 else None
        res=[r for r in search(artist,title) if r.get('previewUrl')]
        na, nt = norm(artist), norm(title)
        BAD=('remix','babies','karaoke','live','directo','instrumental','cover','tribute','acoustic','acustic','versio','version','guitars','spanglish','with ','feat.','directe','en vivo','en directo','remaster 20')
        def score(r):
            t=r['trackName'].lower(); a=r['artistName'].lower()
            pref = 0 if not prefer or prefer in (t + ' ' + r.get('collectionName','').lower()) else 100
            return pref + sum(b in t for b in BAD)*10 + sum(b in a for b in ('babies','karaoke','tribute','mestiza'))*50 + len(t)/100
        ok=[r for r in res if na[:6] in norm(r['artistName']) and nt[:10] in norm(r['trackName'])]
        best=min(ok,key=score) if ok else None
        if best:
            out.append(dict(lang=lang,title=title,artist=artist,itTitle=best['trackName'],itArtist=best['artistName'],trackId=best['trackId'],preview=best['previewUrl'],art=best.get('artworkUrl100','')))
            print(f"OK  {lang} {artist} - {title}  =>  {best['artistName']} - {best['trackName']}")
        else:
            print(f"MISS {lang} {artist} - {title}  cands: {[ (r['artistName'],r['trackName']) for r in res[:3]]}")
        time.sleep(0.4)
json.dump(out, open('tools/resolved.json','w'), ensure_ascii=False, indent=1)
