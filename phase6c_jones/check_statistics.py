import csv, math
from pathlib import Path
from scipy import stats
from statsmodels.stats.multitest import multipletests
P=Path(__file__).parent
rows=[]
def f(study,label,stat,df1,df2,printed):
 p=stats.f.sf(stat,df1,df2); rows.append([study,label,'F',stat,df1,df2,printed,p,stat*df1/(stat*df1+df2)])
def t(study,label,stat,df,printed,sides):
 p=sides*stats.t.sf(abs(stat),df); rows.append([study,label,'t',stat,1,df,printed,p,''])
v='Van Vugt & Iredale 2013'
for x in [('Audience',4.54,2,122,'.04'),('Sex',2.83,1,122,'<.10'),('Sex x audience',2.43,2,124,'<.10'),('Male audience simple effect',5.57,2,60,'.01'),('Female audience simple effect',.82,2,62,'.44'),('Male female observer vs male',9.99,1,46,'<.01'),('Male female observer vs none',6.34,1,36,'.02'),('Round audience main',4.28,2,57,'<.05'),('Audience x round',2.21,8,110,'<.10'),('Linear trend',3.14,2,57,'.05'),('Volunteer omnibus',6.07,2,57,'<.001'),('Volunteer female vs male',9.64,1,38,'<.001'),('Volunteer female vs none',3.69,1,38,'<.05')]: f(v,*x)
for x in [('No observer round change',1.91,38,'<.03',1),('Male observer round change',.71,38,'<.48',2),('Female observer round change',1.84,38,'<.02',1)]:t(v,*x)
h='Hao et al. 2022'
for x in [('Experiment 1 contact',11.23,1,156,'<.01'),('Experiment 1 contact x sex',.10,1,156,'>.05'),('PD contact',10.13,1,95,'<.01'),('PD contact x sex',1.98,1,95,'>.05'),('Resource contact x sex',4.97,1,95,'<.05')]: f(h,*x)
i='Iredale et al. 2008'
for x in [('Male omnibus',4.60,2,42,'.01'),('Female omnibus',.03,2,42,'.97'),('Male female vs no audience',5.54,1,28,'.03'),('Male female vs male audience',7.44,1,28,'<.01')]:f(i,*x)
with (P/'reported_statistic_audit.csv').open('w',newline='') as o:
 w=csv.writer(o);w.writerow(['study','contrast','test','statistic','df1','df2','printed_p','recomputed_p','partial_eta_squared_if_F']);w.writerows(rows)
# Hao Table 3; all directions coded more cooperative, including reversed resource extraction
out=[]
for sex,n1,n0,vals in [('men',21,16,[(.49,.17,.30,.18),(33.38,22.55,21.09,12.92),(53.86,21.37,52.11,24)]),('women',32,31,[(.49,.21,.41,.25),(20.89,10.34,22.40,11.06),(57.47,17.48,58.80,15.89)])]:
 for name,(m1,s1,m0,s0) in zip(['prisoner','resource','public_goods'],vals):
  diff=(m1-m0)*(-1 if name=='resource' else 1); se=math.sqrt(s1*s1/n1+s0*s0/n0); df=se**4/((s1*s1/n1)**2/(n1-1)+(s0*s0/n0)**2/(n0-1)); q=stats.t.ppf(.975,df); p=2*stats.t.sf(abs(diff/se),df); d=diff/math.sqrt(((n1-1)*s1*s1+(n0-1)*s0*s0)/(n1+n0-2)); g=d*(1-3/(4*(n1+n0-2)-1)); out.append([sex,name,n1,n0,diff,se,df,diff-q*se,diff+q*se,p,g])
for group in ['men','women']:
 subset=[r for r in out if r[0]==group]; adj=multipletests([r[-2] for r in subset],method='holm')[1];
 for r,a in zip(subset,adj):r.append(a)
with (P/'hao_table3_reconstruction.csv').open('w',newline='') as o:
 w=csv.writer(o);w.writerow(['sex','task','n_contact','n_control','favorable_difference','se','welch_df','lower95','upper95','p','hedges_g','holm_within_sex']);w.writerows(out)
