import sys,pathlib,re,itertools as it
import numpy as np,pandas as pd,statsmodels.api as sm
from scipy import stats,optimize
from statsmodels.stats.multitest import multipletests
from docx import Document
from read_sav import read_sav
src,app,out=map(pathlib.Path,sys.argv[1:4]);out.mkdir(exist_ok=True,parents=True)
D=read_sav(src);assert D.shape==(389,43)
D['F']=(D.treatment==1).astype(int);D['K']=(D.sitenumber==1).astype(int)
O=['o_twosides','o_r_onecorrect'];E=['w_equalpay','w_improve'];R=['govben_r','bribe_r','speed_r','exagres_r','hirefamily_r'];Q=['q7a','q7b_r','q7c','q7d'];L=['bribe_r','speed_r']
P={'openness':'openmind_bd','egalitarianism':'women_ie','rule':'just_abceg_r','law':'just_bc_r','tolerance':'tolerance_q7'}; labels={1:'Kuwait',2:'Saudi',0:'Pooled'}
for n,vs in [('openness',O),('egalitarianism',E),('rule',R),('law',L),('tolerance',Q)]: assert np.allclose(D[P[n]],D[vs].mean(axis=1),equal_nan=True)
for v,items in [('open_exp',O+['o_r_wrong']),('rule_exp',R+['litter_r'])]:D[v]=D[items].mean(axis=1)
D['joint_pub']=D[[P[k] for k in ['openness','egalitarianism','rule']]].mean(axis=1,skipna=False);D['joint_exp']=D[['open_exp','women_ie','rule_exp']].mean(axis=1,skipna=False)
for name,vs in [('pub',O+E+R),('exp',O+E+R+['o_r_wrong','litter_r'])]:
 mask=D[vs].notna().all(axis=1); a=D[O+(['o_r_wrong'] if name=='exp' else [])].mean(axis=1);b=D[E].mean(axis=1);c=D[R+(['litter_r'] if name=='exp' else [])].mean(axis=1)
 D['joint_'+name+'_complete']=((a+b+c)/3).where(mask);D['joint_'+name+'_sa_complete']=((a+b+c+D[Q].mean(axis=1))/4).where(mask & D[Q].notna().all(axis=1))
D['fixed11']=D[O+E+R+['o_r_wrong','litter_r']].notna().all(axis=1)
for k,vs in [('open_pub_fixed',O),('open_exp_fixed',O+['o_r_wrong']),('eq_fixed',E),('rule_pub_fixed',R),('rule_exp_fixed',R+['litter_r'])]:D[k]=D[vs].mean(axis=1).where(D.fixed11)
D['joint_pub_fixed']=D[['open_pub_fixed','eq_fixed','rule_pub_fixed']].mean(axis=1,skipna=False);D['joint_exp_fixed']=D[['open_exp_fixed','eq_fixed','rule_exp_fixed']].mean(axis=1,skipna=False)
def sub(s):return D if s==0 else D[D.sitenumber==s]
def save(rows,name):pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False)
def fit(x,y,m,cat=False,site=False,rob=True):
 z=x[['F','K',y,m]].dropna().copy();f=z.F.to_numpy();r=z[m].to_numpy();k=z.K.to_numpy();Y=z[y].to_numpy();A=[np.ones(len(z)),f];names=['const','F']; ms=[(r==v).astype(float) for v in [2,3]] if cat else [r];mn=['m2','m3'] if cat else ['m'];A+=ms;names+=mn;A += [f*v for v in ms];names += ['F:'+v for v in mn];ix=list(range(2+len(ms),2+2*len(ms)))
 if site:A += [k,k*f]+[k*v for v in ms];names+=['K','KF']+['K:'+v for v in mn]
 X=np.column_stack(A);mod=sm.OLS(Y,X).fit(cov_type='HC2' if rob else 'nonrobust',use_t=True);assert np.linalg.matrix_rank(X)==X.shape[1];b=mod.params[ix];se=mod.bse[ix];rr=np.eye(X.shape[1])[ix];p=float(mod.f_test(rr).pvalue);ci=mod.conf_int()[ix];return dict(n=len(z),p=p,b=b[0],se=se[0],lo=ci[0,0],hi=ci[0,1],b2=b[1] if cat else np.nan,se2=se[1] if cat else np.nan,lo2=ci[1,0] if cat else np.nan,hi2=ci[1,1] if cat else np.nan,sd_y=Y.std(ddof=1),sd_m=r.std(ddof=1)),mod,z,X,ix
