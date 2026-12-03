import sys, pathlib, warnings
import numpy as np,pandas as pd,statsmodels.api as sm
from scipy import stats
from statsmodels.stats.multitest import multipletests
from read_sav import read_sav
root=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path('/mnt/data'); out=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else pathlib.Path(__file__).parent;out.mkdir(exist_ok=True,parents=True)
d,m=read_sav(root/'Jones 22-0323.R1 SPSS Dataset.sav'); assert d.shape==(4411,47)
# Do not export interviewer names or case data.
m.drop(columns=['value_labels']).to_csv(out/'variable_inventory.csv',index=False)
C={2:'Lebanon',3:'Qatar',4:'Saudi Arabia',5:'Tunisia',6:'UAE',7:'Jordan'}
d['country']=d.q2.map(C);d['female']=d.q55-1;d['man']=d.q3_genderofrespondent==1
for c,r in [(2,'q54lebanon'),(3,'q54qatar'),(4,'q54ksa1'),(5,'q54tunisia'),(6,'q54uae'),(7,'q54jord')]:d.loc[d.q2==c,'district']=d.loc[d.q2==c,r]
d['district']=d.country+':'+d.district.astype(str); d['id']=d.country+':'+d.intno.astype(str);d['idsex']=d.id+':'+d.female.astype(str);d['idregion']=d.idsex+':'+d.district; d['datekey']=d.country+':'+d.date

def rng(x,lo,hi):return x.where(x.between(lo,hi))
def rec(x,groups):return x.map({i:j for j,ls in enumerate(groups,1) for i in ls})
d['age']=rec(d.q4,[range(18,27),range(27,40),range(40,100)]);d['age_year']=rng(d.q4,18,99);d['edu']=rec(d.q50,[range(1,6),range(6,9),[9,10]]);d['employ']=d.q6.map({1:1,2:0});d['married']=d.q52.map({1:0,2:1,3:0,4:0})
d['politics']=rec(d.q39a,[[1,2],[3,4],[5,6]]);d['safe']=pd.concat([rng(d.q35b,1,5),rng(d.q35f,1,5)],axis=1).mean(axis=1);d['surveillance']=pd.concat([6-rng(d.q35d,1,5),6-rng(d.q35g,1,5)],axis=1).mean(axis=1);d['laws']=rng(d.q37c,1,5);d['control']=d.q47a.map({1:0,2:1});d['relig']=rec(d.q49,[range(1,4),range(4,7),range(7,10)]);d['relig9']=rng(d.q49,1,9);d['progress']=rec(d.q48,[[1,2],[3],[4,5]])
for c,r,groups in [(2,'q51lebanon',[range(1,5),range(5,8),range(8,13)]),(5,'q51tunisia',[range(1,5),[5,6],range(7,13)]),(6,'q51uae',[range(1,8),[8,9],range(10,13)]),(7,'q51jord',[range(1,6),range(6,10),range(10,13)])]:
 ix=d.q2==c;d.loc[ix,'income']=rec(d.loc[ix,r],groups);d.loc[ix,'income_nr']=(d.loc[ix,r]>12).astype(float)
