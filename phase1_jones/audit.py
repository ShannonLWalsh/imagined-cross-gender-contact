"""Phase 1: read the supplied numeric compressed SPSS SAV without external SPSS libraries.
Usage: python audit.py /path/to/inputs /path/to/outputs
Supports only the numeric little-endian byte-compressed SAV layout used here.
"""
import struct, pathlib, sys, hashlib, re
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from docx import Document
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
b=(src/'JonesCW_Kuwait_SaudiArabia.sav').read_bytes()
layout,ncol,comp,weight,nrow,bias=struct.unpack_from('<5id',b,64)
assert b[:4]==b'$FL2' and layout==2 and comp==1 and weight==0
p=176; variables=[]; long={}; labels={}; last=[]
while True:
 t,=struct.unpack_from('<i',b,p);p+=4
 if t==2:
  ty,lab,mis,pr,wr,n=struct.unpack_from('<5i8s',b,p);p+=28
  assert ty==0 and mis==0
  l=''
  if lab:
   ln,=struct.unpack_from('<i',b,p);p+=4;l=b[p:p+ln].decode();p+=(ln+3)//4*4
  variables.append((n.decode().strip(),l,pr,wr))
 elif t==3:
  n,=struct.unpack_from('<i',b,p);p+=4;last=[]
  for _ in range(n):
   val,=struct.unpack_from('<d',b,p);ln=b[p+8];last.append((val,b[p+9:p+9+ln].decode()));p+=8+((1+ln+7)//8)*8
 elif t==4:
  n,=struct.unpack_from('<i',b,p);p+=4
  for i in struct.unpack_from('<'+'i'*n,b,p):labels[variables[i-1][0]]=dict(last)
  p+=4*n
 elif t==6:
  n,=struct.unpack_from('<i',b,p);p+=4+80*n
 elif t==7:
  sub,size,n=struct.unpack_from('<3i',b,p);p+=12
  if sub==13:long=dict(x.split('=') for x in b[p:p+size*n].decode().split('\t'))
  p+=size*n
 elif t==999:p+=4;break
 else:raise ValueError(t)
values=[]
while len(values)<nrow*ncol:
 codes=b[p:p+8];p+=8
 for c in codes:
  if c==0:continue
  if c==252:break
  if c==253:
   v,=struct.unpack_from('<d',b,p);p+=8
  elif c==255:v=np.nan
  elif c==254:raise ValueError('unexpected string')
  else:v=c-bias
  values.append(v if v>-1e300 else np.nan)
assert len(values)==nrow*ncol
D=pd.DataFrame(np.array(values).reshape(nrow,ncol),columns=[long.get(v[0],v[0]) for v in variables]);print('shape',D.shape,'header',b[92:112]);print(pd.crosstab(D.sitenumber,D.treatment));print('ID unique',D.ID.nunique())
syntax=(src/'JonesCW_Kuwait_SaudiArabia.sps').read_text(encoding='utf-8-sig')
raw=['o_onecorrect','o_twosides','govben','bribe','speed','exagres','hirefamily','w_improve','w_equalpay','q7a','q7b','q7c','q7d']
rev={'o_r_onecorrect':'o_onecorrect','govben_r':'govben','bribe_r':'bribe','speed_r':'speed','exagres_r':'exagres','hirefamily_r':'hirefamily','q7b_r':'q7b'}
idx={'openmind_bd':['o_twosides','o_r_onecorrect'],'women_ie':['w_improve','w_equalpay'],'just_abceg_r':['govben_r','bribe_r','speed_r','exagres_r','hirefamily_r'],'just_bc_r':['bribe_r','speed_r'],'tolerance_q7':['q7a','q7b_r','q7c','q7d'],'warm_truthful':['warm','truthful'],'decisive_powerful':['decisive','powerful']}
other=['litter_r','o_r_wrong']; stereotype=['warm','decisive','truthful','powerful']; demo=['age','relig','income','gender']; admin=['ID','ID_SA','sitenumber','treatment','filter_$','treat_relig']
rows=[]
for short,l,pr,wr in variables:
 v=long.get(short,short);s=D[v];u=s.dropna().unique();kind='raw documented outcome' if v in raw else 'reverse score' if v in rev else 'derived index' if v in idx else 'unmapped scored variable' if v in other else 'stereotype item' if v in stereotype else 'demographic' if v in demo else 'administrative/derived'
 r={'variable':v,'label':l,'value_labels':str(labels.get(short,{})),'classification':kind,'mentioned_in_syntax':bool(re.search(r'(?<![\w$])'+re.escape(v)+r'(?![\w$])',syntax,re.I)),'n_valid':s.count(),'n_unique':len(u),'min':s.min(),'max':s.max(),'mean':s.mean(),'n_noninteger':int(((s.dropna()%1)!=0).sum()),'print_format_code':pr,'write_format_code':wr}
 for site in [1,2]:
  for t in [1,2]:r[f'n_site{site}_arm{t}']=D.loc[(D.sitenumber==site)&(D.treatment==t),v].count()
 rows.append(r)
I=pd.DataFrame(rows);I.to_csv(out/'variable_inventory.csv',index=False);print(I[['variable','classification','n_valid','n_unique','min','max','n_site1_arm1','n_site1_arm2','n_site2_arm1','n_site2_arm2']].to_string(index=False))
checks=[]
for v,base in rev.items():
 expected=(8-D[base]).where(D[base].isin(range(1,8)));actual=D[v];bad=~np.isclose(expected,actual,equal_nan=True);checks.append((v,base,int(bad.sum()),int(expected.count())))
for v,items in idx.items():
 expected=D[items].mean(axis=1);bad=~np.isclose(expected,D[v],equal_nan=True);checks.append((v,' + '.join(items),int(bad.sum()),int(expected.count())))
for v,expected in [('treat_relig',D.treatment*D.relig),('filter_$',(D.sitenumber==2).astype(float))]:checks.append((v,'derived',int((~np.isclose(expected,D[v],equal_nan=True)).sum()),int(expected.count())))
C=pd.DataFrame(checks,columns=['variable','recipe','mismatches','n_expected']);C.to_csv(out/'scoring_checks.csv',index=False);print(C.to_string(index=False))
# Test all observed outcomes, including the unmapped columns, in each site and pooled.
def contrast(df,y):
 a=df.loc[df.treatment==1,y].dropna();c=df.loc[df.treatment==2,y].dropna();n,m=len(a),len(c)
 if min(n,m)<2:return {}
 diff=a.mean()-c.mean();sd=np.sqrt(((n-1)*a.var()+(m-1)*c.var())/(n+m-2));se=sd*np.sqrt(1/n+1/m);crit=stats.t.ppf(.975,n+m-2)
 return dict(n_female=n,n_male=m,mean_female=a.mean(),mean_male=c.mean(),difference=diff,d=diff/sd if sd else np.nan,ci_low=diff-crit*se,ci_high=diff+crit*se,p=stats.ttest_ind(a,c,equal_var=True).pvalue)
results=[]
D['open_plus']=D[idx['openmind_bd']+['o_r_wrong']].mean(axis=1);D['rule_plus']=D[idx['just_abceg_r']+['litter_r']].mean(axis=1)
for site in [1,2,0]:
 df=D if site==0 else D[D.sitenumber==site]
 for y in list(idx)[:5]+other+['open_plus','rule_plus']+raw:
  x=contrast(df,y)
  if x:results.append(dict(site=site,variable=y,**x))
R=pd.DataFrame(results);R.to_csv(out/'contrasts.csv',index=False);print(R[R.variable.isin(other+['open_plus','rule_plus'])].to_string(index=False))
print('duplicates full',D.duplicated().sum());print('id_SA cross',D.groupby('sitenumber').ID_SA.agg(['count','nunique','min','max']));print('gender',pd.crosstab(D.sitenumber,D.gender,dropna=False));print('id per site',D.groupby('sitenumber').ID.agg(['count','nunique','min','max']))
for v in other:
 print(v,'frequencies',pd.crosstab(D[v],D.sitenumber,dropna=False));print('corr',D[[v]+raw+list(rev)].corr()[v].sort_values(ascending=False).to_string())
# Source inventory with byte-level hashes (not remote authenticity verification)
manifest=[]
for f in sorted(src.iterdir()):
 if f.is_file() and f.suffix.lower() in ['.sav','.sps','.docx','.pdf','.md']:
  manifest.append({'filename':f.name,'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'md5':hashlib.md5(f.read_bytes()).hexdigest()})
pd.DataFrame(manifest).to_csv(out/'source_manifest.csv',index=False)
# Cross-check archived SPSS output against independently calculated cell statistics
outdoc=Document(src/'JonesCW_SPSS_Output.docx')
comp_rows=[]
for site,group_table,test_table in [(1,0,1),(2,3,4),(0,6,7)]:
 df=D if site==0 else D[D.sitenumber==site]
 published=['openmind_bd','women_ie','just_abceg_r','just_bc_r']+(['tolerance_q7'] if site==2 else [])
 gt=outdoc.tables[group_table];tt=outdoc.tables[test_table]
 for j,y in enumerate(published):
  for i,t in enumerate([1,2]):
   cells=[c.text.strip() for c in gt.rows[2+2*j+i].cells];a=df.loc[df.treatment==t,y].dropna();
   for name,printed,calc,tol in [('n',cells[2],len(a),0),('mean',cells[3],a.mean(),.00005),('sd',cells[4],a.std(),.000005),('se',cells[5],a.sem(),.000005)]:
    comp_rows.append(dict(site=site,variable=y,arm=t,statistic=name,reported=printed,reconstructed=calc,match=abs(float(printed)-calc)<=tol+1e-10))
  cells=[c.text.strip() for c in tt.rows[4+2*j].cells];c=contrast(df,y);a=df.loc[df.treatment==1,y].dropna();m=df.loc[df.treatment==2,y].dropna();tval=stats.ttest_ind(a,m,equal_var=True).statistic
  for name,printed,calc,tol in [('t',cells[4],tval,.0005),('df',cells[5],len(a)+len(m)-2,0),('p',cells[7],c['p'],.0005),('difference',cells[8],c['difference'],.000005),('ci_low',cells[10],c['ci_low'],.000005),('ci_high',cells[11],c['ci_high'],.000005)]:
   match=calc<float(printed.replace('<','').strip()) if printed.startswith('<') else abs(float(printed)-calc)<=tol+1e-10
   comp_rows.append(dict(site=site,variable=y,arm='contrast',statistic=name,reported=printed,reconstructed=calc,match=match))
P=pd.DataFrame(comp_rows);P.to_csv(out/'spss_output_crosscheck.csv',index=False);print('SPSS numeric crosscheck',P.match.value_counts());print(P[~P.match])
# Fixed-sample diagnostics for adding unmapped items
sr=[]
for site in [1,2,0]:
 df=D if site==0 else D[D.sitenumber==site]
 for base,extra in [('openmind_bd','o_r_wrong'),('just_abceg_r','litter_r')]:
  items=idx[base];x=df.dropna(subset=items+[extra]).copy();a=x[items];b=x[items+[extra]]
  def alpha(z):k=z.shape[1];return k/(k-1)*(1-z.var().sum()/z.sum(axis=1).var())
  for spec,cols in [('published',items),('expanded',items+[extra])]:
   x['score']=x[cols].mean(axis=1);sr.append(dict(site=site,domain=base,specification=spec,alpha=alpha(x[cols]),**contrast(x,'score')))
S=pd.DataFrame(sr);S.to_csv(out/'fixed_sample_sensitivity.csv',index=False);print(S.to_string(index=False))
# Questionnaire item provenance matrix; labels preserved in variable_inventory.csv.
question_rows=[]
for domain,items in [('Openness',['o_onecorrect','o_twosides']),('Rule-following',['govben','bribe','speed','exagres','hirefamily']),('Egalitarianism',['w_improve','w_equalpay']),('Tolerance',['q7a','q7b','q7c','q7d'])]:
 for v in items:
  question_rows.append(dict(domain=domain,stored_variable=v,scored_variable=next((k for k,b in rev.items() if b==v),v),status='documented; Appendix B',scale='1-7',site='Saudi only' if domain=='Tolerance' else 'both',reason='published index',wording=I.set_index('variable').loc[v,'label']))
for v,domain in [('o_r_wrong','Openness (candidate)'),('litter_r','Rule-following (candidate)')]:question_rows.append(dict(domain=domain,stored_variable=v,scored_variable=v,status='unmapped; exact wording and coding not confirmed',scale='observed 1-7',site='both',reason='not included in published indices; reason unknown',wording='unknown'))
for v in stereotype:question_rows.append(dict(domain='Stereotypes',stored_variable=v,scored_variable=v,status='documented; Appendix G5',scale='1-10',site='Saudi only',reason='mechanism description; not primary outcome',wording=v))
for v in demo:question_rows.append(dict(domain='Demographics',stored_variable=v,scored_variable=v,status='documented; Appendix G5',scale='see Appendix G5',site='both except gender stored only Kuwait',reason='demographics',wording=v))
question_rows.append(dict(domain='Demographics',stored_variable='',scored_variable='',status='documented question; not archived',scale='open response',site='not known',reason='citizenship unavailable',wording='country of citizenship'))
pd.DataFrame(question_rows).to_csv(out/'questionnaire_crosswalk.csv',index=False)
# Additional vignette-response inventory (reported in manuscript/Appendix G but not stored)
for v,wording in [('suspect_choice','Initial suspect choice'),('suspect_reason','Reason for suspect choice and reasoning questions'),('expected_agreement','Expected agreement with named colleague')]:
 question_rows.append(dict(domain='Kuwait scenario task',stored_variable='',scored_variable='',status='described in paper or Appendix G4; not identifiable in archive',scale='not documented',site='Kuwait',reason='scenario response, not primary outcome',wording=wording))
pd.DataFrame(question_rows).to_csv(out/'questionnaire_crosswalk.csv',index=False)
# ID and exclusion-accounting checks (does not identify the treatment of excluded records)
ids=[]
for site in [1,2]:
 x=D[D.sitenumber==site];observed=set(x.ID.astype(int));expected=set(range(min(observed),max(observed)+1));ids.append(dict(site=site,n_retained=len(x),id_min=min(observed),id_max=max(observed),n_unique_id=x.ID.nunique(),gaps=';'.join(map(str,sorted(expected-observed))),n_gaps=len(expected-observed)))
pd.DataFrame(ids).to_csv(out/'id_audit.csv',index=False)
# Inspect actual document drawing effects, not only underlying media colors.
from zipfile import ZipFile
from lxml import etree
appendix=next(src.glob('urn_cambridge*sup001.docx'))
ad=Document(appendix);draw=[];section=''
for j,p in enumerate(ad.paragraphs):
 if 'Study' in p.text and ('Treatment Group' in p.text or 'Control Group' in p.text): section=p.text.strip()
 for blip in p._p.xpath('.//a:blip'):
  rel=blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed');media=str(ad.part.related_parts[rel].partname)
  draw.append(dict(section=section or 'Appendix D',paragraph_index=j,media=media,duotone=bool(blip.xpath('./a:duotone')),extent=str([dict(x.attrib) for x in p._p.xpath('.//wp:extent')])))
pd.DataFrame(draw).to_csv(out/'stimulus_image_audit.csv',index=False)
