import sys, pathlib, itertools as it, math, hashlib
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.api as sm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from read_sav import read_sav
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
D=read_sav(src); assert D.shape==(389,43) and not D.duplicated(['sitenumber','ID']).any()
D['female']=(D.treatment==1).astype(int)
rev={'o_r_onecorrect':'o_onecorrect','govben_r':'govben','bribe_r':'bribe','speed_r':'speed','exagres_r':'exagres','hirefamily_r':'hirefamily','q7b_r':'q7b'}
for v,raw in rev.items():
 x=(8-D[raw]).where(D[raw].isin(range(1,8))); assert np.allclose(x,D[v],equal_nan=True); D[v]=x
base={'openness':['o_twosides','o_r_onecorrect'],'egalitarianism':['w_equalpay','w_improve'],'rule_following':['govben_r','bribe_r','speed_r','exagres_r','hirefamily_r'],'tolerance':['q7a','q7b_r','q7c','q7d']}
extra={'openness':'o_r_wrong','rule_following':'litter_r'}
archive={'openness':'openmind_bd','egalitarianism':'women_ie','rule_following':'just_abceg_r','tolerance':'tolerance_q7'}
for k,vs in base.items():assert np.allclose(D[vs].mean(axis=1),D[archive[k]],equal_nan=True)
assert np.allclose(D[['bribe_r','speed_r']].mean(axis=1),D.just_bc_r,equal_nan=True)
site_name={0:'Pooled',1:'Kuwait',2:'Saudi'}
rng=np.random.default_rng(20261201)
def subsets(vs,kmin=2):return [tuple(x) for k in range(kmin,len(vs)+1) for x in it.combinations(vs,k)]
def frame(site):return D if site==0 else D[D.sitenumber==site]
def sites(dom):return [2] if dom=='tolerance' else [1,2,0]
def alpha(a):
 a=np.asarray(a,float); k=a.shape[1]; v=a.var(axis=0,ddof=1).sum(); s=a.sum(axis=1).var(ddof=1)
 return k/(k-1)*(1-v/s) if k>1 and s>0 else np.nan
def avgcorr(a):
 c=np.corrcoef(a,rowvar=False); return c[np.triu_indices(len(c),1)].mean()
def effect(f,y):
 x=f.assign(y=y).dropna(subset=['y']); a=x.loc[x.female==1,'y']; b=x.loc[x.female==0,'y']; n,m=len(a),len(b)
 if min(n,m)<2:return {}
 X=pd.DataFrame({'const':1.,'female':x.female},index=x.index)
 if x.sitenumber.nunique()>1:X['saudi']=(x.sitenumber==2).astype(int)
 model=sm.OLS(x.y,X).fit(cov_type='HC2',use_t=True); est=model.params.female; ci=model.conf_int().loc['female']; ss=sum(((z.y-z.y.mean())**2).sum() for _,z in x.groupby(['sitenumber','female'])); sd=np.sqrt(ss/(len(x)-x.groupby(['sitenumber','female']).ngroups))
 return dict(n=len(x),n_female=n,n_male=m,difference=est,se=model.bse.female,ci_low=ci.iloc[0],ci_high=ci.iloc[1],p=model.pvalues.female,d=est/sd if sd else np.nan,mean_female=a.mean(),mean_male=b.mean())
def score(f,vs,rule):
 x=f[list(vs)]; mincount={'available':1,'half':math.ceil(len(vs)/2),'complete':len(vs)}[rule];return x.mean(axis=1).where(x.count(axis=1)>=mincount)
def save(rows,name):
 x=pd.DataFrame(rows); x.to_csv(out/(name+'.csv'),index=False); return x
# Item audit, oriented and raw distribution diagnostics
items={v:k for k,vs in base.items() for v in vs}; items.update({v:k for k,v in extra.items()})
rows=[]
for v,dom in items.items():
 for site in sites(dom):
  f=frame(site)
  for arm in ['all',1,0]:
   x=f if arm=='all' else f[f.female==arm];s=x[v].dropna();r=dict(domain=dom,item=v,conditional=v in extra.values(),site=site_name[site],arm=arm,n_total=len(x),n=len(s),mean=s.mean(),sd=s.std(),floor=(s==1).mean(),ceiling=(s==7).mean())
   r.update({f'count_{i}':int((s==i).sum()) for i in range(1,8)});rows.append(r)
