"""Render the current Markdown manuscript and supplement; requires Pandoc, WeasyPrint, BeautifulSoup and Matplotlib."""
from pathlib import Path
from html import escape
import subprocess, re, argparse
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup, NavigableString
from weasyprint import HTML
R=Path(__file__).resolve().parent
P=argparse.ArgumentParser(); P.add_argument('--author',default='Shannon L. Walsh'); P.add_argument('--orcid',default='https://orcid.org/0009-0009-7755-0223'); P.add_argument('--affiliation',default=''); P.add_argument('--repository',default='https://github.com/ShannonLWalsh/imagined-cross-gender-contact'); P.add_argument('--out',type=Path,default=R/'preprint'); P.add_argument('--reuse-figures',action='store_true',help='Use distributed figure PNGs without regenerating them'); args=P.parse_args(); out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
F=R/'figures';F.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelsize':10,'xtick.labelsize':9,'ytick.labelsize':10,'savefig.dpi':240})
if not args.reuse_figures:
    # Principal documented-only results, preserving the fixed-site-weight estimator.
    z=pd.read_csv(R/'revision/specification_curve.csv'); z=z[(z.family=='shared_documented')&(z.label=='O0R0_domain')].set_index('site').loc[['Kuwait','Saudi','Pooled']]
    fig,ax=plt.subplots(figsize=(6.3,2.55));ax.errorbar(z.difference,[2,1,0],xerr=[z.difference-z.ci_low,z.ci_high-z.difference],fmt='o',color='#26394e',capsize=3,markersize=5,lw=1.4);ax.axvline(0,color='.55',lw=.8,ls='--');ax.set_yticks([2,1,0],['Kuwait (n = 165)','Saudi Arabia (n = 173)','Pooled (n = 338)']);ax.set_xlim(-.18,.75);ax.set_ylim(-.45,2.45);ax.set_xlabel('Female − male condition (score points)');ax.grid(axis='x',alpha=.14);fig.tight_layout();fig.savefig(F/'documented_composite_effects.png',bbox_inches='tight');plt.close(fig)
    d=pd.read_csv(R/'phase8_jones/table2_refit.csv');fig,ax=plt.subplots(figsize=(6.3,2.7));
    for j,(exp,mark,col,label) in enumerate([(False,'o','#26394e','Published items'),(True,'s','#638177','Conditional expansion')]):
        z=d[(d.expanded==exp)&(d.weight=='equal_domain')].set_index('site').loc[['Kuwait','Saudi','Pooled']]; y=[2+.11-0.22*j,1+.11-0.22*j,0+.11-0.22*j]
        ax.errorbar(z.b,y,xerr=[z.b-z.lo,z.hi-z.b],fmt=mark,color=col,capsize=3,markersize=5,label=label,lw=1.3)
    ax.axvline(0,color='.55',lw=.8,ls='--');ax.set_yticks([2,1,0],['Kuwait (n = 162)','Saudi Arabia (n = 173)','Pooled (n = 335)']);ax.set_xlim(-.18,.75);ax.set_ylim(-.45,2.45);ax.set_xlabel('Female − male condition (score points)');ax.legend(loc='upper center',bbox_to_anchor=(.5,1.20),ncol=2,frameon=False,fontsize=9);ax.grid(axis='x',alpha=.14);fig.tight_layout();fig.savefig(F/'composite_effects.png',bbox_inches='tight');plt.close(fig)
    d=pd.read_csv(R/'phase5_jones/joint_subgroups.csv');z=d[(d.site=='Pooled')&(d.family=='expanded')].sort_values('relig');fig,ax=plt.subplots(figsize=(6.3,2.55));ax.errorbar(z.effect,[2,1,0],xerr=[z.effect-z.lo,z.hi-z.effect],fmt='o',color='#26394e',capsize=3,markersize=5,lw=1.4);ax.axvline(0,color='.55',lw=.8,ls='--');ax.set_yticks([2,1,0],['Religious (n = 53)','Somewhat religious (n = 215)','Not religious (n = 51)']);ax.set_xlim(-.72,1.15);ax.set_ylim(-.45,2.45);ax.set_xlabel('Female − male condition (score points)');ax.grid(axis='x',alpha=.14);fig.tight_layout();fig.savefig(F/'religiosity_effects.png',bbox_inches='tight');plt.close(fig)
    # Common ordering across the full archived shared-battery universe; display estimates, not significance selection.
    spec=pd.read_csv(R/'revision/specification_curve.csv'); spec['key']=spec.family+'|'+spec.label
    order=spec[spec.site=='Pooled'].sort_values('difference',ascending=False).key.tolist()
    def spec_label(k):
        family,label=k.split('|'); o=int(label[1]);r=int(label[3]);weight=label.split('_')[1]
        return ('D' if family=='shared_documented' else 'M')+' · '+('O + R' if o and r else 'O' if o else 'R' if r else 'Neither')+' · '+weight
    fig,axes=plt.subplots(1,3,figsize=(7.1,4.35),sharey=True,sharex=True,gridspec_kw={'wspace':.09});
    for ax,site in zip(axes,['Kuwait','Saudi','Pooled']):
        z=spec[spec.site==site].set_index('key').loc[order]
        for i,(k,row) in enumerate(z.iterrows()):
            primary=k=='shared_documented|O0R0_domain'; ax.errorbar(row.difference,i,xerr=[[row.difference-row.ci_low],[row.ci_high-row.difference]],fmt='s' if primary else 'o',color='#26394e' if primary else '#638177',markersize=5 if primary else 3.5,capsize=2,lw=1.1)
        ax.axvline(0,color='.55',lw=.8,ls='--');ax.set_title('Saudi Arabia' if site=='Saudi' else site,fontsize=10);ax.set_xlim(-.19,.74);ax.set_xticks([0,.3,.6]);ax.grid(axis='x',alpha=.14);ax.set_yticks(range(len(order)),[spec_label(k) for k in order]);ax.tick_params(axis='y',length=0);ax.tick_params(axis='x',labelsize=9)
    axes[0].invert_yaxis();fig.supxlabel('Female − male condition (score points)',fontsize=10,y=.03);fig.subplots_adjust(left=.30,right=.98,bottom=.12,top=.9);fig.savefig(F/'specification_curve.png',bbox_inches='tight');plt.close(fig)
