#!/usr/bin/env python3
"""Fetches established-tool scores for every benchmark variant, so AlphaGenome 2 is compared with what is used today.

  SpliceAI   Broad lookup service; max delta score over transcripts of the variant's gene (distance 500, masked)
  Pangolin   same service; max |splice gain| or |splice loss| over the gene's transcripts
  CADD v1.7  UW API; PHRED score (SNVs; indels where the API returns them)
  phyloP     100-vertebrate conservation at the variant position (UCSC), max over deleted bases for indels

Polite to public services: few parallel requests, retries with back-off, everything cached on disk so reruns are free.
"""
import gzip, json, sys, time, random, hashlib, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np, pandas as pd, requests

V = pd.read_csv(sys.argv[1]); OUT = Path(sys.argv[2]); CACHE = OUT / 'cache'; CACHE.mkdir(parents=True, exist_ok=True)
V['key'] = V['chrom'] + ':' + V['pos'].astype(str) + ':' + V['ref'] + '>' + V['alt']
U = V.drop_duplicates('key')[['key', 'chrom', 'pos', 'ref', 'alt', 'gene']].reset_index(drop=True)
HDR = {'User-Agent': 'academic-research-benchmark'}

def get_json(url, tries=6, timeout=120):
    last = None
    for i in range(tries):
        try:
            r = requests.get(url, timeout=timeout, headers=HDR)
            if r.status_code == 200: return r.json()
            last = f'HTTP {r.status_code}'
            if r.status_code in (400, 404): break
        except Exception as e:                                      # noqa: BLE001
            last = e
        time.sleep(2 * 2 ** i + random.random())
    raise RuntimeError(f'{url[:90]}: {last}')

def cached(tag, key, fn):
    p = CACHE / tag / (hashlib.sha1(key.encode()).hexdigest()[:16] + '.json')
    if p.exists(): return json.loads(p.read_text())
    out = fn(); p.parent.mkdir(exist_ok=True); p.write_text(json.dumps(out)); return out

def spliceai(r):
    q = f'{r["chrom"]}-{r["pos"]}-{r["ref"]}-{r["alt"]}'
    d = cached('spliceai', q, lambda: get_json(f'https://spliceai-38-xwkwwwxdwq-uc.a.run.app/spliceai/?hg=38&variant={q}&distance=500&mask=1'))
    best_g, best_any = None, None
    for s in d.get('scores', []):
        v = max(float(s.get(k, 0) or 0) for k in ('DS_AG', 'DS_AL', 'DS_DG', 'DS_DL'))
        best_any = v if best_any is None else max(best_any, v)
        if str(s.get('g_name', '')).upper() == r['gene'].upper(): best_g = v if best_g is None else max(best_g, v)
    return dict(spliceai=best_g if best_g is not None else best_any, spliceai_gene_matched=best_g is not None)

def pangolin(r):
    q = f'{r["chrom"]}-{r["pos"]}-{r["ref"]}-{r["alt"]}'
    d = cached('pangolin', q, lambda: get_json(f'https://pangolin-38-xwkwwwxdwq-uc.a.run.app/pangolin/?hg=38&variant={q}&distance=500&mask=1', timeout=240))
    best_g, best_any = None, None
    for s in d.get('scores', []):
        v = max(abs(float(s.get('DS_SG', 0) or 0)), abs(float(s.get('DS_SL', 0) or 0)))
        best_any = v if best_any is None else max(best_any, v)
        if str(s.get('g_name', '')).upper() == r['gene'].upper(): best_g = v if best_g is None else max(best_g, v)
    return dict(pangolin=best_g if best_g is not None else best_any)

def cadd(r):
    q = f'{r["chrom"][3:]}:{r["pos"]}_{r["ref"]}_{r["alt"]}'
    def fetch():
        for i in range(4):                     # the service sometimes answers [] under load; an empty answer is retried
            d = get_json(f'https://cadd.gs.washington.edu/api/v1.0/GRCh38-v1.7/{q}')
            if d: return d
            time.sleep(3 + 3 * i)
        return d
    d = cached('cadd', q, fetch)
    if isinstance(d, list) and d: return dict(cadd=float(d[0]['PHRED']))
    return dict(cadd=np.nan)

def run(fn, name, workers):
    res, fails, t0 = {}, 0, time.time()
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(fn, r): r['key'] for r in U.to_dict('records')}
        for i, f in enumerate(as_completed(futs), 1):
            try: res[futs[f]] = f.result()
            except Exception as e:                                  # noqa: BLE001
                fails += 1
                if fails <= 5: print(f'  {name} failed {futs[f]}: {str(e)[:120]}', flush=True)
            if i % 250 == 0 or i == len(futs): print(f'  {name}: {i}/{len(futs)} in {time.time() - t0:.0f}s, {fails} failed', flush=True)
    return pd.DataFrame.from_dict(res, orient='index')

# phyloP: one request per gene region instead of one per variant
def phylop():
    vals = {}
    for (chrom, gene), g in U.groupby(['chrom', 'gene']):
        lo, hi = int(g['pos'].min()) - 5, int((g['pos'] + g['ref'].str.len()).max()) + 5
        for s in range(lo, hi, 400000):
            e = min(hi, s + 400000)
            d = cached('phylop', f'{chrom}:{s}-{e}', lambda: get_json(f'https://api.genome.ucsc.edu/getData/track?genome=hg38;track=phyloP100way;chrom={chrom};start={s};end={e}'))
            for x in d.get('phyloP100way', []):
                for p in range(int(x['start']), int(x['end'])): vals[(chrom, p)] = float(x['value'])
            time.sleep(1.0)
    out = {}
    for r in U.itertuples():
        span = range(r.pos - 1, r.pos - 1 + max(1, len(r.ref)))          # 0-based bases of the reference allele
        v = [vals[(r.chrom, p)] for p in span if (r.chrom, p) in vals]
        out[r.key] = dict(phylop=max(v) if v else np.nan)
    return pd.DataFrame.from_dict(out, orient='index')

ONLY = sys.argv[3].split(',') if len(sys.argv) > 3 else ['phylop', 'cadd', 'spliceai', 'pangolin']
parts = []
for name, fn, w in (('phylop', None, 0), ('cadd', cadd, 2), ('spliceai', spliceai, 2), ('pangolin', pangolin, 2)):
    if name not in ONLY: continue
    print(f'{name} ...', flush=True)
    parts.append(phylop() if name == 'phylop' else run(fn, name, w))
    pd.concat(parts, axis=1).rename_axis('key').reset_index().to_csv(OUT / f'comparators_{"_".join(ONLY)}.csv', index=False)
C = pd.concat(parts, axis=1)
print(C.describe().round(3).to_string()); print('coverage', C.notna().mean().round(3).to_dict())