save(rows,'item_distributions')
# Complete-case measurement, bootstrap; compare published and expanded on same family sample
rel=[]; cors=[]; rest=[]; pa=[]; load=[]
for dom,orig in base.items():
 for family,vs in [('documented',orig)]+([('candidate_inclusive',orig+[extra[dom]])] if dom in extra else []):
  for site in sites(dom):
   f=frame(site).dropna(subset=vs)
   for spec,cols in [('published',orig)]+([('expanded',vs)] if family=='candidate_inclusive' else []):
    for arm in ['all',1,0]:
     x=f if arm=='all' else f[f.female==arm];a=x[cols].to_numpy();k=len(cols); ac=avgcorr(a);ar=alpha(a)
     gr=[np.flatnonzero((x.sitenumber.to_numpy()==s)&(x.female.to_numpy()==t)) for s,t in x.groupby(['sitenumber','female']).groups]
     # vectorized bootstrap stratified by site and arm
     ix=np.concatenate([rng.choice(g,size=(2000,len(g)),replace=True) for g in gr],axis=1); samples=a[ix]; bs=k/(k-1)*(1-samples.var(axis=1,ddof=1).sum(axis=1)/samples.sum(axis=2).var(axis=1,ddof=1)); lo,hi=np.nanpercentile(bs,[2.5,97.5])
     rho=avgcorr(stats.rankdata(a,axis=0));rel.append(dict(domain=dom,family=family,spec=spec,site=site_name[site],arm=arm,n=len(x),k=k,alpha=ar,alpha_low=lo,alpha_high=hi,average_r=ac,standardized_alpha=k*ac/(1+(k-1)*ac),average_spearman=rho))
     if arm=='all':
      for i,j in it.combinations(range(k),2):cors.append(dict(domain=dom,family=family,spec=spec,site=site_name[site],item1=cols[i],item2=cols[j],n=len(x),pearson=stats.pearsonr(a[:,i],a[:,j]).statistic,spearman=stats.spearmanr(a[:,i],a[:,j]).statistic))
      for i,v in enumerate(cols):rest.append(dict(domain=dom,family=family,spec=spec,site=site_name[site],item=v,n=len(x),item_rest_r=stats.pearsonr(a[:,i],np.delete(a,i,axis=1).mean(axis=1)).statistic,alpha_without=alpha(np.delete(a,i,axis=1))))
   # pooled within cell centering for correlations (no CI; centered observed scores)
   if site==0:
    a=(f[vs]-f.groupby(['sitenumber','female'])[vs].transform('mean')).to_numpy();r=avgcorr(a);k=len(vs);rel.append(dict(domain=dom,family=family,spec='full_family_centered',site='Pooled',arm='within_site_arm',n=len(f),k=k,alpha=alpha(a),average_r=r,standardized_alpha=k*r/(1+(k-1)*r)))
# permutation PCA diagnostics using complete data
for site in [1,2]:
 f=frame(site)
 blocks=[(dom,'documented',vs) for dom,vs in base.items() if site in sites(dom) and len(vs)>=3]+[(dom,'candidate_inclusive',base[dom]+[v]) for dom,v in extra.items()]
 shared=[v for dom in ['openness','egalitarianism','rule_following'] for v in base[dom]]
 blocks += [('shared_battery','documented',shared),('shared_battery','candidate_inclusive',shared+list(extra.values()))]
 if site==2:blocks += [('all_site_battery','documented',shared+base['tolerance']),('all_site_battery','candidate_inclusive',shared+base['tolerance']+list(extra.values()))]
 for dom,family,cols in blocks:
  x=f[cols].dropna();a=x.to_numpy(); k=len(cols)
  for method in ['pearson','spearman']:
   z=a if method=='pearson' else stats.rankdata(a,axis=0);z=(z-z.mean(axis=0))/z.std(axis=0,ddof=1);corr=z.T@z/(len(z)-1);ev,vec=np.linalg.eigh(corr);ev=ev[::-1];vec=vec[:,::-1];null=np.empty((1000,k))
   for i in range(1000):
    q=np.column_stack([rng.permutation(z[:,j]) for j in range(k)]);null[i]=np.linalg.eigvalsh(q.T@q/(len(q)-1))[::-1]
   cut=np.quantile(null,.95,axis=0);above=ev>cut; retained=next((i for i,v in enumerate(above) if not v),k)
   for i in range(k):pa.append(dict(site=site_name[site],domain=dom,family=family,method=method,n=len(z),component=i+1,eigenvalue=ev[i],null_95=cut[i],above=above[i],retained=retained))
   # orient first PC average positive; signed loadings
   sign=1 if vec[:,0].sum()>=0 else -1
   for j,v in enumerate(cols):load.append(dict(site=site_name[site],domain=dom,family=family,method=method,n=len(z),item=v,pc1_loading=vec[j,0]*np.sqrt(ev[0])*sign,pc1_variance=ev[0]/k))
