import sys, pathlib, itertools as it, hashlib
import numpy as np,pandas as pd
from scipy import stats, optimize, special
from statsmodels.stats.multitest import multipletests
from read_sav import read_sav
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
B=int(sys.argv[3]) if len(sys.argv)>3 else 49999
D=read_sav(src);assert D.shape==(389,43) and not D.duplicated(['sitenumber','ID']).any()
for v,raw in {'o_r_onecorrect':'o_onecorrect','govben_r':'govben','bribe_r':'bribe','speed_r':'speed','exagres_r':'exagres','hirefamily_r':'hirefamily','q7b_r':'q7b'}.items():assert np.allclose(D[v],8-D[raw],equal_nan=True)
base={'openness':['o_twosides','o_r_onecorrect'],'egalitarianism':['w_equalpay','w_improve'],'rule':['govben_r','bribe_r','speed_r','exagres_r','hirefamily_r'],'tolerance':['q7a','q7b_r','q7c','q7d']};extra={'openness':'o_r_wrong','rule':'litter_r'}
shared=list(base)[:3];sites=D.sitenumber.to_numpy();t=(D.treatment==1).to_numpy();rng=np.random.default_rng(20261203); names={0:'Pooled',1:'Kuwait',2:'Saudi'}
cols=[]; meta=[]
def add(family,label,site,y,**kw):
 y=np.asarray(y,dtype=float).copy();y[~np.isin(sites,[1,2] if site==0 else [site])]=np.nan
 i=len(cols);cols.append(y);meta.append(dict(family=family,label=label,site=names[site],**kw));return i
def complete(vs):return D[vs].notna().all(axis=1)
def score(vs,mask=None):
 y=D[vs].mean(axis=1);return y if mask is None else y.where(mask)
def doms(cand=False):return {k:v+([extra[k]] if cand and k in extra else []) for k,v in base.items()}
def cat(vs):return sum(vs,[])
# Published primary outcomes
for site in [1,2,0]:
 for k,vs in list(base.items())+[('law',['bribe_r','speed_r'])]:
  if k=='tolerance' and site!=2:continue
  add('published',k,site,score(vs))
# Items on their own availability, families separate
for cand in [False,True]:
 for k,vs in doms(cand).items():
  for v in vs:
   for site in ([2] if k=='tolerance' else [1,2,0]):add('items_expanded' if cand else 'items_documented',v,site,D[v],domain=k)
# Joint full batteries: document-only complete, expanded fixed sample four combinations
omni=[];joint=[]
for fam,ks,mask,ss in [('shared_documented',shared,complete(cat([base[k] for k in shared])),[1,2,0]),('shared_fixed11',shared,complete(cat([doms(True)[k] for k in shared])),[1,2,0]),('saudi_documented',list(base),complete(cat(list(base.values()))),[2]),('saudi_fixed15',list(base),complete(cat(list(doms(True).values()))),[2])]:
 for o,r in (it.product([False,True],repeat=2) if 'fixed' in fam else [(False,False)]):
  vs={k:base[k]+([extra[k]] if (k=='openness' and o) or (k=='rule' and r) else []) for k in ks}; ds=pd.concat([score(v,mask) for v in vs.values()],axis=1)
  tag=f'O{int(o)}R{int(r)}'
  for site in ss:
   idx=[]
   for k in ks:idx.append(add('joint_component',fam+'_'+tag+'_'+k,site,score(vs[k],mask)))
   omni.append((fam,tag,names[site],idx))
   for weight,y in [('domain',ds.mean(axis=1,skipna=False)),('item',score(cat(list(vs.values())),mask))]:joint.append(add(fam,tag+'_'+weight,site,y,weight=weight))
# fixed sample multiverse by domain, documented/expanded, no singleton
for cand in [False,True]:
 for k,vs in doms(cand).items():
  if cand and k not in extra:continue
  mask=complete(vs)
  for n in range(2,len(vs)+1):
   for sel in it.combinations(vs,n):
    for site in ([2] if k=='tolerance' else [1,2,0]):
     add('selection_expanded' if cand else 'selection_documented',';'.join(sel),site,score(list(sel),mask),domain=k,k=n,published=set(sel)==set(base[k]),full=set(sel)==set(vs))