d['politics_nr']=np.where(d.q39a>6,1,np.where(d.q39a<6,0,np.nan));d['politics_nr_fixed']=(d.q39a>6).astype(float)
d['safe_nr']=(d.q35b>5).astype(int)+(d.q35f>5).astype(int);d['surveillance_nr']=(d.q35d>5).astype(int)+(d.q35g>5).astype(int);d['laws_nr']=(d.q37c>5).astype(float);d['control_nr']=(d.q47a>2).astype(float).where(d.q47a.notna());d['relig_nr']=(d.q49>9).astype(float).where(d.q49.notna());d['progress_nr']=(d.q48>5).astype(float)
base=d[d.man & d.q2.ne(4)].copy();cov=['age','edu','employ','married']
# Main published samples, matching syntax.
main={'politics':([2,3,5,6,7],False,-1),'safe':([2,3,5,6,7],False,-1),'surveillance':([2,3,5,6,7],False,-1),'laws':([2,3,5,6,7],False,-1),'control':([2,3,5,6],True,-1),'relig':([2,3,5,6],False,1),'income':([2,5,6,7],False,1),'progress':([2,3,5,6,7],False,1)}
nr={'politics_nr':([3,5,6,7],True,-1),'safe_nr':([3,5,6,7],False,1),'surveillance_nr':([3,5,6,7],False,1),'laws_nr':([3,5,6,7],True,1),'control_nr':([3,5,6],True,1),'relig_nr':([3,5,6],True,0),'income_nr':([5,6,7],True,0)}
# use weighted score sandwich; clustered t reference df G-1; classic frequency-weight df sum(w)-p, as in SPSS.
def fit(data,y,log=False,geo='country',categorical=False,weight='weight',adjust=True):
 cc=cov if adjust else [];z=data.dropna(subset=[y,'female',weight]+cc).copy();w=z[weight].to_numpy(); yy=z[y].to_numpy();xs=[np.ones(len(z)),z.female.to_numpy()]
 for c in cc:
  if categorical and c in ['age','edu']:xs.extend(pd.get_dummies(z[c],drop_first=True,dtype=float).to_numpy().T)
  else:xs.append(z[c].to_numpy())
 if geo:xs.extend(pd.get_dummies(z[geo],drop_first=True,dtype=float).to_numpy().T)
 X=np.column_stack(xs); assert np.linalg.matrix_rank(X)==X.shape[1]; n,k=X.shape
 if log:
  model=sm.GLM(yy,X,family=sm.families.Binomial(),freq_weights=w).fit();b=model.params;mu=model.fittedvalues; bread=np.linalg.inv(X.T@((w*mu*(1-mu))[:,None]*X)); classic=bread
 else:
  bread=np.linalg.inv(X.T@(w[:,None]*X));b=bread@(X.T@(w*yy));mu=X@b;classic=bread*(w@((yy-mu)**2))/(w.sum()-k)
 score=X*(w*(yy-mu))[:,None]; infl=score@bread[:,1]; rows=[]
 for mode in ['published','HC2','id','idsex','idregion','district','datekey']:
  if mode=='published':se=np.sqrt(classic[1,1]);df=1e9 if log else w.sum()-k;g=np.nan
  elif mode=='HC2':
   h=np.sum((X@bread)*X,axis=1)*w*(mu*(1-mu) if log else 1);se=np.sqrt(np.sum(infl**2/np.maximum(1-h,1e-8)));df=n-k;g=n
  else:
   s=pd.Series(infl).groupby(z[mode].to_numpy()).sum();g=len(s);df=g-1;se=np.sqrt(np.sum(s*s)*g/(g-1)*(n-1)/(n-k)) if g>1 else np.nan
  p=2*stats.t.sf(abs(b[1]/se),df);t=stats.t.ppf(.975,df)
  rows.append(dict(outcome=y,n=n,weighted_n=w.sum(),beta=b[1],se=se,p=p,lo=b[1]-t*se,hi=b[1]+t*se,variance=mode,clusters=g,logistic=log))
 return pd.DataFrame(rows),z,infl
# ID diagnostics by country: all respondents; gender conflicts without publishing identities.
ids=[];support=[];balance=[]
for c,z in d.groupby('country'):
 v=z.groupby('intno').female.nunique(); ids.append(dict(country=c,n=len(z),unique_ids=len(v),mixed_ids=sum(v>1),records_mixed=z.intno.isin(v[v>1].index).sum(),idsex=z.idsex.nunique(),idregion=z.idregion.nunique(),serial_unique=z.serial.nunique()))
for c,z in base.groupby('country'):
 for dis,g in z.groupby('district'):
  support.append(dict(country=c,district=dis,n=len(g),male_interviewer=sum(g.female==0),female_interviewer=sum(g.female==1),female_fraction=g.female.mean()))
 for v in ['age_year','age','edu','employ','married','weight']:
  g=z.dropna(subset=[v]);a=g[g.female==1][v];b=g[g.female==0][v];balance.append(dict(country=c,variable=v,n=len(g),female_mean=a.mean(),male_mean=b.mean(),smd=(a.mean()-b.mean())/np.sqrt((a.var()+b.var())/2)))