CSS=''' .equation{font-family:DejaVu Serif,serif;font-size:10.4pt;line-height:1.55;text-align:center;margin:5pt 0 7pt;break-inside:avoid} .equation sub,.equation sup{font-size:72%;line-height:0} @page {size:A4; margin:21mm 23mm 21mm; @top-left{content:"RESEARCH PREPRINT"; font:8pt "Liberation Sans"; color:#5b626a} @top-right{content:string(shorttitle);font:8pt "Liberation Sans";color:#5b626a} @bottom-center{content:counter(page);font:9pt "Liberation Serif";color:#444} @footnote {border-top:.5pt solid #999;padding-top:5pt}} @page:first { @top-left{content:none} @top-right{content:none} } body{font-family:"Liberation Serif",serif;font-size:11.2pt;line-height:1.40;color:#161616;hyphens:auto} h1{font-size:21pt;line-height:1.15;margin:0 0 11pt; font-weight:bold; text-align:left;letter-spacing:-.25pt} h2{font-size:14pt;line-height:1.2;margin:16pt 0 6pt;break-after:avoid; color:#1e2833} h3{font-size:12pt;line-height:1.2;margin:12pt 0 4pt;break-after:avoid;color:#1e2833} p{margin:0 0 7pt;widows:3;orphans:3} a{color:#193d66;text-decoration:none} .kicker{font:8.5pt "Liberation Sans";text-transform:uppercase;letter-spacing:1.1pt;color:#53616c;margin-bottom:12pt;string-set:shorttitle "Imagined contact with a woman versus a man"} .byline{font-size:11pt;margin-bottom:8pt} .date{font:9pt "Liberation Sans";color:#62666b;margin:4pt 0 16pt} .abstract{font-size:10.7pt;line-height:1.38;border-top:.7pt solid #9a9fa5;border-bottom:.7pt solid #9a9fa5;padding:8pt 0;margin:12pt 0 10pt} .abstract h2{font-size:12pt;margin:0 0 5pt} .abstract p:last-child{margin-bottom:0} .keywords{font-size:10pt} table{width:100%;border-collapse:collapse;font-size:9.1pt;line-height:1.25;margin:7pt 0 4pt;table-layout:auto} th{background:#edf0f2;font-weight:bold;border-top:1pt solid #46515b;border-bottom:.6pt solid #87909a;vertical-align:bottom} td,th{padding:4pt 5pt;overflow-wrap:anywhere;hyphens:none} td{border-bottom:.35pt solid #d5d9dc;vertical-align:top} tr{break-inside:avoid} thead{display:table-header-group} tr:last-child td{border-bottom:.8pt solid #46515b} .caption{font-size:9.5pt;line-height:1.28;margin:3pt 0 9pt;break-before:avoid} figure{margin:9pt 0 6pt;break-inside:avoid} img{max-width:100%;height:auto;display:block;margin:0 auto} figcaption{display:none} .figuregroup{break-inside:avoid;margin:7pt 0} .ref{margin:0 0 4pt 15pt;text-indent:-15pt;font-size:10pt;line-height:1.3;overflow-wrap:anywhere} .ref a{overflow-wrap:anywhere} code{font:8.5pt "DejaVu Sans Mono";overflow-wrap:anywhere} .files{font:8.8pt "Liberation Sans";color:#50565c;line-height:1.35;overflow-wrap:anywhere} .footnote{float:footnote;font-size:8.7pt;line-height:1.25;footnote-display:block;footnote-policy:auto} .footnote::footnote-call{content:none} .footnote::footnote-marker{content:none} .fnref{font-size:9pt;vertical-align:super;line-height:1;font-weight:bold} .footnote a{color:#193d66} .supp h2{margin-top:16pt} .supp h1{font-size:21pt} .supp table{font-size:9pt} .supp .kicker{string-set:shorttitle "Statistical supplement"} .supp .caption{break-after:avoid;break-before:auto} .supp p{line-height:1.35} .tablegroup{break-inside:avoid} .caption strong{font-weight:bold}'''
# Explicit author-year labels; do not alter author-year wording, only link it to bibliography.
patterns=[('Jones and Mitchell','2025'),('Jones & Mitchell','2025'),('Jones','2024'),('Battaglini et al.','2023'),('Benstead','2014'),('Bush and Prather','2021'),('Dahl et al.','2021'),('Finseraas et al.','2016'),('Gelman and Carlin','2014'),('Glick & Fiske','1996'),('Hao et al.','2022'),('Holm','1979'),('Iredale et al.','2008'),('Mikołajczak et al.','2025'),('Miles and Crisp','2014'),('Montgomery, Nyhan, & Torres','2018'),('Paluck, Green and Green','2019'),('Sijtsma','2009'),('Stefkovics','2026'),('Sundström and Stockemer','2022'),('Van Vugt and Iredale','2013')]
key=lambda x,y: re.sub(r'[^a-z0-9]+','-',x.lower()).strip('-')+'-'+y
for stem in ['manuscript','statistical_supplement']:
    source=(R/(stem+'.md')).read_text(); main=stem=='manuscript'
    source=re.sub(r'^\*\*Shannon L\. Walsh\*\* · \[ORCID: 0009-0009-7755-0223\]\(https://orcid\.org/0009-0009-7755-0223\)\n\n', '', source, count=1, flags=re.M)
    if args.repository:
        source=source.replace('The materials are prepared for public deposit; a permanent repository link is not yet available.','The analytical materials are available at [the public reproducibility repository]('+args.repository+').').replace('The new analytical repository will be linked in the deposited version.','Public analytical repository: ['+args.repository+']('+args.repository+').')
    raw=subprocess.check_output(['pandoc','-f','markdown+autolink_bare_uris','-t','html5'],input=source.encode()).decode(); soup=BeautifulSoup(raw,'html.parser')
    h=soup.find('h1'); title=h.get_text() if main else 'Statistical supplement: '+soup.find('h2').get_text(); kicker=soup.new_tag('div',attrs={'class':'kicker'});kicker.string='Research preprint' if main else 'Supplementary materials';h.insert_before(kicker)
    date=soup.new_tag('div',attrs={'class':'date'});date.string='4 December 2026  ·  Revised preprint (not human peer reviewed)';h.insert_after(date)
    if args.author:
        by=soup.new_tag('div',attrs={'class':'byline'});by.string=args.author+('  ·  '+args.affiliation if args.affiliation else '');h.insert_after(by)
        if args.orcid:
            by.append(NavigableString('  ·  ORCID: ')); link=soup.new_tag('a',href=args.orcid);link.string=args.orcid.rstrip('/').split('/')[-1];by.append(link)
    if main:
        a=soup.find('h2',string='Abstract'); abstract=soup.new_tag('div',attrs={'class':'abstract'});a.insert_before(abstract);p=a.find_next_sibling('p');abstract.append(a.extract());abstract.append(p.extract()); nxt=abstract.find_next_sibling('p');nxt['class']='keywords'
        refhead=soup.find('h2',string='References');ul=refhead.find_next_sibling('ul'); refs={}
        for li in list(ul.find_all('li',recursive=False)):
            txt=li.get_text();name=txt.split(',')[0];year=re.search(r'\((\d{4})\)',txt).group(1); k=key(name,year);p=soup.new_tag('p',attrs={'class':'ref','id':k});
            for ch in list(li.contents):p.append(ch.extract())
            ul.insert_before(p);refs[k]=p
        ul.decompose()
        for el in list(soup.find_all(string=True)):
            if el.parent.name in ['a','code','h1','h2','h3'] or el.find_parent(class_='ref'):continue
            v=str(el);matches=[]
            for name,year in patterns:
                # citations with parentheses or comma, optionally page locators inside parentheses
                pat=re.escape(name).replace(r'\ ',r'\s+')+r'(?:\s+\('+year+r'(?:,\s+[^)]*)?\)|,\s+'+year+r')'
                for m in re.finditer(pat,v):
                    first=name.split(' ')[0] if not name.startswith('Van Vugt') else 'Van Vugt'; k=key(first,year)
                    if k in refs:matches.append((m.start(),m.end(),k))
            if not matches:continue
            end=0
            for a,b,k in sorted(matches):
                if a<end:continue
                if a>end:el.insert_before(NavigableString(v[end:a]))
                link=soup.new_tag('a',href='#'+k);link.string=v[a:b];el.insert_before(link);end=b
            el.insert_before(NavigableString(v[end:]));el.extract()
        # Move Pandoc-generated endnotes to page footnotes, preserving explicit reference/backlink targets.
        for ref in list(soup.select('a.footnote-ref')):
            dest=ref['href'][1:];li=soup.find(id=dest);num=ref.get_text();rid=ref['id'];ref['class']='fnref';ref.clear();ref.string=num
            span=soup.new_tag('span',attrs={'class':'footnote','id':dest});back=soup.new_tag('a',href='#'+rid);back.string=num+'. ';span.append(back)
            for p in list(li.find_all('p')):
                for backref in list(p.select('a.footnote-back')):backref.decompose()
                for child in list(p.contents):span.append(child.extract())
            span.name='div';span['class']='page-note';span['style']='position:running(note'+num+')';soup.insert(0,span)
        for sec in soup.select('section.footnotes'):sec.decompose()
    else:
        for p in soup.find_all('p'):
            if p.get_text().startswith('Complete output and methods:') or p.get_text().startswith('Full-precision descriptive statistics'):
                p['class']='files'
        # A detached PDF cannot open repository-relative paths; display them as exact filenames until public URL is supplied.
        for a in list(soup.find_all('a',href=True)):
            href=a['href'];
            if not href.startswith(('http://','https://','#','mailto:')):
                if args.repository and 'github.com/' in args.repository:a['href']=args.repository.rstrip('/')+'/blob/main/'+href
                else:a.unwrap()
    for p in soup.find_all('p'):
        if re.match(r'^Table (?:S)?\d+\.|^Figure (?:S)?\d+\.',p.get_text()):p['class']='caption'
    for f in list(soup.find_all('figure')):
        cap=f.find_next_sibling('p');group=soup.new_tag('div',attrs={'class':'figuregroup'});f.insert_before(group);group.append(f.extract());
        if cap and cap.get_text().startswith('Figure '):group.append(cap.extract())
    # Group compact tables with their immediate caption; long supplement tables may flow across pages.
    for table in list(soup.find_all('table')):
        if not main and (table is soup.find('table') or table.find('th').get_text().strip()=='items'):
            for cg in table.find_all('colgroup'):cg.decompose()
            cg=soup.new_tag('colgroup')
            for w in ([15,19,8,15,8,15,20] if table is soup.find('table') else [42,10,12,12,12,12]):
                col=soup.new_tag('col',style=f'width:{w}%');cg.append(col)
            table.insert(0,cg)
        cap=table.find_next_sibling('p');
        if len(table.find_all('tr'))<=11:
            group=soup.new_tag('div',attrs={'class':'tablegroup'});prev=table.find_previous_sibling('p');table.insert_before(group);
            if not main and prev and prev.get_text().startswith('Table S'):group.append(prev.extract())
            group.append(table.extract());
            if cap and cap.get_text().startswith('Table '):group.append(cap.extract())
    keywords=re.search(r'^Keywords:\s*(.+)$', (R/'manuscript.md').read_text(), re.M).group(1).replace(';', ',')
    doc='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="author" content="'+escape(args.author,quote=True)+'"><meta name="keywords" content="'+escape(keywords,quote=True)+'"><title>'+title+'</title><style>'+CSS+'</style></head><body class="'+('main' if main else 'supp')+'">'+str(soup)+'</body></html>'
    if main:
        # Reserve a compact footer on each page so notes never displace their own callouts.
        extra='@page {margin-bottom:34mm; @bottom-center{content:none} @bottom-right{content:counter(page);font:9pt "Liberation Serif";color:#444;vertical-align:bottom;padding-bottom:7mm}} .page-note{font:9pt/1.26 "Liberation Serif";text-align:left;border-top:.5pt solid #999;padding-top:5pt;width:164mm;color:#161616} .page-note a{color:#193d66}'
        def with_css(css):return doc.replace('</style>',css+'</style>',1)
        preview=HTML(string=with_css(extra),base_url=str(R)).render()
        for n in range(1,4):
            pages=[i+1 for i,p in enumerate(preview.pages) if 'fnref'+str(n) in p.anchors]
            assert len(pages)==1, (n,pages)
            extra+=f'@page :nth({pages[0]}) {{ @bottom-center{{content:element(note{n});vertical-align:top;width:164mm;padding-top:3mm}} }}'
        doc=with_css(extra)
    HTML(string=doc,base_url=str(R)).write_pdf(out/(stem+'.pdf'))
    (out/(stem+'.html')).write_text(doc)
