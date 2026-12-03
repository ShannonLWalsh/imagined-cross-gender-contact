import sys,pathlib
import numpy as np,pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from read_sav import read_sav
src=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
D=read_sav(src);assert D.shape==(389,43) and not D.duplicated(['sitenumber','ID']).any()
for v,raw in {'o_r_onecorrect':'o_onecorrect','govben_r':'govben','bribe_r':'bribe','speed_r':'speed','exagres_r':'exagres','hirefamily_r':'hirefamily','q7b_r':'q7b'}.items():assert np.allclose(D[v],8-D[raw],equal_nan=True)
D['wrong_raw']=8-D.o_r_wrong;D['litter_raw']=8-D.litter_r
pos=['o_twosides','w_equalpay','w_improve'];neg=['o_onecorrect'];rule=['govben','bribe','speed','exagres','hirefamily'];tolpos=['q7a','q7c','q7d'];tolneg=['q7b'];sites=D.sitenumber.to_numpy();t=(D.treatment==1).to_numpy();names={0:'Pooled',1:'Kuwait',2:'Saudi'}; B=19999;rng=np.random.default_rng(20261204)
cols=[];meta=[];dist=[];threshold_groups=[];uniform_groups=[]
def add(fam,battery,site,label,y,**kw):
 y=np.asarray(y,dtype=float).copy();y[~np.isin(sites,[1,2] if site==0 else [site])]=np.nan
 i=len(cols);cols.append(y);meta.append(dict(family=fam,battery=battery,site=names[site],label=label,**kw));return i
def maskset(vs):return D[vs].notna().all(axis=1)
def avg(vs):return D[vs].mean(axis=1,skipna=False)
def process(battery,p,n,r,ss,mask):
 for s in ss:
  def a(f,l,y):return add(f,battery,s,l,y.where(mask))
  P=avg(p);N=avg(n);O1=D.o_twosides;O2=D.o_onecorrect
  for l,y in [('positive_key_raw',P),('reverse_key_raw',N),('balanced_raw_direction',(P+N)/2),('balanced_favorable',(P-N)/2),('openness_raw_direction',(O1+O2)/2),('openness_favorable',(O1-O2)/2)]:a('keying',l,y)
  for l,y in [('gender_favorable',avg(['w_equalpay','w_improve'])),('other_positive_agreement',avg([v for v in p if v not in ['w_equalpay','w_improve']])),('gender_minus_other_positive',avg(['w_equalpay','w_improve'])-avg([v for v in p if v not in ['w_equalpay','w_improve']])),('government_minus_equalpay',D.w_improve-D.w_equalpay),('rule_favorable',8-avg(r)),('openness_both_sides',O1),('openness_reject_one',8-O2)]:a('content',l,y)
  if 'q7a' in p:a('content','tolerance_favorable',(D[tolpos].sum(axis=1)+8-D.q7b)/4)
  for fmt,vs in [('agreement',p+n),('justifiability',r),('all',p+n+r)]:
   x=D[vs];valid=x.notna().all(axis=1);assert (valid|~mask).all()
   for l,y in [('low_endpoint',(x==1).mean(axis=1)),('high_endpoint',(x==7).mean(axis=1)),('either_endpoint',((x==1)|(x==7)).mean(axis=1)),('midpoint',(x==4).mean(axis=1)),('distance_midpoint',(x-4).abs().mean(axis=1)),('within_person_sd',x.std(axis=1,ddof=0)),('constant',(x.max(axis=1)==x.min(axis=1)).astype(float))]:a('style_'+fmt,l,y)
  # Compare treatment shifts in raw agreement items after removing each person's raw mean.
  if battery in ['shared9','saudi13']:
   idx=[a('uniform_shift',v,D[v]-avg(p+n)) for v in p+n];uniform_groups.append((battery,names[s],idx))
  # Sensitivity to endpoint leverage: winsorized scores and coarse 3-category scores.
  keys=p+n+r;fav=D[keys].copy();fav[n+r]=8-fav[n+r]
  domains=[['o_twosides','o_onecorrect']+(['wrong_raw'] if 'wrong_raw' in n else []),['w_equalpay','w_improve'],r]+([tolpos+tolneg] if 'q7a' in p else [])
  for method,x in [('original',fav),('clipped',fav.clip(2,6)),('three_category',1+3*(fav>=4).astype(float)+3*(fav>4).astype(float))]:
   for label,vs in [('openness',domains[0]),('egalitarianism',domains[1]),('rule',domains[2])]+([('tolerance',domains[3])] if len(domains)==4 else []):a('coarsening',method+'_'+label,x[vs].mean(axis=1))
   a('coarsening',method+'_joint',pd.concat([x[vs].mean(axis=1) for vs in domains],axis=1).mean(axis=1))
  if battery in ['shared9','saudi13']:
   for v in p+n+r:
    sign=1 if v in p else -1; y=D[v] if sign==1 else 8-D[v];idx=[]
    for k in range(2,8):idx.append(a('threshold',v+'_ge'+str(k),(y>=k).astype(float)))
    threshold_groups.append((battery,names[s],v,idx))
    for k in range(1,8):
     row=dict(battery=battery,site=names[s],item=v,favorable_category=k)
     for arm in [0,1]:
      sel=mask.to_numpy()&np.isin(sites,[1,2] if s==0 else [s])&(t==arm);row['n_'+str(arm)]=int(sel.sum());ss2=[1,2] if s==0 else [s];weights=[(mask.to_numpy()&(sites==j)).sum() for j in ss2];pr=[(y[sel&(sites==j)]==k).mean() for j in ss2];row['prop_'+str(arm)]=float(np.average(pr,weights=weights))
     dist.append(row)