pd.DataFrame(ids).to_csv(out/'identifier_audit.csv',index=False);pd.DataFrame(support).to_csv(out/'geographic_support.csv',index=False);pd.DataFrame(balance).to_csv(out/'balance.csv',index=False)
base['unit']=1.;base['equalcountry']=base.weight/base.groupby('country').weight.transform('sum')*len(base)/base.country.nunique()
res=[];con=[];infs={}
for y,(cs,log,sign) in {**main,**nr}.items():
 z=base[base.q2.isin(cs)];a,zz,inf=fit(z,y,log);a['spec']='published';res.append(a);infs[y]=pd.Series(inf,index=zz.index)
 for spec,geo,cat,wt,ad in [('unweighted','country',False,'unit',True),('categorical','country',True,'weight',True),('district','district',False,'weight',True),('district_categorical','district',True,'weight',True),('equalcountry','country',False,'equalcountry',True),('no_demographics','country',False,'weight',False)]:
  a,_,_=fit(z,y,log,geo,cat,wt,ad);a['spec']=spec;res.append(a)
 # shared support only (at least five each in male sample, pre outcome selection)
 counts=z.groupby(['district','female']).size().unstack(fill_value=0);keep=counts.index[counts.min(axis=1)>=5];a,_,_=fit(z[z.district.isin(keep)],y,log,'district',True);a['spec']='overlap_district';res.append(a)
 if y in main:
  for c in cs:
   a,_,_=fit(z[z.q2==c],y,log,None);a['country']=C[c];a['spec']='country';con.append(a)
   a,_,_=fit(z[z.q2!=c],y,log);a['country']=C[c];a['spec']='omit_country';con.append(a)
   a,_,_=fit(z[z.q2==c],y,log,'district');a['country']=C[c];a['spec']='country_district';con.append(a)
# fix missing category 6 in political-interest nonresponse
z=base[base.q2.isin(nr['politics_nr'][0])];a,_,_=fit(z,'politics_nr_fixed',True);a['spec']='corrected_syntax';res.append(a)
R=pd.concat(res,ignore_index=True);R['holm']=np.nan
for (spec,var),ix in R.groupby(['spec','variance']).groups.items():
 for family in [list(main),list(nr)]:
  jj=[i for i in ix if R.loc[i,'outcome'] in family];
  if jj:R.loc[jj,'holm']=multipletests(R.loc[jj,'p'],method='holm')[1]
R.to_csv(out/'model_sensitivity.csv',index=False);pd.concat(con).to_csv(out/'country_sensitivity.csv',index=False)
# additional religiosity encodings, extensive category diagnostics
z=base[base.q2.isin(main['relig'][0])].copy(); rr=[]
for k in range(2,10):z['attend_ge'+str(k)]=(z.relig9>=k).astype(float).where(z.relig9.notna())
for y in ['relig','relig9']+['attend_ge'+str(k) for k in range(2,10)]:
 for spec,geo in [('country','country'),('district','district')]:
  a,_,_=fit(z,y,False,geo);a['spec']=spec;rr.append(a)
rr=pd.concat(rr,ignore_index=True);rr.to_csv(out/'religiosity_encodings.csv',index=False)
# weighted nonresponse worst case within country by group; aggregate fixed country weights = eligible sample weights.
bounds=[]
for c,g in z.groupby('country'):
 recs={'country':c,'n':len(g)}
 for t,j in [(0,'male'),(1,'female')]:
  s=g[g.female==t];w=s.weight;y=s.relig;obs=y.notna();a=w[obs]@y[obs];mis=w[~obs].sum();rec={'n_'+j:len(s),'missing_'+j:int((~obs).sum()),'weighted_missing_'+j:mis/w.sum(),'mean_'+j:a/w[obs].sum(),'low_'+j:(a+mis)/w.sum(),'high_'+j:(a+3*mis)/w.sum()};recs.update(rec)
 recs['lower']=recs['low_female']-recs['high_male'];recs['upper']=recs['high_female']-recs['low_male'];recs['weight_total']=g.weight.sum();bounds.append(recs)