# Appendix E exact comparison
A=Document(app);table=A.tables[4];repro=[];original=[]
for j,(name,y) in enumerate(P.items()):
 for s in ([2] if name=='tolerance' else [1,2,0]):
  x=sub(s)[[y,'treatment','relig','treat_relig']].dropna();m=sm.OLS(x[y],sm.add_constant(x[['treatment','relig','treat_relig']])).fit();col={1:2,2:3,0:4}[s]
  for i,term in enumerate(m.params.index):
   cell=table.rows[1+4*j+i].cells[col].text;v=re.match(r'\s*(-?\d+(?:\.\d+)?)\s*\((-?\d+(?:\.\d+)?)\)',cell);assert v,cell
   b,se=map(float,v.groups());repro.append(dict(site=labels[s],outcome=name,term=term,n=len(x),published_b=b,published_se=se,b=m.params[term],se=m.bse[term],p=m.pvalues[term],match_b=abs(b-m.params[term])<=.0051,match_se=abs(se-m.bse[term])<=.0051))
  res,*_=fit(sub(s),y,'relig',rob=False);original.append(dict(site=labels[s],outcome=name,**res))
save(repro,'appendix_E');orig=pd.DataFrame(original);orig['holm']=multipletests(orig.p,method='holm')[1];orig.to_csv(out/'original_religiosity.csv',index=False)
# age, income and religiosity adjusted family; pooled site-specific nuisance terms
rows=[]
for name,y in P.items():
 for s in ([2] if name=='tolerance' else [1,2,0]):
  for m in ['age','income','relig']:
   res,*_=fit(sub(s),y,m,site=(s==0));rows.append(dict(site=labels[s],outcome=name,moderator=m,**res))
M=pd.DataFrame(rows);M['holm_all']=multipletests(M.p,method='holm')[1];M['holm_moderator']=M.groupby('moderator').p.transform(lambda x:multipletests(x,method='holm')[1]);M['mde80_raw']=2.8016*M.se;M['mde80_sd_per_sd']=M.mde80_raw*M.sd_m/M.sd_y;M.to_csv(out/'demographic_moderators.csv',index=False)
# model multiverse plus joint scores, categorical and linear, robust
rows=[]
for name,y in list(P.items())+[('open_exp','open_exp'),('rule_exp','rule_exp'),('joint_pub','joint_pub'),('joint_exp','joint_exp'),('open_pub_fixed','open_pub_fixed'),('open_exp_fixed','open_exp_fixed'),('eq_fixed','eq_fixed'),('rule_pub_fixed','rule_pub_fixed'),('rule_exp_fixed','rule_exp_fixed'),('joint_pub_fixed','joint_pub_fixed'),('joint_exp_fixed','joint_exp_fixed'),('joint_pub_sa','joint_pub_sa_complete'),('joint_exp_sa','joint_exp_sa_complete')]:
 for s in ([2] if name in ['tolerance','joint_pub_sa','joint_exp_sa'] else [1,2,0]):
  for cat in [False,True]:
   for site in ([False,True] if s==0 else [False]):
    res,*_=fit(sub(s),y,'relig',cat,site);rows.append(dict(site=labels[s],outcome=name,model=('categorical' if cat else 'linear')+('_site' if site else ''),**res))