# paired selection contrast
for k,v in extra.items():
 for site in [1,2,0]:add('selection_contrast',k,site,(score(base[k])-D[v]).where(complete(base[k]+[v])))
M=pd.DataFrame(meta);Y=np.column_stack(cols);n_tests=Y.shape[1]; print('Tests',n_tests,flush=True)
# Generate synchronized assignment matrices; observed first. Exact arm totals per site.
W=np.empty((B+1,len(D)),dtype=np.float64); W[0]=t
for s in [1,2]:
 idx=np.where(sites==s)[0];n=t[idx].sum();keys=rng.random((B,len(idx)));order=np.argpartition(keys,n-1,axis=1)[:,:n];a=np.zeros_like(keys);np.put_along_axis(a,order,1,axis=1);W[1:,idx]=a;assert np.all(a.sum(1)==n)
# test statistic = fixed sample-size-weighted site differences / Welch SE
N=np.zeros(n_tests);eff=np.zeros((B+1,n_tests));var=eff.copy();scale2=np.zeros(n_tests)
for s in [1,2]:
 idx=np.where(sites==s)[0];y=Y[idx];mask=np.isfinite(y);z=np.nan_to_num(y);n=mask.sum(0);N+=n
 a=W[:,idx]@mask.astype(float);sa=W[:,idx]@z;qa=W[:,idx]@(z*z);b=n-a;sb=z.sum(0)-sa;qb=(z*z).sum(0)-qa
 active=n>0;assert np.all(a[:,active]>1) and np.all(b[:,active]>1)
 with np.errstate(divide='ignore',invalid='ignore'):
  delta=sa/a-sb/b; vv=(qa-sa*sa/a)/(a-1)/a+(qb-sb*sb/b)/(b-1)/b
 eff+=np.where(active,delta*n,0);var+=np.where(active,vv*n*n,0);sd=np.nanvar(y[:,active],axis=0,ddof=1);scale2[active]+=sd*n[active]
eff/=N;se=np.sqrt(var)/N;Z=eff/se;SD=np.sqrt(scale2/N);assert np.isfinite(Z).all()
obs=Z[0];perm=Z[1:];p=lambda x,ref:(1+np.sum(ref>=x,axis=0))/(B+1)
M['n']=N.astype(int);M['difference']=eff[0];M['se']=se[0];M['z']=obs;M['d_blind_sd']=eff[0]/SD;M['d_se']=se[0]/SD;M['p_direction']=p(obs,perm);M['p_two']=p(abs(obs),abs(perm));M['p_normal']=2*stats.norm.sf(abs(obs));M['ci_low']=eff[0]-1.96*se[0];M['ci_high']=eff[0]+1.96*se[0]
for margin in [.2,.3]:
 d=M.d_blind_sd;s=M.d_se;M[f'tost_{margin}']=np.maximum(stats.norm.sf((d+margin)/s),stats.norm.cdf((d-margin)/s))
def adj(ix,side='two'):
 ix=np.asarray(ix);z=abs(obs[ix]) if side=='two' else obs[ix];q=abs(perm[:,ix]) if side=='two' else perm[:,ix];pv=p(z,q);maxp=p(z,np.max(q,axis=1)[:,None]);order=np.argsort(-z);step=np.empty(len(ix));step[order]=np.maximum.accumulate([p(z[j],np.max(q[:,order[k:]],axis=1)) for k,j in enumerate(order)]);return pv,multipletests(pv,method='holm')[1],maxp,step,multipletests(pv,method='fdr_bh')[1]
# various multiplicity families, detailed output
ar=[]
def group(label,ix,side='two'):
 ix=np.asarray(ix);aa=adj(ix,side)
 for j,i in enumerate(ix):ar.append(dict(group=label,side=side,test_id=i,**{k:float(a[j]) for k,a in zip(['p','holm','maxT','stepdown_maxT','BH'],aa)}))