B=pd.DataFrame(bounds);B.to_csv(out/'religiosity_missing_bounds.csv',index=False)
# Joint signed normalized outcome contrasts, clustered influence covariance, outcome ranges (logistic outcome use LPM for comparability).
joints=[]
for spec,geo in [('country','country'),('district','district')]:
 for fam,ys in [('political',list(main)[:5]),('status',list(main)[5:]),('all',list(main))]:
  BB=[];II=[]
  for y in ys:
   cs,log,sign=main[y];s=base[base.q2.isin(cs)];a,g,inf=fit(s,y,False,geo);scale=np.sqrt(np.average((g[y]-np.average(g[y],weights=g.weight))**2,weights=g.weight));BB.append(a.beta.iloc[0]*sign/scale);II.append(pd.Series(inf*sign/scale,index=g.index))
  I=pd.concat(II,axis=1).fillna(0);b=np.array(BB);avg=b.mean()
  for v in ['id','idsex','district']:
   G=I.groupby(base.loc[I.index,v]).sum();V=G.to_numpy().T@G.to_numpy()*len(G)/(len(G)-1);se=np.sqrt(V.sum())/len(ys);p=2*stats.t.sf(abs(avg/se),len(G)-1);joints.append(dict(spec=spec,family=fam,variance=v,mean_standardized=avg,se=se,p=p,clusters=len(G)))
pd.DataFrame(joints).to_csv(out/'joint_signed.csv',index=False)
print(R[(R.spec=='published') & R.variance.isin(['published','id','idsex','district'])][['outcome','variance','n','weighted_n','beta','se','p','holm']].to_string(index=False));print('RELIG',R[(R.outcome=='relig') & R.variance.isin(['published','idsex'])][['spec','variance','n','beta','se','p']].to_string(index=False));print(B.to_string(index=False));print(pd.DataFrame(joints).to_string(index=False))
# Assignment model: weighted logistic regression with country/district indicators;
# compare incremental fit descriptively and examine bounded propensity estimates.
from sklearn.metrics import roc_auc_score
assignment=[]; prop_rows=[];bal=[];overlapres=[]
a0=base.dropna(subset=cov).copy()
def design(z,geo,cat=False):
 return pd.concat([pd.Series(1.,index=z.index,name='const'),z[['employ','married']],(pd.get_dummies(z[['age','edu']].astype(str),drop_first=True,dtype=float) if cat else z[['age','edu']]),pd.get_dummies(z[geo],drop_first=True,dtype=float)],axis=1).astype(float)
for geo in ['country','district']:
 z=a0.copy(); X=design(z,geo,True);mod=sm.GLM(z.female,X,family=sm.families.Binomial(),freq_weights=z.weight).fit();pr=np.asarray(mod.predict());z['prop']=pr;z['ow']=z.weight*np.where(z.female==1,1-pr,pr)
 assignment.append(dict(geo=geo,n=len(z),weighted_n=z.weight.sum(),auc=roc_auc_score(z.female,pr,sample_weight=z.weight),p_lt_05=np.mean(pr<.05),p_gt_95=np.mean(pr>.95),p_lt_10=np.mean(pr<.10),p_gt_90=np.mean(pr>.90),loglik=mod.llf))
 for y,(cs,log,sign) in main.items():
  g=z[z.q2.isin(cs)].copy();a,_,_=fit(g,y,log,geo,True,'ow');a['spec']='overlap_weight_'+geo;overlapres.append(a)
 for c,g in z.groupby('country'):
  prop_rows.append(dict(geo=geo,country=c,n=len(g),min=g.prop.min(),q05=g.prop.quantile(.05),median=g.prop.median(),q95=g.prop.quantile(.95),max=g.prop.max()))
 # weighted SMD on the entire model-complete male sample, not the outcome-specific samples
 for var in ['age_year','age','edu','employ','married']:
  g=z.dropna(subset=[var]);s=[]
  for wname in ['weight','ow']:
   ms=[];vs=[]
   for t in [0,1]:
    zz=g[g.female==t];mu=np.average(zz[var],weights=zz[wname]);ms.append(mu);vs.append(np.average((zz[var]-mu)**2,weights=zz[wname]))
   s.append((ms[1]-ms[0])/np.sqrt(np.mean(vs)))
  bal.append(dict(geo=geo,variable=var,smd_before=s[0],smd_after=s[1]))