M=pd.DataFrame(rows);M['holm_all']=multipletests(M.p,method='holm')[1];M.to_csv(out/'religiosity_multiverse.csv',index=False)
# subgroup descriptive effects
rows=[]
for s in [1,2,0]:
 for name,y in list(P.items())+[('joint_pub','joint_pub'),('joint_exp','joint_exp')]:
  if name=='tolerance' and s!=2:continue
  for r in [1,2,3]:
   z=sub(s);z=z[z.relig==r];a=z[z.F==1][y].dropna();b=z[z.F==0][y].dropna();d=a.mean()-b.mean();se=np.sqrt(a.var()/len(a)+b.var()/len(b));p=stats.ttest_ind(a,b,equal_var=False).pvalue;rows.append(dict(site=labels[s],outcome=name,relig=r,n_f=len(a),n_m=len(b),effect=d,se=se,lo=d-1.96*se,hi=d+1.96*se,p=p))
save(rows,'subgroups')
# post-treatment variables: difference in availability and observed scores
D['feminine']=D[['warm','truthful']].mean(axis=1,skipna=False);D['masculine']=D[['decisive','powerful']].mean(axis=1,skipna=False);D['stereo_diff']=D.feminine-D.masculine;D['stereo_available']=D.warm_truthful-D.decisive_powerful;D['male_typed']=11-D.masculine
rows=[]
for v in ['relig','age','income','warm','truthful','decisive','powerful','feminine','masculine','stereo_diff','stereo_available']:
 for s in ([2] if v not in ['relig','age','income'] else [1,2,0]):
  z=sub(s);a=z[z.F==1][v];b=z[z.F==0][v]
  for typ in ['observed','missing']:
   aa=a.dropna() if typ=='observed' else a.isna().astype(float);bb=b.dropna() if typ=='observed' else b.isna().astype(float);d=aa.mean()-bb.mean();se=np.sqrt(aa.var()/len(aa)+bb.var()/len(bb));p=stats.ttest_ind(aa,bb,equal_var=False).pvalue if se>0 else 1.;rows.append(dict(site=labels[s],variable=v,type=typ,n_f=len(aa),n_m=len(bb),mean_f=aa.mean(),mean_m=bb.mean(),effect=d,se=se,lo=d-1.96*se,hi=d+1.96*se,p=p))
M=pd.DataFrame(rows);M['holm']=multipletests(M.p,method='holm')[1];M.to_csv(out/'posttreatment_balance.csv',index=False)
# stereotype structure
rows=[];z=sub(2)
for v,mid in [('warm',5.5),('truthful',5.5),('decisive',5.5),('powerful',5.5),('feminine',5.5),('masculine',5.5),('stereo_diff',0),('stereo_available',0)]:
 a=z[v].dropna();tt=stats.ttest_1samp(a,mid);se=stats.sem(a);rows.append(dict(variable=v,n=len(a),mean=a.mean(),sd=a.std(),midpoint=mid,lo=a.mean()-stats.t.ppf(.975,len(a)-1)*se,hi=a.mean()+stats.t.ppf(.975,len(a)-1)*se,p=tt.pvalue,d=(a.mean()-mid)/a.std()))
M=pd.DataFrame(rows);M['holm']=multipletests(M.p,method='holm')[1];M.to_csv(out/'stereotype_midpoints.csv',index=False)
z[['warm','truthful','decisive','powerful']].corr().to_csv(out/'stereotype_correlations.csv')
rows=[]
for name,y in list(P.items())+[('joint_pub','joint_pub_sa_complete'),('joint_exp','joint_exp_sa_complete')]:
 for v in ['warm','truthful','feminine','male_typed','stereo_diff','stereo_available']:
  res,*_=fit(z,y,v);res['standardized_interaction']=res['b']*res['sd_m']/res['sd_y'];res['mde80_sd_per_sd']=2.8016*res['se']*res['sd_m']/res['sd_y'];rows.append(dict(outcome=name,moderator=v,**res))
M=pd.DataFrame(rows);M['holm']=multipletests(M.p,method='holm')[1];M.to_csv(out/'stereotype_moderation.csv',index=False)
# missing moderator sensitivity for headline pooled outcome: fill all missing within arm with chosen level
rows=[]
for f,m in it.product([1,2,3],repeat=2):
 z=D.copy();z.loc[z.relig.isna()&(z.F==1),'relig']=f;z.loc[z.relig.isna()&(z.F==0),'relig']=m
 for adj in [False,True]:
  res,*_=fit(z,'women_ie','relig',site=adj,rob=adj);rows.append(dict(fill_f=f,fill_m=m,site_adjusted=adj,**res))