# primary and candidate fixed batteries
for b,p,n,r,ss in [('shared9',pos,neg,rule,[1,2,0]),('saudi13',pos+tolpos,neg+tolneg,rule,[2]),('shared11',pos,neg+['wrong_raw'],rule+['litter_raw'],[1,2,0]),('saudi15',pos+tolpos,neg+tolneg+['wrong_raw'],rule+['litter_raw'],[2])]:
 process(b,p,n,r,ss,maskset(p+n+r))
# fixed candidate sample: repeat documented scoring to isolate sample effect
process('shared9_on11',pos,neg,rule,[1,2,0],maskset(pos+neg+rule+['wrong_raw','litter_raw']))
process('saudi13_on15',pos+tolpos,neg+tolneg,rule,[2],maskset(pos+tolpos+neg+tolneg+rule+['wrong_raw','litter_raw']))
# missingness all retained and available items (within participant proportions)
for s in [1,2,0]:
 p=pos+(tolpos if s==2 else []);n=neg+(tolneg if s==2 else []);vs=p+n+rule
 for fmt,v in [('all',vs),('agreement',p+n),('justifiability',rule)]:
  add('missing','retained',s,fmt+'_missing_fraction',D[v].isna().mean(axis=1));add('missing','retained',s,fmt+'_any_missing',D[v].isna().any(axis=1).astype(float))
 for fmt,v in [('agreement',p+n),('justifiability',rule)]:
  x=D[v];nv=x.notna().sum(axis=1);add('available_style','retained',s,fmt+'_endpoint',(((x==1)|(x==7)).sum(axis=1)/nv));add('available_style','retained',s,fmt+'_midpoint',(x==4).sum(axis=1)/nv)
M=pd.DataFrame(meta);Y=np.column_stack(cols);W=np.empty((B+1,len(D)));W[0]=t
for s in [1,2]:
 ix=np.where(sites==s)[0];n=t[ix].sum();keys=rng.random((B,len(ix)));order=np.argpartition(keys,n-1,axis=1)[:,:n];a=np.zeros_like(keys);np.put_along_axis(a,order,1,axis=1);W[1:,ix]=a