for fam in ['published','items_documented','items_expanded','selection_contrast']:
 ix=M.index[M.family==fam];group(fam+'_all',ix)
 for s in M.loc[ix,'site'].unique():group(fam+'_'+s,M.index[(M.family==fam)&(M.site==s)])
 if fam=='published':group('published_country',M.index[(M.family==fam)&(M.site!='Pooled')]);group('published_directional_all',ix,'direction')
for fam in ['shared_documented','shared_fixed11','saudi_documented','saudi_fixed15']:
 ix=M.index[M.family==fam];group(fam+'_all',ix,'direction');group(fam+'_all',ix)
 for s in M.loc[ix,'site'].unique():group(fam+'_'+s,M.index[(M.family==fam)&(M.site==s)],'direction')
for fam in ['selection_documented','selection_expanded']:
 ix=M.index[M.family==fam];group(fam+'_global',ix)
 for (s,k),g in M.loc[ix].groupby(['site','domain']):
  group(fam+'_'+s+'_'+k,g.index); pub=g[g.published==True].iloc[0];group(fam+'_'+s+'_'+k+'_equal_size',g.index[g.k==pub.k]);group(fam+'_'+s+'_'+k+'_direction',g.index,'direction')
# Union: candidate-inclusive openness/rule plus documented egalitarianism/tolerance; no duplicate universes.
ix=M.index[(M.family=='selection_expanded')|((M.family=='selection_documented')&M.domain.isin(['egalitarianism','tolerance']))];group('selection_all_domains_expanded',ix);group('selection_all_domains_expanded_direction',ix,'direction')
A=pd.DataFrame(ar);M.index.name='test_id';M.to_csv(out/'tests.csv');A.merge(M.reset_index(),on='test_id').to_csv(out/'adjustments.csv',index=False)
O=[]
for fam,tag,site,ix in omni:
 z=Z[:,ix];q=(z*z).sum(1);direction=z.sum(1);mx=np.max(abs(z),axis=1);O.append(dict(family=fam,tag=tag,site=site,domains=len(ix),sum_z=direction[0],p_direction=p(direction[0],direction[1:]),sum_z2=q[0],p_omnibus=p(q[0],q[1:]),max_abs_z=mx[0],p_max=p(mx[0],mx[1:])))
pd.DataFrame(O).to_csv(out/'omnibus.csv',index=False)
# robustness and selection reference: IUT for all effects positive; global null best observed selection
R=[]
for (fam,s,k),g in M[M.family.str.startswith('selection_') & M.domain.notna() & M.family.ne('selection_contrast')].groupby(['family','site','domain']):
 ix=g.index;best=ix[np.argmax(obs[ix])];pub=g[g.published==True].index[0];R.append(dict(family=fam,site=s,domain=k,nspec=len(ix),all_positive_p_IUT=g.p_direction.max(),best_label=M.loc[best,'label'],best_p_search=p(obs[best],perm[:,ix].max(1)),published_p_search=p(obs[pub],perm[:,ix].max(1))))
pd.DataFrame(R).to_csv(out/'selection_robustness.csv',index=False)
rep=[]
for fam in ['published','selection_documented','selection_expanded']:
 g=M[(M.family==fam)&M.site.isin(['Kuwait','Saudi'])]
 if fam.startswith('selection'):g=g[g.published==True]
 for label,h in g.groupby('label'):
  if len(h)!=2:continue
  # Max site p: intersection-union test for a favorable effect in both sites; individually fixed score.
  rep.append(dict(family=fam,label=label,kuwait_p=float(h[h.site=='Kuwait'].p_direction.iloc[0]),saudi_p=float(h[h.site=='Saudi'].p_direction.iloc[0]),conjunction_p=h.p_direction.max()))
