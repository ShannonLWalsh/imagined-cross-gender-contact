from pathlib import Path
import sys, csv, hashlib, zipfile, re
import pandas as pd
import numpy as np
from scipy import stats
root=Path(sys.argv[1]).resolve()
repo=Path(__file__).resolve().parents[1]
out=Path(sys.argv[2]).resolve()
out.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(repo/'phase2_jones'))
from read_sav import read_sav
d=read_sav(root/'JonesCW_Kuwait_SaudiArabia.sav')
if isinstance(d,tuple):d=d[0]
old=pd.read_csv(repo/'phase1_jones/contrasts.csv')
labels={'openmind_bd':'Openness','women_ie':'Egalitarianism','just_abceg_r':'Rule-following','just_bc_r':'Law-abidingness','tolerance_q7':'Tolerance'}
rows=[]
for _,r in old.iterrows():
    site=r.site
    if r.variable not in labels:continue
    if str(site) not in ('1','2','1.0','2.0'):continue
    s=int(float(site)); a=d.loc[(d.sitenumber==s)&(d.treatment==1),r.variable].dropna();b=d.loc[(d.sitenumber==s)&(d.treatment==2),r.variable].dropna()
    diff=a.mean()-b.mean(); sp=np.sqrt(((len(a)-1)*a.var(ddof=1)+(len(b)-1)*b.var(ddof=1))/(len(a)+len(b)-2)); se=sp*np.sqrt(1/len(a)+1/len(b)); crit=stats.t.ppf(.975,len(a)+len(b)-2); p=stats.ttest_ind(a,b,equal_var=True).pvalue
    assert len(a)==r.n_female and len(b)==r.n_male and abs(diff-r.difference)<1e-10 and abs(p-r.p)<1e-10
    rows.append(dict(site={1:'Kuwait',2:'Saudi Arabia'}[s],outcome=labels[r.variable],variable=r.variable,n_female=len(a),mean_female=a.mean(),sd_female=a.std(ddof=1),n_male=len(b),mean_male=b.mean(),sd_male=b.std(ddof=1),difference=diff,ci_low=diff-crit*se,ci_high=diff+crit*se,p_two_sided=p))
pd.DataFrame(rows).to_csv(out/'arm_level_descriptives.csv',index=False)
assert len(rows)==9