# batched computation to avoid huge temporary matrices
Z=np.empty((B+1,len(cols)),dtype=np.float32);obs=[]
for start in range(0,len(cols),40):
 y=Y[:,start:start+40];N=np.zeros(y.shape[1]);eff=np.zeros((B+1,y.shape[1]));var=eff.copy();mf=np.zeros(y.shape[1]);mm=mf.copy();nf=mf.copy();nm=mf.copy()
 for s in [1,2]:
  ix=np.where(sites==s)[0];x=y[ix];mask=np.isfinite(x);z=np.nan_to_num(x);n=mask.sum(0);N+=n;a=W[:,ix]@mask.astype(float);sa=W[:,ix]@z;qa=W[:,ix]@(z*z);b=n-a;sb=z.sum(0)-sa;qb=(z*z).sum(0)-qa;active=n>0
  with np.errstate(divide='ignore',invalid='ignore'):
   delta=sa/a-sb/b;vv=(qa-sa*sa/a)/(a-1)/a+(qb-sb*sb/b)/(b-1)/b
   eff+=np.where(active,delta*n,0);var+=np.where(active,np.maximum(vv,0)*n*n,0);mf+=np.where(active,sa[0]/a[0]*n,0);mm+=np.where(active,sb[0]/b[0]*n,0);nf+=a[0];nm+=b[0]
 eff/=N;se=np.sqrt(var)/N;stat=np.divide(eff,se,out=np.zeros_like(eff),where=se>1e-12);Z[:,start:start+y.shape[1]]=stat
 for j in range(y.shape[1]):obs.append(dict(n=int(N[j]),n_f=int(nf[j]),n_m=int(nm[j]),female_mean=mf[j]/N[j],male_mean=mm[j]/N[j],difference=eff[0,j],se=se[0,j],ci_low=eff[0,j]-1.96*se[0,j],ci_high=eff[0,j]+1.96*se[0,j],stat=stat[0,j],p=(1+(abs(stat[1:,j])>=abs(stat[0,j])-1e-10).sum())/(B+1)))
M=pd.concat([M,pd.DataFrame(obs)],axis=1);M['holm']=np.nan
# separate documented primary and each sensitivity battery; shared9 and saudi13 jointly per family
for (f,b),g in M[M.family!='threshold'].assign(adjb=lambda x:x.battery.replace({'shared9':'documented','saudi13':'documented'})).groupby(['family','adjb']):M.loc[g.index,'holm']=multipletests(g.p,method='holm')[1]
M.to_csv(out/'diagnostics.csv',index=False);pd.DataFrame(dist).to_csv(out/'category_probabilities.csv',index=False)
T=[]
for b,s,v,ix in threshold_groups:
 z=np.max(abs(Z[:,ix]),axis=1);p=(1+(z[1:]>=z[0]).sum())/(B+1);g=M.loc[ix];T.append(dict(battery=b,site=s,item=v,maxT_p=p,mean_difference=g.difference.sum(),min_threshold_difference=g.difference.min(),max_threshold_difference=g.difference.max(),endpoint_top_difference=g.difference.iloc[-1],endpoint_bottom_difference=-g.difference.iloc[0],all_thresholds_nonnegative=bool((g.difference>=-1e-10).all()),threshold_contributions=';'.join(f'{x:.6f}' for x in g.difference)))
T=pd.DataFrame(T);T['holm']=multipletests(T.maxT_p,method='holm')[1];T.to_csv(out/'threshold_summary.csv',index=False)
U=[]
for b,s,ix in uniform_groups:
 z=np.max(abs(Z[:,ix]),axis=1);U.append(dict(battery=b,site=s,maxT_p=(1+(z[1:]>=z[0]).sum())/(B+1),max_abs_stat=z[0]))
U=pd.DataFrame(U);U['holm']=multipletests(U.maxT_p,method='holm')[1];U.to_csv(out/'uniform_shift.csv',index=False)
C=pd.DataFrame(dist);C['diff']=C.prop_1-C.prop_0;C['weighted']=C['diff']*C.favorable_category;check=C.groupby(['battery','site','item']).weighted.sum().reset_index().merge(T,on=['battery','site','item']);assert np.allclose(check.weighted,check.mean_difference,atol=1e-10)
print('tests',len(M),'threshold groups',len(T),'permutations',B)