pd.DataFrame(assignment).to_csv(out/'assignment_models.csv',index=False);pd.DataFrame(prop_rows).to_csv(out/'propensity_support.csv',index=False);pd.DataFrame(bal).to_csv(out/'overlap_balance.csv',index=False);pd.concat(overlapres).to_csv(out/'overlap_weight_models.csv',index=False)
# Table 2 replication, using the original ordinal age and education coding.
t2=[]
for sample,z in [('men',a0),('all',d[d.q2.ne(4)].dropna(subset=cov))]:
 X=design(z,'country',False)
 if sample=='all':X['respondent_female']=1-z.man.astype(int)
 mod=sm.GLM(z.female,X,family=sm.families.Binomial(),freq_weights=z.weight).fit();null=sm.GLM(z.female,np.ones((len(z),1)),family=sm.families.Binomial(),freq_weights=z.weight).fit();r2=(1-np.exp(2*(null.llf-mod.llf)/z.weight.sum()))/(1-np.exp(2*null.llf/z.weight.sum()))
 for v in cov+(['respondent_female'] if sample=='all' else []):t2.append(dict(sample=sample,variable=v,beta=mod.params[v],se=mod.bse[v],p=mod.pvalues[v],weighted_n=z.weight.sum(),n=len(z),nagelkerke=r2))
pd.DataFrame(t2).to_csv(out/'table2_replication.csv',index=False)
# Country-specific heterogeneity test (diagonal covariance between disjoint countries; asymptotic Wald).
H=[];CC=pd.concat(con)
for (y,variance),g in CC.query("spec=='country'").groupby(['outcome','variance']):
 if len(g)<2 or g.se.isna().any():continue
 w=1/g.se**2;mu=np.average(g.beta,weights=w);Q=np.sum(w*(g.beta-mu)**2);H.append(dict(outcome=y,variance=variance,countries=len(g),Q=Q,df=len(g)-1,p=stats.chi2.sf(Q,len(g)-1),iv_mean=mu))
pd.DataFrame(H).to_csv(out/'heterogeneity.csv',index=False)
# common-country complete-case joint content contrast, all eight outcomes.
# common sample is conditional on responding to every item/index; not the same target as available-case analyses.
jj=[]
for cs in [[2,5,6],[2,5]]:
 z=base[base.q2.isin(cs)].dropna(subset=list(main)+cov).copy()
 for geo in ['country','district']:
  BB=[];II=[]
  for y in main:
   a,g,inf=fit(z,y,False,geo);scale=np.sqrt(np.average((g[y]-np.average(g[y],weights=g.weight))**2,weights=g.weight));BB.append(a.beta.iloc[0]/scale);II.append(pd.Series(inf/scale,index=g.index))
  I=pd.concat(II,axis=1);b=np.array(BB)
  for fam,weights in [('political',[-.2]*5+[0]*3),('status',[0]*5+[1/3]*3),('content_contrast',[-.2]*5+[1/3]*3)]:
   w=np.array(weights);est=b@w
   for v in ['id','idsex','district']:
    G=I.groupby(z.loc[I.index,v]).sum();se=np.sqrt(np.sum((G.to_numpy()@w)**2)*len(G)/(len(G)-1));jj.append(dict(countries=';'.join(C[c] for c in cs),n=len(z),geo=geo,family=fam,variance=v,beta=est,se=se,p=2*stats.t.sf(abs(est/se),len(G)-1)))
pd.DataFrame(jj).to_csv(out/'common_sample_content_contrast.csv',index=False)
# coding and output reconciliation
pub5=[(-.14,.04,.000,1622),(-.14,.06,.013,1524),(-.12,.06,.064,1509),(-.16,.06,.009,1545),(.10,.14,.464,1107),(.14,.05,.005,1105),(.12,.04,.002,1512),(.15,.04,.000,1605)]
pub6=[(-.78,.43,.067,908),(.03,.04,.419,1151),(.08,.04,.026,1151),(-.06,.22,.793,1151),(.80,.27,.003,703),(0,.24,.995,703),(.45,.48,.345,1024)]
a=R.query("spec=='published' and variance=='published'").set_index('outcome');cross=[]
for y,pub in zip(list(main)+list(nr),pub5+pub6):
 q=a.loc[y];cross.append(dict(outcome=y,published_beta=pub[0],reproduced_beta=q.beta,published_se=pub[1],reproduced_se=q.se,published_p=pub[2],reproduced_p=q.p,published_N=pub[3],weighted_n=q.weighted_n,actual_rows=q.n))
pd.DataFrame(cross).to_csv(out/'tables5_6_reconciliation.csv',index=False)