pd.DataFrame(rep).to_csv(out/'replication_conjunction.csv',index=False)
print('Permutation completed',flush=True)
# correlated Bayesian shrinkage, shared domains on complete samples; separate families, same fixed11 comparison plus complete9.
S=[];C=[];H=[]
for fam,ds,mask in [('documented9',{k:base[k] for k in shared},complete(cat([base[k] for k in shared]))),('published_fixed11',{k:base[k] for k in shared},complete(cat([doms(True)[k] for k in shared]))),('expanded11',{k:doms(True)[k] for k in shared},complete(cat([doms(True)[k] for k in shared])))]:
 y=[]; cov=[]; lab=[]
 for s in [1,2]:
  idx=(sites==s)&mask.to_numpy();x=np.column_stack([score(v)[idx] for v in ds.values()]);x=x/x.std(0,ddof=1);a=x[t[idx]];b=x[~t[idx]];y.extend(a.mean(0)-b.mean(0));cov.append(np.cov(a,rowvar=False)/len(a)+np.cov(b,rowvar=False)/len(b));lab.extend([(s,k) for k in ds])
 from scipy.linalg import block_diag
 y=np.array(y);V=block_diag(*cov);assert np.min(np.linalg.eigvalsh(V))>0
 for i,j in it.product(range(6),repeat=2):C.append(dict(family=fam,row=str(lab[i]),column=str(lab[j]),covariance=V[i,j]))
 Ksite=np.equal.outer([s for s,k in lab],[s for s,k in lab]).astype(float);Kdom=np.equal.outer([k for s,k in lab],[k for s,k in lab]).astype(float);eye=np.eye(6);ones=np.ones((6,6));L=np.vstack([eye,np.repeat(1/6,6),[1/3]*3+[0]*3,[0]*3+[1/3]*3,[-1/3]*3+[1/3]*3]);labs=[names[s]+' '+k for s,k in lab]+['equal_site_domain_mean','Kuwait_domain_mean','Saudi_domain_mean','Saudi_minus_Kuwait']
 for prior,h,mu in [('skeptical',.1,.15),('moderate',.2,.3),('wide',.4,.6)]:
  # equal-probability half-normal midpoint grid, 16^3 integration; no tail truncation beyond midpoint approximation
  grid=stats.halfnorm.ppf((np.arange(16)+.5)/16,scale=h);means=[];vars=[];logw=[];taus=[]
  for ts,td,tc in it.product(grid,repeat=3):
   P=mu**2*ones+ts**2*Ksite+td**2*Kdom+tc**2*eye;Q=P+V;inv=np.linalg.inv(Q);m=P@inv@y;covp=P-P@inv@P;means.append(L@m);vars.append(np.diag(L@covp@L.T));logw.append(-.5*(np.linalg.slogdet(Q)[1]+y@inv@y));taus.append((ts,td,tc))
  w=special.softmax(logw);mm=np.array(means);ss=np.sqrt(np.maximum(vars,1e-14));taus=np.array(taus);H.append(dict(family=fam,prior=prior,site_sd=w@taus[:,0],domain_sd=w@taus[:,1],cell_sd=w@taus[:,2],effective_grid=1/(w@w)))
  for j,l in enumerate(labs):
   m=mm[:,j];sd=ss[:,j];cdf=lambda q:float(w@stats.norm.cdf((q-m)/sd));lo,hi=[optimize.brentq(lambda x:cdf(x)-p0,-5,5) for p0 in [.025,.975]];raw=L[j]@y;rawse=np.sqrt(L[j]@V@L[j]);S.append(dict(family=fam,prior=prior,estimand=l,raw=raw,raw_se=rawse,posterior_mean=w@m,lower=lo,upper=hi,prob_positive=1-cdf(0),prob_abs_lt_02=cdf(.2)-cdf(-.2)))
pd.DataFrame(S).to_csv(out/'shrinkage.csv',index=False);pd.DataFrame(C).to_csv(out/'sampling_covariance.csv',index=False);pd.DataFrame(H).to_csv(out/'prior_scales.csv',index=False)
print('Shrinkage completed; source sha256',hashlib.sha256(src.read_bytes()).hexdigest(),flush=True)