save(rel,'reliability');save(cors,'item_correlations');save(rest,'item_rest');save(pa,'parallel_analysis');save(load,'component_loadings')
# multiverse all subsets, sample rules separated
fixed=[];vary=[];single=[];rank=[];sel=[];content=[];full=[];pol=[]
for dom,orig in base.items():
 for site in sites(dom):
  f=frame(site)
  for family,vs in [('documented',orig)]+([('candidate_inclusive',orig+[extra[dom]])] if dom in extra else []):
   fx=f.dropna(subset=vs)
   for cols in subsets(vs,1):
    r=dict(domain=dom,site=site_name[site],family=family,items=';'.join(cols),k=len(cols),published=set(cols)==set(orig),full=set(cols)==set(vs),contains_candidate=bool(set(cols)&set(extra.values())))
    if len(cols)==1:single.append(dict(**r,**effect(fx,fx[list(cols)].mean(axis=1))));continue
    y=fx[list(cols)].mean(axis=1);e=effect(fx,y);fixed.append(dict(**r,alpha=alpha(fx[list(cols)]),**e))
    for rule in ['available','complete']:
     vary.append(dict(**r,rule=rule,**effect(f,score(f,cols,rule))))
   for rule in ['available','half','complete']:
    full.append(dict(domain=dom,site=site_name[site],family=family,rule=rule,items=';'.join(vs),**effect(f,score(f,vs,rule))))
   if family=='candidate_inclusive':
    # fixed sample, compare published mean vs omitted score, alternative polarity stress test
    y=fx[orig].mean(axis=1)-fx[extra[dom]];sel.append(dict(domain=dom,site=site_name[site],**effect(fx,y)))
    for polarity in ['as_archived','reversed_stress']:
     y=(fx[orig].sum(axis=1)+(fx[extra[dom]] if polarity=='as_archived' else 8-fx[extra[dom]]))/len(vs);pol.append(dict(domain=dom,site=site_name[site],polarity=polarity,**effect(fx,y)))
# content contrasts, no cross-domain search
for site in [1,2,0]:
 f=frame(site)
 groups={'consider_both':['o_twosides'],'opinion_certainty':['o_r_onecorrect'],'employment_equality':['w_equalpay'],'instrumental_representation':['w_improve'],'law_subset':['bribe_r','speed_r'],'other_rule':['govben_r','exagres_r','hirefamily_r']}
 if site==2:groups.update({'religious_ethnic':['q7a','q7d'],'national_political':['q7b_r','q7c']})
 for label,vs in groups.items():
  content.append(dict(site=site_name[site],name=label,items=';'.join(vs),**effect(f,score(f,vs,'complete'))))
F=save(fixed,'multiverse_fixed');save(vary,'multiverse_varying');save(single,'singletons_fixed');save(full,'full_index_missingness');save(sel,'selection_contrasts');save(pol,'candidate_polarity');save(content,'content_contrasts')
summary=[];ranks=[];loo=[]
for (dom,site,fam),g in F.groupby(['domain','site','family'],sort=False):
 p=g[g.published].iloc[0];q=g[g.full].iloc[0]
 summary.append(dict(domain=dom,site=site,family=fam,n=int(p.n),specifications=len(g),positive=int((g.difference>0).sum()),nominal_positive=int(((g.difference>0)&(g.p<.05)).sum()),negative=int((g.difference<0).sum()),nominal_negative=int(((g.difference<0)&(g.p<.05)).sum()),min_d=g.d.min(),median_d=g.d.median(),max_d=g.d.max(),published_d=p.d,full_d=q.d,published_p=p.p,full_p=q.p))
 if fam=='candidate_inclusive':
  h=g[g.k==p.k];ranks.append(dict(domain=dom,site=site,n=p.n,n_equal_size=len(h),published_rank_descending=1+int((h.difference>p.difference+1e-10).sum()),published_rank_d=1+int((h.d>p.d+1e-10).sum()),published_difference=p.difference,published_d=p.d,min_difference=h.difference.min(),max_difference=h.difference.max(),min_d=h.d.min(),max_d=h.d.max()))
  for _,r in h.iterrows():loo.append(r.to_dict())