save(rows,'religiosity_missing_stress')
# one observation reclassification sensitivity, traditional OLS as published. report counts not IDs.
rows=[];z=D[['F','K','women_ie','relig']].dropna().copy();Y=z.women_ie.to_numpy();f=z.F.to_numpy();r=z.relig.to_numpy()
def ols(r):
 X=np.column_stack([np.ones(len(r)),f,r,f*r]);inv=np.linalg.inv(X.T@X);b=inv@X.T@Y;e=Y-X@b;se=np.sqrt(inv[-1,-1]*(e@e)/(len(Y)-4));return b[-1],2*stats.t.sf(abs(b[-1]/se),len(Y)-4)
for i in range(len(r)):
 for q in [r[i]-1,r[i]+1]:
  if q not in [1,2,3]:continue
  rr=r.copy();rr[i]=q;b,p=ols(rr);rows.append(dict(arm=int(f[i]),from_category=int(r[i]),to_category=int(q),b=b,p=p))
M=pd.DataFrame(rows);M.to_csv(out/'one_record_recoding.csv',index=False)
# Bounds for all retained and excluded cases. Endpoint imputation for missing retained scalar outcome, and all allocations of excluded cases. No sample identification assumption beyond 1-7 support.
rows=[]
for name,y in list(P.items())+[(v,v) for v in ['open_exp','rule_exp','joint_pub','joint_exp','joint_pub_complete','joint_exp_complete','joint_pub_sa_complete','joint_exp_sa_complete']]:
 for s in ([2] if name=='tolerance' or '_sa_' in name else [1,2]):
  z=sub(s);a=z[z.F==1][y];b=z[z.F==0][y];na,nb=len(a),len(b);ma,mb=a.isna().sum(),b.isna().sum();A,B=a.sum(),b.sum();ex={1:3,2:6}[s];res=[]
  for k in range(ex+1):
   lo=(A+ma+k)/(na+k)-(B+7*(mb+ex-k))/(nb+ex-k);hi=(A+7*(ma+k))/(na+k)-(B+mb+ex-k)/(nb+ex-k);res.append((lo,hi,k))
  rows.append(dict(site=labels[s],outcome=name,n_f=na,n_m=nb,missing_f=ma,missing_m=mb,observed=a.mean()-b.mean(),retained_low=(A+ma)/na-(B+7*mb)/nb,retained_high=(A+7*ma)/na-(B+mb)/nb,full_low=min(res)[0],full_high=max(res,key=lambda v:v[1])[1],min_allocation=min(res)[2],max_allocation=max(res,key=lambda v:v[1])[2]))
M=pd.DataFrame(rows); pooled=[]
for name,g in M.groupby('outcome'):
 if len(g)!=2:continue
 g=g.set_index('site').loc[['Kuwait','Saudi']];pooled.append(dict(site='Pooled',outcome=name,retained_low=np.average(g.retained_low,weights=[198,191]),retained_high=np.average(g.retained_high,weights=[198,191]),full_low=np.average(g.full_low,weights=[201,197]),full_high=np.average(g.full_high,weights=[201,197])))
