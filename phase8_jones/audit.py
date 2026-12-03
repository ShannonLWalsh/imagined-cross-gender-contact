"""Phase 8 targeted independent formula checks; uses existing SAV decoder, not a new independent data parser."""
import sys, pathlib, hashlib, zipfile, itertools
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from read_sav import read_sav
root=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
D=read_sav(root/'JonesCW_Kuwait_SaudiArabia.sav'); F=(D.treatment==1).astype(int); K=(D.sitenumber==1).astype(int)
O=['o_twosides','o_r_onecorrect']; E=['w_equalpay','w_improve']; R=['govben_r','bribe_r','speed_r','exagres_r','hirefamily_r']; Q=['q7a','q7b_r','q7c','q7d']; X=O+E+R+['o_r_wrong','litter_r']; fixed=D[X].notna().all(axis=1)
site={1:'Kuwait',2:'Saudi',0:'Pooled'}; sel=lambda s: D.sitenumber.eq(s) if s else D.sitenumber.notna()
checks=[]
def check(label,v,ref):
 checks.append(dict(check=label,recomputed=v,archived=ref,abs_error=abs(v-ref),pass_check=np.isclose(v,ref,atol=1e-10,rtol=1e-9)))
def hc2(y,columns,term):
 z=pd.concat([y.rename('y'),*columns],axis=1).dropna(); a=np.column_stack([np.ones(len(z)),z.iloc[:,1:]]); b=np.linalg.lstsq(a,z.y,rcond=None)[0]; inv=np.linalg.inv(a.T@a); h=np.einsum('ij,jk,ik->i',a,inv,a); r=z.y.to_numpy()-a@b; v=inv@(a.T@((r*r/(1-h))[:,None]*a))@inv; se=np.sqrt(v[term,term]); df=len(z)-a.shape[1]; p=2*stats.t.sf(abs(b[term]/se),df); c=stats.t.ppf(.975,df)*se
 return dict(n=len(z),b=b[term],se=se,p=p,lo=b[term]-c,hi=b[term]+c,df=df)
def score(ds,mask): return pd.concat([D[v].mean(axis=1) for v in ds],axis=1).mean(axis=1).where(mask)
# All 13 original-score contrasts: independent t-test and scoring from raw constituents.
orig=pd.read_csv(root/'phase1_jones/contrasts.csv'); names={'openmind_bd':O,'women_ie':E,'just_abceg_r':R,'just_bc_r':['bribe_r','speed_r'],'tolerance_q7':Q}
for s in [1,2,0]:
 for n,vs in names.items():
  if n=='tolerance_q7' and s!=2:continue
  y=D[vs].mean(axis=1); a=y[sel(s)&F.eq(1)].dropna(); b=y[sel(s)&F.eq(0)].dropna(); q=orig[(orig.site==s)&(orig.variable==n)].iloc[0]
  for label,v,w in [('n_f',len(a),q.n_female),('n_m',len(b),q.n_male),('difference',a.mean()-b.mean(),q.difference),('p',stats.ttest_ind(a,b,equal_var=True).pvalue,q.p)]:check(f'primary:{site[s]}:{n}:{label}',v,w)
# Table 2: all nine effect estimates and CI endpoints, manually computed HC2.
J=pd.read_csv(root/'phase2_jones/joint_sensitivity.csv'); jrows=[]
for s in [1,2,0]:
 for exp,w in [(False,'equal_domain'),(True,'equal_domain'),(True,'equal_item')]:
  ds=[O+(['o_r_wrong'] if exp else []),E,R+(['litter_r'] if exp else [])]; y=score(ds,fixed&sel(s)) if w=='equal_domain' else D[sum(ds,[])].mean(axis=1).where(fixed&sel(s)); res=hc2(y,[F.rename('F')]+([K.rename('K')] if s==0 else []),1); q=J[(J.site==site[s])&(J['sample']=='fixed_all_11')&(J.openness_candidate==exp)&(J.rule_candidate==exp)&(J.weight==w)&(J.domains=='openness;egalitarianism;rule_following')].iloc[0]
  for a,b in [('n','n'),('b','difference'),('p','p'),('lo','ci_low'),('hi','ci_high')]:check(f'table2:{site[s]}:{exp}:{w}:{a}',res[a],q[b])
  jrows.append(dict(site=site[s],expanded=exp,weight=w,**res))
