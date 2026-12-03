"""Additional diagnostics, explicitly added after main Phase 2 results; no confirmatory inference."""
import pathlib,sys,itertools as it
import pandas as pd,numpy as np
import statsmodels.api as sm
from scipy import stats, optimize, special
from numpy.polynomial.legendre import leggauss
from read_sav import read_sav
src=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);D=read_sav(src);D['female']=(D.treatment==1).astype(int);D['saudi']=(D.sitenumber==2).astype(int)
base={'openness':['o_twosides','o_r_onecorrect'],'egalitarianism':['w_equalpay','w_improve'],'rule_following':['govben_r','bribe_r','speed_r','exagres_r','hirefamily_r'],'tolerance':['q7a','q7b_r','q7c','q7d']};extra={'openness':'o_r_wrong','rule_following':'litter_r'};rng=np.random.default_rng(20261202)
# Bootstrap paired improvement in alpha and average Pearson correlation, accounting for shared sample.
def alpha(a):k=a.shape[-1];return k/(k-1)*(1-a.var(axis=-2,ddof=1).sum(axis=-1)/a.sum(axis=-1).var(axis=-1,ddof=1))
def avgr(a):
 z=(a-a.mean(axis=-2,keepdims=True))/a.std(axis=-2,ddof=1,keepdims=True); k=a.shape[-1];return ((z.sum(axis=-1)**2).sum(axis=-1)/(a.shape[-2]-1)-k)/(k*(k-1))
rows=[]
for dom,e in extra.items():
 cols=base[dom]+[e]
 for site in [1,2,0]:
  f=(D if site==0 else D[D.sitenumber==site]).dropna(subset=cols);a=f[cols].to_numpy(); groups=[np.flatnonzero((f.sitenumber.to_numpy()==s)&(f.female.to_numpy()==t)) for s,t in f.groupby(['sitenumber','female']).groups];ix=np.concatenate([rng.choice(g,size=(4000,len(g)),replace=True) for g in groups],axis=1);b=a[ix]
  for name,fn in [('alpha',alpha),('average_r',avgr)]:
   diff=fn(b)-fn(b[...,:-1]);lo,hi=np.nanpercentile(diff,[2.5,97.5]);rows.append(dict(domain=dom,site={0:'Pooled',1:'Kuwait',2:'Saudi'}[site],n=len(f),metric=name,original=fn(a[:,:-1]),expanded=fn(a),delta=fn(a)-fn(a[:,:-1]),ci_low=lo,ci_high=hi))
pd.DataFrame(rows).to_csv(out/'paired_reliability_changes.csv',index=False)
# ordinal pairwise polychoric estimates, thresholds fixed at observed marginals, quadrature of Plackett formula.
# Full matrices can be non-PSD; report this rather than smooth. No polychoric PA, no latent factor estimates.
nodes,weights=leggauss(40)
def poly(x,y):
 _,ix=np.unique(x,return_inverse=True);_,iy=np.unique(y,return_inverse=True);nx=ix.max()+1;ny=iy.max()+1;counts=np.zeros((nx,ny));np.add.at(counts,(ix,iy),1)
 px=counts.sum(axis=1)/len(x);py=counts.sum(axis=0)/len(y);u=np.cumsum(px)[:-1];v=np.cumsum(py)[:-1];tx=special.ndtri(u);ty=special.ndtri(v);a=tx[:,None,None];b=ty[None,:,None];
 def nll(r):
  t=r*(nodes+1)/2; den=1-t*t; inte=np.exp(-(a*a-2*t*a*b+b*b)/(2*den))/(2*np.pi*np.sqrt(den));c=u[:,None]*v[None,:]+r/2*(inte@weights); C=np.zeros((nx+1,ny+1)); C[1:-1,1:-1]=c;C[-1,1:-1]=v;C[1:-1,-1]=u;C[-1,-1]=1;p=np.diff(np.diff(C,axis=0),axis=1);return -(counts*np.log(np.maximum(p,1e-14))).sum()
 fit=optimize.minimize_scalar(nll,bounds=(-.97,.97),method='bounded',options={'xatol':1e-7});return fit.x,fit.success
pairs=[];mat=[]
for site in [1,2]:
 f=D[D.sitenumber==site]; shared=sum([base[k] for k in ['openness','egalitarianism','rule_following']],[])
 blocks=[(k,'documented',vs) for k,vs in base.items() if k!='tolerance' or site==2]+[(k,'candidate_inclusive',base[k]+[v]) for k,v in extra.items()]+[('shared_battery','documented',shared),('shared_battery','candidate_inclusive',shared+list(extra.values()))]
 for dom,fam,cols in blocks:
  x=f[cols].dropna().to_numpy();k=len(cols);C=np.eye(k)
  for i,j in it.combinations(range(k),2):
   c,ok=poly(x[:,i],x[:,j]);C[i,j]=C[j,i]=c;pairs.append(dict(site={1:'Kuwait',2:'Saudi'}[site],domain=dom,family=fam,n=len(x),item1=cols[i],item2=cols[j],polychoric=c,pearson=np.corrcoef(x[:,i],x[:,j])[0,1],spearman=stats.spearmanr(x[:,i],x[:,j]).statistic,converged=ok,boundary=abs(c)>.965))
  ev=np.linalg.eigvalsh(C)[::-1];r=C[np.triu_indices(k,1)].mean();mat.append(dict(site={1:'Kuwait',2:'Saudi'}[site],domain=dom,family=fam,n=len(x),k=k,average_polychoric=r,ordinal_standardized_alpha=k*r/(1+(k-1)*r),largest_eigenvalue=ev[0],pc1_variance=ev[0]/k,min_eigenvalue=ev[-1],positive_definite=ev[-1]>0,eigenvalues=';'.join(f'{v:.7f}' for v in ev)))
pd.DataFrame(pairs).to_csv(out/'polychoric_pairs.csv',index=False);pd.DataFrame(mat).to_csv(out/'polychoric_summary.csv',index=False)
# Cross-site interaction on complete 11-item sample. Not identification of country differences (bundled designs).
shared=['openness','egalitarianism','rule_following'];f=D.dropna(subset=sum([base[k] for k in shared],[])+list(extra.values()));rows=[]
for o,r in it.product([False,True],repeat=2):
 specs={k:base[k]+([extra[k]] if (k=='openness' and o) or (k=='rule_following' and r) else []) for k in shared}
 for weight in ['equal_domain','equal_item']:
  y=pd.concat([f[specs[k]].mean(axis=1) for k in shared],axis=1).mean(axis=1) if weight=='equal_domain' else f[sum(specs.values(),[])].mean(axis=1);X=sm.add_constant(pd.DataFrame({'female':f.female,'saudi':f.saudi,'interaction':f.female*f.saudi}));m=sm.OLS(y,X).fit(cov_type='HC2',use_t=True);ci=m.conf_int().loc['interaction'];rows.append(dict(openness_candidate=o,rule_candidate=r,weight=weight,n=len(f),kuwait_effect=m.params.female,saudi_effect=m.params.female+m.params.interaction,saudi_minus_kuwait=m.params.interaction,ci_low=ci.iloc[0],ci_high=ci.iloc[1],p=m.pvalues.interaction))
pd.DataFrame(rows).to_csv(out/'joint_site_interactions.csv',index=False)