pd.concat([M,pd.DataFrame(pooled)],ignore_index=True).to_csv(out/'missing_bounds.csv',index=False)
# Correlated hierarchical shrinkage of six standardized within-site slopes, common complete sample, HC2 covariance via influence functions
S=[];C=[];J=[]
for family,ys in [('published',['open_pub_fixed','eq_fixed','rule_pub_fixed']),('expanded',['open_exp_fixed','eq_fixed','rule_exp_fixed'])]:
 est=[];infs=[];lab=[]
 for s in [1,2]:
  z=sub(s);z=z[z.fixed11 & z.relig.notna()].copy();z['r_std']=(z.relig-z.relig.mean())/z.relig.std();
  for y in ys:
   z['y_std']=(z[y]-z[y].mean())/z[y].std();res,mod,dat,X,ix=fit(z,'y_std','r_std');i=ix[0];inv=np.linalg.inv(X.T@X);hat=np.sum((X@inv)*X,axis=1);influence=(X@inv[:,i])*mod.resid/np.sqrt(1-hat);v=np.zeros(len(D));v[dat.index]=influence;infs.append(v);est.append(res['b']);lab.append(labels[s]+':'+y)
 y=np.array(est);V=np.array(infs)@np.array(infs).T;assert np.linalg.eigvalsh(V).min()>0
 for i,j in it.product(range(6),repeat=2):C.append(dict(family=family,row=lab[i],column=lab[j],covariance=V[i,j]))
 # Joint directional average and Wald under model-based normal approximation; no randomization inference for weak interaction null.
 w=np.ones(6)/6;se=np.sqrt(w@V@w);b=w@y;J.append(dict(family=family,mean=b,se=se,lo=b-1.96*se,hi=b+1.96*se,p_two=2*stats.norm.sf(abs(b/se)),p_directional=stats.norm.sf(b/se),wald=y@np.linalg.solve(V,y),p_omnibus=stats.chi2.sf(y@np.linalg.solve(V,y),6)))
 # independent residual heterogeneity + shared mean, priors not selection correction
 for prior,m,h in [('skeptical',.15,.10),('moderate',.30,.20),('wide',.60,.40)]:
  grid=stats.halfnorm.ppf((np.arange(256)+.5)/256,scale=h);means=[];vars=[];logw=[];Lmat=np.vstack([np.eye(6),np.ones(6)/6,np.r_[np.ones(3)/3,np.zeros(3)],np.r_[np.zeros(3),np.ones(3)/3]])
  for tau in grid:
   P0=m*m*np.ones((6,6))+tau*tau*np.eye(6);G=P0+V;M0=P0@np.linalg.solve(G,y);W=P0-P0@np.linalg.solve(G,P0);means.append(Lmat@M0);vars.append(np.diag(Lmat@W@Lmat.T));logw.append(-.5*(np.linalg.slogdet(G)[1]+y@np.linalg.solve(G,y)))
  ww=np.exp(np.array(logw)-max(logw));ww/=ww.sum();means=np.array(means);sd=np.sqrt(np.array(vars))
  for j,l in enumerate(lab+['average','Kuwait average','Saudi average']):
   cdf=lambda x:ww@stats.norm.cdf((x-means[:,j])/sd[:,j]);lo,hi=[optimize.brentq(lambda x:cdf(x)-p,-5,5) for p in [.025,.975]];S.append(dict(family=family,prior=prior,estimand=l,raw=Lmat[j]@y,posterior=ww@means[:,j],lo=lo,hi=hi,prob_positive=1-cdf(0),mean_tau=ww@grid))
save(S,'shrinkage');save(C,'sampling_covariance');save(J,'joint_moderation');print('Appendix coefficients and SE checks:',sum(r['match_b'] for r in repro),sum(r['match_se'] for r in repro),len(repro));print('Done')
# Extension: compare against original 3-decimal SPSS output, explaining small double rounding discrepancies.
output=src.with_name('JonesCW_SPSS_Output.docx')
if output.exists():
 T=Document(output).tables;rr=[];i=0
 for s in [1,2,0]:
  for name,y in P.items():
   if name=='tolerance' and s==1:continue
   x=sub(s)[[y,'treatment','relig','treat_relig']].dropna();m=sm.OLS(x[y],sm.add_constant(x[['treatment','relig','treat_relig']])).fit();tab=T[29+4*i];i+=1
   for j,term in enumerate(m.params.index):
    row=[c.text for c in tab.rows[3+j].cells];b,se,t=map(float,[row[2],row[3],row[5]]);pp=row[6];pv=m.pvalues[term];match_p=pv<.001 if '<' in pp else abs(pv-float(pp))<=.00051;rr.append(dict(site=labels[s],outcome=name,term=term,b=m.params[term],archived_b=b,se=m.bse[term],archived_se=se,t=m.tvalues[term],archived_t=t,p=pv,archived_p=pp,match=abs(m.params[term]-b)<=.00051 and abs(m.bse[term]-se)<=.00051 and abs(m.tvalues[term]-t)<=.00051 and match_p))
 save(rr,'spss_regression_crosscheck')