pd.DataFrame(jrows).to_csv(out/'table2_refit.csv',index=False)
# Independent fixed-item extrema using per-item weights, compare all available site bounds.
M=pd.read_csv(root/'phase5_jones/itemwise_bounds.csv'); rows=[]
for label,ds in [('pub',[O,E,R]),('exp',[O+['o_r_wrong'],E,R+['litter_r']]),('openness_pub',[O]),('openness_exp',[O+['o_r_wrong']]),('rule_pub',[R]),('rule_exp',[R+['litter_r']]),('egalitarianism',[E]),('tolerance',[Q]),('sa_pub',[O,E,R,Q]),('sa_exp',[O+['o_r_wrong'],E,R+['litter_r'],Q])]:
 weights={v:1/(len(ds)*len(vs)) for vs in ds for v in vs}; w=pd.Series(weights)
 for s in ([2] if label.startswith('sa_') or label=='tolerance' else [1,2]):
  a=D.loc[sel(s)&F.eq(1),w.index]; b=D.loc[sel(s)&F.eq(0),w.index]; n,m=len(a),len(b); ex={1:3,2:6}[s]; lower=lambda d:float(d.fillna(1).mul(w).to_numpy().sum());upper=lambda d:float(d.fillna(7).mul(w).to_numpy().sum()); ll=[(lower(a)+i)/(n+i)-(upper(b)+7*(ex-i))/(m+ex-i) for i in range(ex+1)];hh=[(upper(a)+7*i)/(n+i)-(lower(b)+ex-i)/(m+ex-i) for i in range(ex+1)]; q=M[(M.site==site[s])&(M.outcome==label)].iloc[0]; row=dict(site=site[s],outcome=label,retained_low=lower(a)/n-upper(b)/m,retained_high=upper(a)/n-lower(b)/m,full_low=min(ll),full_high=max(hh));rows.append(row)
  for v in ['retained_low','retained_high','full_low','full_high']:check(f'bounds:{site[s]}:{label}:{v}',row[v],q[v])
for label in sorted(set(r['outcome'] for r in rows)):
 z=[r for r in rows if r['outcome']==label];
 if len(z)!=2:continue
 q=M[(M.site=='Pooled')&(M.outcome==label)].iloc[0];row=dict(site='Pooled',outcome=label)
 for v in ['retained_low','retained_high','full_low','full_high']:
  row[v]=np.average([r[v] for r in z],weights=[198,191] if v.startswith('retained') else [201,197]);check(f'bounds:Pooled:{label}:{v}',row[v],q[v])
 rows.append(row)
pd.DataFrame(rows).to_csv(out/'bounds_refit.csv',index=False)
# Religiosity common-sample interaction. Different linear algebra implementation; same estimand.
M=pd.read_csv(root/'phase5_jones/joint_demographic_family.csv'); mr=[]
for exp in [False,True]:
 ds=[O+(['o_r_wrong'] if exp else []),E,R+(['litter_r'] if exp else [])]; y=score(ds,fixed); r=D.relig; res=hc2(y,[F.rename('F'),r.rename('r'),(F*r).rename('Fr'),K.rename('K'),(K*F).rename('KF'),(K*r).rename('Kr')],3); q=M[(M.family==('expanded' if exp else 'published'))&(M.site=='Pooled')&(M.moderator=='relig')].iloc[0]
 for v in ['n','b','se','p','lo','hi']:check(f'religiosity:{exp}:{v}',res[v],q[v])
 mr.append(dict(expanded=exp,**res))
pd.DataFrame(mr).to_csv(out/'moderator_refit.csv',index=False)
# Broader family using the already calculated permutation p-values, not new independent tests.
T=pd.read_csv(root/'phase3_jones/tests.csv'); z=T[T.family.isin(['shared_fixed11','shared_documented','saudi_fixed15','saudi_documented'])].copy(); assert len(z)==40
for side,col in [('two','p_two'),('direction','p_direction')]:z['holm_40_'+side]=multipletests(z[col],method='holm')[1]
z.to_csv(out/'joint_family_40.csv',index=False)
# Joint plus individual demographic tests: wider retrospective family, not a new experiment.
ind=pd.read_csv(root/'phase5_jones/demographic_moderators.csv'); joint=pd.read_csv(root/'phase5_jones/joint_demographic_family.csv'); a=pd.concat([ind.assign(test_type='individual'),joint.assign(test_type='joint')],ignore_index=True);assert len(a)==57;a['holm_57']=multipletests(a.p,method='holm')[1];a.to_csv(out/'moderator_family_57.csv',index=False)
# Alternate polarity stress only: preserve common sample and reverse undocumented items separately.
pol=[]
for a,b in itertools.product([False,True],repeat=2):
 y=( (D[O].sum(axis=1)+(8-D.o_r_wrong if a else D.o_r_wrong))/3 + D[E].mean(axis=1)+(D[R].sum(axis=1)+(8-D.litter_r if b else D.litter_r))/6 )/3
 for s in [1,2,0]:
  res=hc2(y.where(fixed&sel(s)),[F.rename('F')]+([K.rename('K')] if s==0 else []),1); pol.append(dict(reverse_openness=a,reverse_rule=b,site=site[s],**res))
pd.DataFrame(pol).to_csv(out/'polarity_stress.csv',index=False)
# Numeric audit: no claim of independent permutation rerun or native SPSS execution.
c=pd.DataFrame(checks);c.to_csv(out/'formula_checks.csv',index=False);assert c.pass_check.all(),c[~c.pass_check]; print(f'{len(c)} checks passed; maximum numerical difference {c.abs_error.max():.3g}')
