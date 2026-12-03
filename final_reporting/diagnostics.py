"""Bounded reporting diagnostics; original SAV and syntax, no new hypothesis search."""
from pathlib import Path
import sys
import pandas as pd
import numpy as np
from scipy import stats
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'phase2_jones'))
from read_sav import read_sav
D=read_sav(Path(sys.argv[1])); syntax=Path(sys.argv[2]).read_text(errors='replace'); out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
O=['o_twosides','o_r_onecorrect']; E=['w_improve','w_equalpay']; A=['govben_r','bribe_r','speed_r','exagres_r','hirefamily_r']; doc=O+E+A; full=doc+['o_r_wrong','litter_r']; tol=['q7a','q7b_r','q7c','q7d']
assert len(D)==389
rows=[]; inclusion=[]; items=[]; effects=[]; typem=[]
for site,num,admin in [('Kuwait',1,201),('Saudi',2,197)]:
 x=D[D.sitenumber==num]; q=x.dropna(subset=doc); f=q[q.treatment==1]; m=q[q.treatment==2]; nf=len(f);nm=len(m); tf=(x.treatment==1).sum();tm=(x.treatment==2).sum()
 for label,vs in [('Retained',[]),('Documented shared',doc),('Matched shared',full),('Documented openness',O),('Candidate openness',O+['o_r_wrong']),('Documented rule',A),('Candidate rule',A+['litter_r']),('Egalitarianism',E),('Matched shared and religiosity',full+['relig']),('Saudi expanded four domains',full+tol)]:
  if label.startswith('Saudi') and num==1:continue
  z=x.dropna(subset=vs); rows.append(dict(site=site,sample=label,n=len(z),female=(z.treatment==1).sum(),male=(z.treatment==2).sum()))
 rows.extend([dict(site=site,sample='Administered',n=admin),dict(site=site,sample='Original exclusions',n=admin-len(x))])
 inclusion.append(dict(site=site,female_included=nf,female_retained=tf,male_included=nm,male_retained=tm,female_rate=nf/tf,male_rate=nm/tm,risk_difference=nf/tf-nm/tm,fisher_p=stats.fisher_exact([[nf,tf-nf],[nm,tm-nm]])[1]))
 for sample,z in [('available',x),('documented_complete',q)]:
  for v in doc:
   a=z.loc[z.treatment==1,v].dropna();b=z.loc[z.treatment==2,v].dropna();items.append(dict(site=site,sample=sample,item=v,n_female=len(a),n_male=len(b),difference=a.mean()-b.mean()))
 def score(z):return pd.concat([z[v].mean(axis=1) for v in [O,E,A]],axis=1).mean(axis=1)
 a=score(f);b=score(m);s=np.sqrt(((nf-1)*a.var(ddof=1)+(nm-1)*b.var(ddof=1))/(nf+nm-2));effects.append(dict(site=site,n_female=nf,n_male=nm,mean_female=a.mean(),mean_male=b.mean(),difference=a.mean()-b.mean(),pooled_within_arm_sd=s,cohen_d=(a.mean()-b.mean())/s))
 if num==1:
  se=np.sqrt(1/nf+1/nm);c=stats.norm.ppf(.975)*se
  for d in [.15,.30,.584]:
   u=(c-d)/se;l=(-c-d)/se;right=stats.norm.sf(u);left=stats.norm.cdf(l);p=right+left;mag=(d*(right-left)+se*(stats.norm.pdf(u)+stats.norm.pdf(l)))/p;typem.append(dict(true_d=d,se=se,power=p,expected_absolute_significant=mag,type_m=mag/d))
for name,table in [('sample_flow',rows),('inclusion',inclusion),('item_directions',items),('composite_effect_sizes',effects),('composite_type_m',typem)]:pd.DataFrame(table).to_csv(out/(name+'.csv'),index=False)
rows=[]
for raw,rev in [('govben','govben_r'),('bribe','bribe_r'),('speed','speed_r'),('exagres','exagres_r'),('hirefamily','hirefamily_r'),('o_onecorrect','o_r_onecorrect'),('q7b','q7b_r')]:
 z=D[[raw,rev]].dropna();rows.append(dict(raw=raw,reverse=rev,paired_n=len(z),max_abs_error=(z[rev]-(8-z[raw])).abs().max()))
pd.DataFrame(rows).to_csv(out/'reverse_scoring.csv',index=False)
# Metadata only; preserve ordering and explicitly distinguish names from verified item wording.
pd.DataFrame([dict(position=i+1,variable=v) for i,v in enumerate(D.columns)]).to_csv(out/'variable_order.csv',index=False)
for v in ['litter_r','o_r_wrong']:assert v in D and not __import__('re').search(r'\bcompute\s+'+v+r'\b',syntax,__import__('re').I)
assert 'litter' not in D and 'o_wrong' not in D