# Full fixed-weight target scores; exploit each observed item rather than discard partial records.
rows=[]
for name,domains in [('pub',[O,E,R]),('exp',[O+['o_r_wrong'],E,R+['litter_r']]),('openness_pub',[O]),('openness_exp',[O+['o_r_wrong']]),('rule_pub',[R]),('rule_exp',[R+['litter_r']]),('egalitarianism',[E]),('tolerance',[Q]),('sa_pub',[O,E,R,Q]),('sa_exp',[O+['o_r_wrong'],E,R+['litter_r'],Q])]:
 for s in ([2] if name.startswith('sa_') or name=='tolerance' else [1,2]):
  z=sub(s);a=z[z.F==1];b=z[z.F==0];n,m=len(a),len(b);ex={1:3,2:6}[s];scores=lambda x,v:sum(x[vs].fillna(v).mean(axis=1).sum() for vs in domains)/len(domains);al,ah,bl,bh=scores(a,1),scores(a,7),scores(b,1),scores(b,7)
  lo=[(al+k)/(n+k)-(bh+7*(ex-k))/(m+ex-k) for k in range(ex+1)];hi=[(ah+7*k)/(n+k)-(bl+ex-k)/(m+ex-k) for k in range(ex+1)];rows.append(dict(site=labels[s],outcome=name,retained_low=al/n-bh/m,retained_high=ah/n-bl/m,full_low=min(lo),full_high=max(hi),min_alloc=np.argmin(lo),max_alloc=np.argmax(hi)))
M=pd.DataFrame(rows);pooled=[]
for name,g in M.groupby('outcome'):
 if len(g)!=2:continue
 g=g.set_index('site').loc[['Kuwait','Saudi']];pooled.append(dict(site='Pooled',outcome=name,retained_low=np.average(g.retained_low,weights=[198,191]),retained_high=np.average(g.retained_high,weights=[198,191]),full_low=np.average(g.full_low,weights=[201,197]),full_high=np.average(g.full_high,weights=[201,197])))
pd.concat([M,pd.DataFrame(pooled)],ignore_index=True).to_csv(out/'itemwise_bounds.csv',index=False)
# Joint moderation tests across 3 demographic variables on fixed11 data; a separate retrospective family.
rows=[]
for name,y in [('published','joint_pub_fixed'),('expanded','joint_exp_fixed')]:
 for s in [1,2,0]:
  for v in ['relig','age','income']:
   res,*_=fit(sub(s),y,v,site=(s==0));rows.append(dict(family=name,site=labels[s],moderator=v,**res))
M=pd.DataFrame(rows);M['holm_all']=multipletests(M.p,method='holm')[1];M.to_csv(out/'joint_demographic_family.csv',index=False)
# Joint expanded score with missing religiosity filled arm-uniformly, as above.
rows=[]
for f,m in it.product([1,2,3],repeat=2):
 z=D.copy();z.loc[z.relig.isna()&(z.F==1),'relig']=f;z.loc[z.relig.isna()&(z.F==0),'relig']=m
 res,*_=fit(z,'joint_exp_fixed','relig',site=True);rows.append(dict(fill_f=f,fill_m=m,**res))