# ESS published rounding and approximate intervals
out=[]
for name,b,se,p in [('Family',.02,.05,.633),('Politics',.05,.04,.245),('Work',.03,.04,.405),('Economy',-.02,.04,.657),('Parliament',.08,.03,.011),('Parental leave',-.02,.04,.595),('Insult',.10,.03,.001),('Payments',.10,.03,.001),('Control',-.01,.02,.830),('Offend',.02,.02,.343),('Exaggerate',.03,.03,.219)]:out.append([name,b,se,p,b-1.96*se,b+1.96*se,b-1.645*se,b+1.645*se])
for r,p in zip(out,multipletests([r[3] for r in out],method='holm')[1]):r.append(p)
with (P/'ess_summary_audit.csv').open('w',newline='') as o:
 w=csv.writer(o);w.writerow(['outcome','b','se','published_p','approx_lower95','approx_upper95','approx_lower90','approx_upper90','holm']);w.writerows(out)
# Male-specific ESS estimates and gender interactions, S8-10; use .001 as upper bound for <.001
p=[.518,.195,.274,.906,.001,.539,.004,.001,.773,.343,.503]; print('ESS male Holm upper bound',multipletests(p,method='holm')[1]); print('ESS interaction Holm',multipletests([.560,.561,.387,.094,.036,.003,.755,.057,.216,.239],method='holm')[1]);
for row in rows: print(row)
print('Hao');print(*(r for r in out),sep='\n')
# Additional forensic checks from final published paper; conditional on equal n=20 per arm.
import numpy as np
out=[]
for label,m1,s1,m5,s5 in [('none',54.40,34.66,33.55,34.46),('male',65.25,33.70,57.10,38.35),('female',68.25,27.35,84.00,28.36)]:
 stat=(m5-m1)/math.sqrt((s1*s1+s5*s5)/20)
 out.append([label,m5-m1,stat,38,2*stats.t.sf(abs(stat),38)])
with (P/'round_change_independent_reconstruction.csv').open('w',newline='') as o:
 w=csv.writer(o);w.writerow(['audience','round5_minus_round1','independent_t_if_n20','df','two_sided_p']);w.writerows(out)
# Equal-cell interaction reconstruction is purely conditional, because exclusion counts conflict with dfs.
m=np.array([[34,28.67,57],[41.33,40,38.67]])
s=np.array([[24.51,28.06,28.83],[31.76,26.86,27.42]])
out=[]
for label in ['relative_audience','absolute_audience_gender']:
 residual=m-m.mean(0)-m.mean(1)[:,None]+m.mean(); F=15*(residual**2).sum()/2/((14*s**2).sum()/84)
 out.append([label,F,2,84,stats.f.sf(F,2,84)])
 m[1,[1,2]]=m[1,[2,1]]
with (P/'iredale_conditional_interaction.csv').open('w',newline='') as o:
 w=csv.writer(o);w.writerow(['coding','F','df1','df2','p_if_15_per_cell']);w.writerows(out)
# ESS S8-S10 focal male coefficients (main effect with male respondent reference)
out=[]
for name,b,se,p in [('Family',.03,.05,.518),('Politics',.05,.04,.195),('Work',.04,.04,.274),('Economy',0,.04,.906),('Parliament',.11,.03,.001),('Parental leave',.02,.04,.539),('Insult',.10,.03,.004),('Payments',.12,.03,.001),('Control',.01,.03,.773),('Offend',.02,.02,.343),('Exaggerate',.02,.03,.503)]:out.append([name,b,se,p,b-1.96*se,b+1.96*se])
for r,p in zip(out,multipletests([r[3] for r in out],method='holm')[1]):r.append(p)
with (P/'ess_male_coefficients.csv').open('w',newline='') as o:
 w=csv.writer(o);w.writerow(['outcome','b','se','published_p_or_upper_bound','approx_lower95','approx_upper95','holm_upper_bound']);w.writerows(out)
