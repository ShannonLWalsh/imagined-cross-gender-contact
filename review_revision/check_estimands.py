"""Check the manuscript's observed-score formulae against archived aggregate results.
Usage: python review_revision/check_estimands.py /path/to/JonesCW_Kuwait_SaudiArabia.sav /path/to/new_checks.csv
No new permutations or hypothesis search; no respondent-level output.
"""
from pathlib import Path
import sys, hashlib, csv
import numpy as np
import pandas as pd
import statsmodels.api as sm
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'phase3_jones'))
from read_sav import read_sav
src,out=map(Path,sys.argv[1:]); assert not out.exists(), 'Choose a new output file'
expected='cad4478f40643a7a3b261418a78a2cc8598c278f63ab409615babdb951a091f2'
assert hashlib.sha256(src.read_bytes()).hexdigest()==expected,'Original input digest mismatch'
D=read_sav(src); D['F']=(D.treatment==1).astype(int); D['site']=D.sitenumber.map({1:'Kuwait',2:'Saudi'})
base=[['o_twosides','o_r_onecorrect'],['w_equalpay','w_improve'],['govben_r','bribe_r','speed_r','exagres_r','hirefamily_r']]
full=sum(base,[])+['o_r_wrong','litter_r']; doc=sum(base,[])
assert len(D)==389 and D[doc].notna().all(axis=1).sum()==338 and D[full].notna().all(axis=1).sum()==335
rows=[]
def check(group,key,stat,calc,ref):
    ok=bool(np.isclose(calc,ref,rtol=0,atol=1e-10));rows.append((group,key,stat,float(calc),float(ref),abs(calc-ref),'PASS' if ok else 'FAIL'))
def cells(z,y,site):
    q=z.loc[z.site.eq(site)] if site!='Pooled' else z
    return [(g.loc[g.F==1,'score'].to_numpy(),g.loc[g.F==0,'score'].to_numpy()) for _,g in q.assign(score=y).groupby('site')]
def formula(z,y,site,fe=False):
    c=cells(z,y,site); ns=np.array([len(a)+len(b) for a,b in c]);ds=np.array([a.mean()-b.mean() for a,b in c]);vs=np.array([a.var(ddof=1)/len(a)+b.var(ddof=1)/len(b) for a,b in c]);ps=np.array([len(a)/(len(a)+len(b)) for a,b in c]);w=ns*ps*(1-ps) if fe else ns;w=w/w.sum();return w@ds,np.sqrt((w*w)@vs),sum(ns)
def domain(z,o=False,r=False):
    cols=[base[0]+(['o_r_wrong'] if o else []),base[1],base[2]+(['litter_r'] if r else [])]
    return pd.concat([z[v].sum(axis=1)/len(v) for v in cols],axis=1),[len(v) for v in cols]
def model(z,y,site):
    q=z if site=='Pooled' else z[z.site.eq(site)]; x=q[['F']].copy()
    if site=='Pooled':x['K']=q.site.eq('Kuwait').astype(int)
    return sm.OLS(y.loc[q.index],sm.add_constant(x,has_constant='add')).fit(cov_type='HC2',use_t=True)
for v in pd.read_csv(R/'phase3_jones/tests.csv').query("family in ['shared_documented','shared_fixed11']").itertuples():
    z=D.dropna(subset=doc if v.family=='shared_documented' else full); d,lens=domain(z,v.label[1]=='1',v.label[3]=='1');y=d.mean(axis=1) if v.label.endswith('domain') else (d*np.array(lens)).sum(axis=1)/sum(lens); b,se,n=formula(z,y,v.site);key=f'{v.family}/{v.label}/{v.site}'
    for stat,c,ref in [('n',n,v.n),('difference',b,v.difference),('se',se,v.se),('ci_low',b-1.96*se,v.ci_low),('ci_high',b+1.96*se,v.ci_high)]:check('fixed weights',key,stat,c,ref)
for v in pd.read_csv(R/'revision/standardized_composites.csv').itertuples():
    z=D.dropna(subset=doc if v.battery=='documented' else full);d,_=domain(z,v.battery=='expanded',v.battery=='expanded')
    if v.weighting=='pooled_SD':y=((d-d.mean())/d.std(ddof=1)).mean(axis=1)
    else:
        y=pd.Series(index=z.index,dtype=float)
        for site,g in z.groupby('site'):
            h=d.loc[g.index];y.loc[g.index]=((h-h.mean())/h.std(ddof=1)).mean(axis=1)
    b,_,n=formula(z,y,v.site,fe=True);m=model(z,y,v.site);lo,hi=m.conf_int().loc['F'];key=f'{v.battery}/{v.weighting}/{v.site}'
    for stat,c,ref in [('n',n,v.n),('formula',b,v.b),('OLS',m.params.F,v.b),('HC2 SE',m.bse.F,v.se),('ci_low',lo,v.lo),('ci_high',hi,v.hi)]:check('standardized FE',key,stat,c,ref)
for v in pd.read_csv(R/'phase8_jones/table2_refit.csv').itertuples():
    z=D.dropna(subset=full);d,lens=domain(z,v.expanded,v.expanded);y=d.mean(axis=1) if v.weight=='equal_domain' else (d*np.array(lens)).sum(axis=1)/sum(lens);b,_,n=formula(z,y,v.site,fe=True);m=model(z,y,v.site);lo,hi=m.conf_int().loc['F'];key=f'{v.expanded}/{v.weight}/{v.site}'
    for stat,c,ref in [('n',n,v.n),('formula',b,v.b),('OLS',m.params.F,v.b),('HC2 SE',m.bse.F,v.se),('ci_low',lo,v.lo),('ci_high',hi,v.hi)]:check('matched FE',key,stat,c,ref)
# Compare actual domain SDs used to the archive.
for v in pd.read_csv(R/'revision/domain_sd.csv').itertuples():
    z=D.dropna(subset=doc if v.battery=='documented' else full);d,_=domain(z,v.battery=='expanded',v.battery=='expanded');check('domain SD',f'{v.battery}/{v.domain}','sample SD',d.iloc[:,['openness','egalitarianism','rule'].index(v.domain)].std(ddof=1),v.sd)
out.parent.mkdir(parents=True,exist_ok=True)
with out.open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['group','specification','statistic','computed','archived','absolute_difference','result']);w.writerows(rows)
print(f'{sum(x[-1]=="PASS" for x in rows)}/{len(rows)} checks passed; max absolute difference {max(x[-2] for x in rows):.3g}')
assert all(x[-1]=='PASS' for x in rows)