save(rows,'joint_missing_religiosity')
# Subgroup estimates on fixed battery, site-stratified via within-site sample size weights.
rows=[]
for name,y in [('published','joint_pub_fixed'),('expanded','joint_exp_fixed')]:
 for r in [1,2,3]:
  z=D[D.relig==r];w=[];ds=[];vs=[];nf=nm=0
  for s in [1,2]:
   g=z[z.sitenumber==s];a=g[g.F==1][y].dropna();b=g[g.F==0][y].dropna();d=a.mean()-b.mean();v=a.var()/len(a)+b.var()/len(b);w.append(len(a)+len(b));ds.append(d);vs.append(v);nf+=len(a);nm+=len(b);se=np.sqrt(v);rows.append(dict(family=name,site=labels[s],relig=r,n_f=len(a),n_m=len(b),effect=d,se=se,lo=d-1.96*se,hi=d+1.96*se))
  w=np.array(w)/sum(w);d=w@ds;se=np.sqrt((w*w)@vs);rows.append(dict(family=name,site='Pooled',relig=r,n_f=nf,n_m=nm,effect=d,se=se,lo=d-1.96*se,hi=d+1.96*se))
save(rows,'joint_subgroups')
# Balance of reported religiosity categories including nonresponse (Pearson omnibus, no causal stability implication).
rows=[]
for s in [1,2,0]:
 z=sub(s);tab=pd.crosstab(z.F,z.relig.fillna(0));stat,p,df,_=stats.chi2_contingency(tab);rows.append(dict(site=labels[s],chi2=stat,df=df,p=p,f_missing=tab.loc[1,0],m_missing=tab.loc[0,0],f_relig=tab.loc[1,1],m_relig=tab.loc[0,1],f_somewhat=tab.loc[1,2],m_somewhat=tab.loc[0,2],f_not=tab.loc[1,3],m_not=tab.loc[0,3]))
save(rows,'religiosity_distribution')
# Extension: direct site heterogeneity of interaction slopes (independent sites), model-based.
rows=[]
for name,y in [('published','joint_pub_fixed'),('expanded','joint_exp_fixed'),('egalitarianism','women_ie')]:
 a,*_=fit(sub(1),y,'relig');b,*_=fit(sub(2),y,'relig');d=b['b']-a['b'];se=np.hypot(a['se'],b['se']);rows.append(dict(outcome=name,kuwait=a['b'],saudi=b['b'],difference=d,se=se,lo=d-1.96*se,hi=d+1.96*se,p=2*stats.norm.sf(abs(d/se))))
save(rows,'site_moderation')
# Sensitivity to within-arm/site reclassification preserving the exact religiosity marginals.
# Greedy adversarial adjacent swaps, each record changed at most once. This is a stress test, not a probability model.
z=D[['F','K','joint_exp_fixed','relig']].dropna();Y=z.joint_exp_fixed.to_numpy();f=z.F.to_numpy();k=z.K.to_numpy();r=z.relig.to_numpy();rr=r.copy();used=set();rows=[]
def ols_hc2(r):
 X=np.column_stack([np.ones(len(r)),f,r,f*r,k,k*f,k*r]);inv=np.linalg.inv(X.T@X);b=inv@X.T@Y;e=Y-X@b;h=np.sum((X@inv)*X,axis=1);u=(X@inv[:,3])*e/np.sqrt(1-h);se=np.sqrt(u@u);return b[3],2*stats.t.sf(abs(b[3]/se),len(Y)-7)
b,p=ols_hc2(rr);rows.append(dict(swaps=0,records_reclassified=0,interaction=b,p=p));
for step in range(1,11):
 best=None
 for i in range(len(r)):
  if i in used:continue
  for j in np.flatnonzero((f==f[i])&(k==k[i])&(np.abs(rr-rr[i])==1)):
   if j<=i or j in used:continue
   test=rr.copy();test[i],test[j]=test[j],test[i];b,p=ols_hc2(test)
   if best is None or b<best[0]:best=(b,p,i,j)
 if best is None:break
 b,p,i,j=best;rr[i],rr[j]=rr[j],rr[i];used.update([i,j]);rows.append(dict(swaps=step,records_reclassified=2*step,interaction=b,p=p))
for a,b in it.product([0,1],repeat=2):assert np.array_equal(np.sort(r[(f==a)&(k==b)]),np.sort(rr[(f==a)&(k==b)]))
save(rows,'balanced_recoding_stress')
