"""Reconcile previously computed output tables with the Phase 7 narrative.
Run: python verify_anchors.py /mnt/data ./output
Does not refit underlying models; checks archived CSVs and exports selected rows.
"""
import sys, pathlib, hashlib, zipfile, csv, pandas as pd
root=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
checks=[]; anchors=[]
def extract(phase,file,query,cols,claim):
    p=root/f'phase{phase}_jones'/f'{file}.csv'; a=pd.read_csv(p); z=a.query(query) if query else a
    assert len(z)>0,(phase,file,query)
    for idx,row in z.iterrows():
        for c in cols:
            anchors.append([claim,str(p.relative_to(root)),idx+2,c,row[c]])
    return z
x=extract('1','spss_output_crosscheck','',['match'],'R1');assert len(x)==182 and x.match.all()
x=extract('1','contrasts','variable in ["openmind_bd","women_ie","just_abceg_r","just_bc_r","tolerance_q7"]',['site','variable','difference','p','d','ci_low','ci_high'],'R1')
x=extract('2','multiverse_fixed','site=="Pooled" and family=="candidate_inclusive" and domain=="openness"',['items','n','alpha','difference','d','p'],'R3')
x=extract('2','joint_sensitivity','sample=="fixed_all_11" and domains=="openness;egalitarianism;rule_following" and (openness_candidate==rule_candidate)',['site','openness_candidate','weight','n','difference','ci_low','ci_high','p','d'],'R4')
x=extract('3','adjustments','group in ["published_country","published_all","published_Pooled"]',['group','site','label','difference','p','holm','maxT'],'R2');assert (x.query('group=="published_country"').holm>=.05).all()
extract('3','adjustments','group=="shared_fixed11_all" and side=="two"',['site','label','difference','p','holm'],'R4')
extract('3','omnibus','family=="shared_fixed11" and tag in ["O0R0","O1R1"]',['site','tag','p_direction','p_omnibus'],'R4')
extract('3','replication_conjunction','family=="published"',['label','conjunction_p'],'R2')
extract('3','selection_robustness','family=="selection_expanded"',['site','domain','nspec','all_positive_p_IUT','published_p_search'],'R3')
extract('3','shrinkage','estimand=="equal_site_domain_mean"',['family','prior','posterior_mean','lower','upper'],'R4')
extract('4','diagnostics','site=="Pooled" and label=="balanced_favorable"',['battery','difference','ci_low','ci_high','p','holm'],'R7')
extract('5','joint_demographic_family','moderator=="relig"',['family','site','n','b','lo','hi','p','holm_all'],'R8')
extract('5','joint_moderation','',['family','mean','lo','hi','p_two'],'R8')
extract('5','balanced_recoding_stress','records_reclassified in [0,6,16]',['records_reclassified','interaction','p'],'R9')
extract('5','itemwise_bounds','outcome in ["openness_pub","openness_exp","pub","exp"]',['site','outcome','full_low','full_high'],'R6')
extract('5','stereotype_midpoints','variable in ["warm","truthful","decisive","powerful"]',['variable','n','mean','p'],'R10')
extract('6b','model_sensitivity','outcome=="relig" and spec=="published"',['variance','n','weighted_n','beta','se','p','lo','hi'],'R12')
extract('6b','country_sensitivity','outcome=="relig" and spec=="country" and variance=="idsex"',['country','beta','lo','hi','p'],'R12')
extract('6b','identifier_audit','country!="Saudi Arabia"',['country','unique_ids','mixed_ids'],'R12')
extract('6b','joint_signed','spec=="country" and variance=="idsex"',['family','mean_standardized','p'],'R12')
extract('6c','hao_table3_reconstruction','sex=="men"',['task','favorable_difference','hedges_g','p','holm_within_sex'],'R14')
extract('6c','ess_male_coefficients','outcome in ["Parliament","Insult","Payments"]',['outcome','b','published_p_or_upper_bound','holm_upper_bound'],'R13')
extract('6c','reported_statistic_audit','study=="Van Vugt & Iredale 2013"',['contrast','printed_p','recomputed_p'],'R15')
with (out/'numerical_anchors.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['claim_id','source_csv','csv_line_including_header','column','value']);w.writerows(anchors)
for path in sorted(root.glob('Jones_Phase*.zip')):
 with zipfile.ZipFile(path) as z:
  assert z.testzip() is None
  csvs=[n for n in z.namelist() if n.endswith('.csv')];matched=0; mismatched=[];absent=[]
  phase=path.name.split('Phase_')[1].split('_')[0].lower()
  for n in csvs:
   p=root/f'phase{phase}_jones'/pathlib.Path(n).name
   if not p.exists():absent.append(n)
   elif p.read_bytes()==z.read(n):matched+=1
   else:mismatched.append(n)
  checks.append([path.name,hashlib.sha256(path.read_bytes()).hexdigest(),len(csvs),matched,';'.join(mismatched),';'.join(absent)])
with (out/'archive_integrity.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['archive','sha256','csv_members','byte_identical_to_loose_csv','mismatched','absent']);w.writerows(checks)
print(f'{len(anchors)} anchor cells extracted; {len(checks)} ZIP archives CRC-checked. CSV match {sum(x[3] for x in checks)}/{sum(x[2] for x in checks)}. No model rerun performed.')