S=save(summary,'multiverse_summary');save(ranks,'equal_size_ranks');save(loo,'equal_size_specifications')
# Joint fixed complete battery; 4 inclusion combinations; omission families explicitly diagnostic
shared=['openness','egalitarianism','rule_following']; allcols=sum([base[k] for k in shared],[])+list(extra.values()); joint=[]
for site in [1,2,0]:
 f=frame(site);fx=f.dropna(subset=allcols)
 for o,r in it.product([False,True],repeat=2):
  specs={k:base[k]+([extra[k]] if (k=='openness' and o) or (k=='rule_following' and r) else []) for k in shared}
  for domainset in [shared,['egalitarianism','rule_following'],['openness','rule_following']]:
   for weight in ['equal_domain','equal_item']:
    y=pd.concat([fx[specs[k]].mean(axis=1) for k in domainset],axis=1).mean(axis=1) if weight=='equal_domain' else fx[sum([specs[k] for k in domainset],[])].mean(axis=1)
    joint.append(dict(site=site_name[site],sample='fixed_all_11',openness_candidate=o,rule_candidate=r,domains=';'.join(domainset),weight=weight,**effect(fx,y)))
  y=pd.concat([score(f,specs[k],'available') for k in shared],axis=1).dropna().mean(axis=1);joint.append(dict(site=site_name[site],sample='available_complete_domains',openness_candidate=o,rule_candidate=r,domains=';'.join(shared),weight='equal_domain',**effect(f,y)))
J=save(joint,'joint_sensitivity')
# Figures for candidate-inclusive domain fixed sample: sorted by standardized effect. All specs, no cherry picking.
for dom in extra:
 g=F[(F.domain==dom)&(F.family=='candidate_inclusive')];fig,axs=plt.subplots(1,3,figsize=(11,4.0),sharey=True)
 for ax,site in zip(axs,['Kuwait','Saudi','Pooled']):
  x=g[g.site==site].sort_values('d').reset_index(drop=True); idx=np.arange(1,len(x)+1);scale=x.difference/x.d;lo=x.ci_low/scale;hi=x.ci_high/scale
  ax.vlines(idx,lo,hi,color='#b6bfc7',lw=.8);ax.scatter(idx,x.d,c=np.where(x.contains_candidate,'#c28b45','#397caa'),s=16,zorder=3)
  for prop,marker in [('published','D'),('full','s')]:
   z=x[x[prop]];ax.scatter(z.index+1,z.d,facecolors='none',edgecolors='black',s=75,marker=marker,zorder=4,label=prop)
  ax.axhline(0,color='black',ls='--',lw=.7);ax.set_title(site);ax.set_xlabel('Specification rank');ax.xaxis.set_major_locator(plt.MaxNLocator(integer=True));ax.grid(axis='y',alpha=.15)
 axs[0].set_ylabel('Scaled difference (95% CI, fixed observed SD)');axs[-1].legend(fontsize=8,loc='best');fig.suptitle(f'{dom.replace("_"," ").title()}: all within-domain subsets (≥2 items)\nFixed complete sample; orange = includes undocumented candidate');fig.tight_layout();fig.savefig(out/f'{dom}_specification_curve.png',dpi=180);plt.close(fig)
print('SHA256',hashlib.sha256(src.read_bytes()).hexdigest()); print('Fixed multiverse',len(F),'varying',len(vary),'singletons',len(single));print(S.to_string(index=False));print('\nRANKS\n',pd.DataFrame(ranks).to_string(index=False));print('\nSELECTION\n',pd.DataFrame(sel).to_string(index=False));print('\nJOINT\n',J[(J.site=='Pooled')&(J['sample']=='fixed_all_11')].to_string(index=False))
