"""Verify distributed files or regenerate analyses in a NEW output directory.
Usage: python reproduce.py verify; python reproduce.py summary --out ../checks;
python reproduce.py full --inputs ../inputs --out ../reproduced
"""
from pathlib import Path
import argparse, csv, hashlib, os, shutil, subprocess, sys
ROOT=Path(__file__).resolve().parent
P=argparse.ArgumentParser(description=__doc__);P.add_argument('mode',choices=['verify','summary','full']);P.add_argument('--inputs',type=Path);P.add_argument('--out',type=Path);a=P.parse_args()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify():
    rows=[line.split('  ',1) for line in (ROOT/'SHA256SUMS.txt').read_text().splitlines() if line.strip()]
    for digest,name in rows:
        f=ROOT/name
        if not f.is_file() or sha(f)!=digest:raise SystemExit('Manifest failure: '+name)
    print(f'{len(rows)} distributed files passed SHA-256 verification.')
verify()
if a.mode=='verify':sys.exit(0)
if not a.out: P.error('--out required')
out=a.out.resolve()
if out.exists():raise SystemExit('Use a new output directory; archived files must not be overwritten.')
if ROOT in out.parents:raise SystemExit('Output must be outside distributed repository.')
if a.mode=='full':
    if not a.inputs:P.error('--inputs required for full')
    inputs=a.inputs.resolve()
    for r in csv.DictReader((ROOT/'input_manifest.csv').open(encoding='utf-8')):
        if r['required_for_full']!='yes':continue
        f=inputs/r['filename']
        if not f.is_file() or sha(f)!=r['sha256']:raise SystemExit('Missing or nonmatching source: '+str(f))
out.mkdir(parents=True)
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',MPLBACKEND='Agg',PYTHONDONTWRITEBYTECODE='1')
results=[]
def run(phase,script,*args,cwd=None,stdout=None):
    print(f'Running {phase}/{script}',flush=True)
    dest=out/phase;dest.mkdir(exist_ok=True)
    log=dest/(script+'.log') if stdout is None else stdout
    with log.open('w',encoding='utf-8') as f:subprocess.run([sys.executable,str((ROOT/phase/script) if cwd is None else (cwd/script)),*[str(x) for x in args]],cwd=cwd or ROOT/phase,env=env,stdout=f,stderr=subprocess.STDOUT,check=True)
def compare(phase,exclude=()):
    for p in sorted((ROOT/phase).glob('*.csv')):
        if p.name in exclude:continue
        q=out/phase/p.name;status='missing' if not q.exists() else 'identical' if sha(p)==sha(q) else 'different'
        results.append([phase,p.name,status])
def dirphase(n):return f'phase{n}_jones'
if a.mode=='full':
    # Stage only required files, not personal correspondence or unrelated library files.
    raw=out/'private_inputs';raw.mkdir()
    for r in csv.DictReader((ROOT/'input_manifest.csv').open(encoding='utf-8')):
        if r['required_for_full']=='yes':shutil.copy2(inputs/r['filename'],raw/r['filename'])
    sav=raw/'JonesCW_Kuwait_SaudiArabia.sav';app=next(raw.glob('urn_cambridge*sup001.docx'))
    for n,script,args in [('1','audit.py',[raw]),('2','phase2.py',[sav]),('2','diagnostic_extension.py',[sav]),('3','phase3.py',[sav]),('4','phase4.py',[sav]),('5','phase5.py',[sav,app]),('6b','analysis.py',[raw])]:
        phase=dirphase(n);run(phase,script,*args,out/phase)
    for n in ('1','2','3','4','5','6b'):compare(dirphase(n),['source_manifest.csv'])
    for r in csv.DictReader((ROOT/'verification/private_output_sha256.csv').open(encoding='utf-8')):
        q=out/r['phase']/r['filename'];results.append([r['phase'],r['filename'],'missing' if not q.is_file() else 'identical' if sha(q)==r['sha256'] else 'different'])
else:
    # Summary verification deliberately uses archived earlier model outputs.
    for n in ('1','2','3','4','5','6b'):
        shutil.copytree(ROOT/dirphase(n),out/dirphase(n))
phase=dirphase('6');(out/phase).mkdir();run(phase,'check_reported_statistics.py',stdout=out/phase/'reported_statistics_check.txt')
phase=dirphase('6c');(out/phase).mkdir();shutil.copy2(ROOT/phase/'check_statistics.py',out/phase/'check_statistics.py');run(phase,'check_statistics.py',cwd=out/phase);compare(phase)
phase=dirphase('7');run(phase,'verify_anchors.py',out,out/phase);compare(phase,['archive_integrity.csv','claim_matrix.csv'])
if a.mode=='full':
    # Phase 8 expects the primary SAV at root and original Phase 7 working text.
    shutil.copy2(sav,out/sav.name);shutil.copy2(ROOT/phase/'manuscript.md',out/phase/'manuscript.md')
    phase=dirphase('8');run(phase,'audit.py',out,out/phase);run(phase,'revise.py',out,out/phase);compare(phase)
with (out/'comparison.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f);w.writerow(['phase','filename','status']);w.writerows(results)
print(f'{sum(r[2]=="identical" for r in results)}/{len(results)} selected CSVs byte-identical; inspect comparison.csv for discrepancies.')
if any(r[2]!='identical' for r in results):sys.exit(2)
