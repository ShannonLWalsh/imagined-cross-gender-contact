"""Bounded post-review diagnostics; no new permutation search.
python revision/diagnostics.py /path/to/original.sav /path/to/new/output
"""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.multitest import multipletests
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'phase2_jones'))
from read_sav import read_sav
sav=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
D=read_sav(sav);D['F']=(D.treatment==1).astype(int);D['K']=(D.sitenumber==1).astype(int)
O=['o_twosides','o_r_onecorrect'];E=['w_equalpay','w_improve'];A=['govben_r','bribe_r','speed_r','exagres_r','hirefamily_r'];doc=O+E+A;full=doc+['o_r_wrong','litter_r']
assert len(D)==389 and D[doc].notna().all(axis=1).sum()==338 and D[full].notna().all(axis=1).sum()==335

def fit(y,cols):
    z=pd.concat([y.rename('y'),cols],axis=1).dropna();m=sm.OLS(z.y,sm.add_constant(z.drop(columns='y'),has_constant='add')).fit(cov_type='HC2',use_t=True)
    return m,len(z)
def extract(m,n,term='F'):
    lo,hi=m.conf_int().loc[term];return dict(n=n,b=m.params[term],se=m.bse[term],lo=lo,hi=hi,p=m.pvalues[term])
rows=[]; scales=[]
for label,vs,ds in [('documented',doc,[O,E,A]),('matched',full,[O,E,A]),('expanded',full,[O+['o_r_wrong'],E,A+['litter_r']])]:
    x=D.dropna(subset=vs).copy();z=pd.DataFrame({name:x[v].mean(axis=1) for name,v in zip(['openness','egalitarianism','rule'],ds)})
    for dom in z:scales.append(dict(battery=label,domain=dom,sd=z[dom].std(ddof=1)))
    for weighting in ['pooled_SD','site_SD']:
        v=(z-z.mean())/z.std(ddof=1) if weighting=='pooled_SD' else z.groupby(x.K).transform(lambda a:(a-a.mean())/a.std(ddof=1));y=v.mean(axis=1)
        for site in ['Kuwait','Saudi','Pooled']:
            q=x if site=='Pooled' else x[x.K.eq(site=='Kuwait')];m,n=fit(y.loc[q.index],q[['F','K']] if site=='Pooled' else q[['F']]);rows.append(dict(battery=label,weighting=weighting,site=site,**extract(m,n)))
pd.DataFrame(rows).to_csv(out/'standardized_composites.csv',index=False);pd.DataFrame(scales).to_csv(out/'domain_sd.csv',index=False)
x=D.dropna(subset=doc).copy();y=pd.concat([x[v].mean(axis=1) for v in [O,E,A]],axis=1).mean(axis=1);m,n=fit(y,x[['F','K']].assign(FxK=x.F*x.K));pd.DataFrame([extract(m,n,'FxK')]).to_csv(out/'documented_site_interaction.csv',index=False)
# Ceiling and headroom on the observed scale, no latent censoring assumptions.
rows=[]
for site in ['Kuwait','Saudi','Pooled']:
    x=D if site=='Pooled' else D[D.K.eq(site=='Kuwait')]
    for item in full:
        v=x[item].dropna();rows.append(dict(site=site,item=item,n=len(v),mean=v.mean(),ceiling=(v==7).mean(),floor=(v==1).mean()))
pd.DataFrame(rows).to_csv(out/'item_ceiling.csv',index=False)
x=D[D.K==1].dropna(subset=A+['litter_r']);rows=[]
for item in A+['litter_r']:
    m,n=fit(x[item],x[['F']]);rows.append(dict(item=item,control_headroom=7-x.loc[x.F==0,item].mean(),**extract(m,n)))
for name,y in [('published_mean_minus_candidate',x[A].mean(axis=1)-x.litter_r),('bribery_minus_candidate',x.bribe_r-x.litter_r)]:
    m,n=fit(y,x[['F']]);rows.append(dict(item=name,control_headroom=np.nan,**extract(m,n)))
pd.DataFrame(rows).to_csv(out/'kuwait_headroom.csv',index=False)
rows=[]
for name,vs in [('rule',A),('egalitarianism',E)]:
    x=D[D.K==1].dropna(subset=vs)
    for label,y in [(i,x[i]) for i in vs]+[('full',x[vs].mean(axis=1))]+([('without_speeding',x[[i for i in vs if i!='speed_r']].mean(axis=1))] if name=='rule' else []):
        m,n=fit(y,x[['F']]);rows.append(dict(domain=name,score=label,**extract(m,n)))
pd.DataFrame(rows).to_csv(out/'kuwait_item_decomposition.csv',index=False)
rows=[]
for candidate,vs in [('o_r_wrong',O),('litter_r',A)]:
    for v in vs:
        z=D[[candidate,v]].dropna();rows.append(dict(candidate=candidate,comparison=v,n=len(z),r=z.corr().iloc[0,1]))
pd.DataFrame(rows).to_csv(out/'candidate_correlations.csv',index=False)
# Normal-reference design calculation with known SE sqrt(2/95); conditional on |estimate|>1.96 SE.
s=np.sqrt(2/95);c=stats.norm.ppf(.975)*s;rows=[]
for d in [.10,.15,.20,.30,.35]:
    a=(c-d)/s;b=(-c-d)/s;right=stats.norm.sf(a);left=stats.norm.cdf(b);power=right+left;mag=(d*(right-left)+s*(stats.norm.pdf(a)+stats.norm.pdf(b)))/power
    rows.append(dict(true_d=d,se=s,threshold=c,power=power,type_s=left/power,expected_absolute_significant=mag,type_m=mag/d))
pd.DataFrame(rows).to_csv(out/'type_m_design.csv',index=False)
# Display the complete pre-existing shared-battery universe; no new permutation calibration.
t=pd.read_csv(R/'phase3_jones/tests.csv');t=t[t.family.isin(['shared_documented','shared_fixed11'])].copy();assert len(t)==30
t[['test_id','family','label','site','n','difference','ci_low','ci_high','p_two']].to_csv(out/'specification_curve.csv',index=False)
# Moderator estimates already computed; extract matching rows without a new search.
m=pd.read_csv(R/'phase5_jones/joint_demographic_family.csv');m=m[m.moderator=='relig'];m.to_csv(out/'within_site_moderation.csv',index=False)
q=pd.read_csv(R/'phase5_jones/site_moderation.csv');q.to_csv(out/'site_moderation_contrast.csv',index=False)
# Display only reference-group estimates from models with a displayed interaction.
# Offend has a common interviewer coefficient but no displayed interaction (ESS Table S10).
e=pd.read_csv(R/'phase6c_jones/ess_male_coefficients.csv');e=e[e.outcome!='Offend'].copy()
e['holm10_upper_bound']=multipletests(e.published_p_or_upper_bound,method='holm')[1]
e['holm11_missing_slot_p1']=multipletests(list(e.published_p_or_upper_bound)+[1.0],method='holm')[1][:-1]
e.drop(columns=['holm_upper_bound']).to_csv(out/'ess_male_interaction_models.csv',index=False)
