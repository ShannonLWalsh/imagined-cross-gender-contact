"""Combine the current typeset article and supplement without reflowing pages.
Requires PyMuPDF (see requirements-render.txt). All source annotations are
recreated as URI or explicit internal page destinations, including named links.
"""
from pathlib import Path
import argparse, re
import fitz

R = Path(__file__).resolve().parent
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--article', type=Path, default=R/'Jones_final_manuscript.pdf')
p.add_argument('--supplement', type=Path, default=R/'Jones_final_statistical_supplement.pdf')
p.add_argument('--out', type=Path, default=R/'Jones_integrated_publication.pdf')
a = p.parse_args()
assert a.out.resolve() not in [a.article.resolve(), a.supplement.resolve()]
with fitz.open(a.article) as main, fitz.open(a.supplement) as supp, fitz.open() as out:
    n = len(main)
    out.insert_pdf(main, links=False)
    out.insert_pdf(supp, links=False)
    toc = []
    targets = {}
    for doc, off in [(main, 0), (supp, n)]:
        for level, title, page, dest in doc.get_toc(False):
            target = {'kind': fitz.LINK_GOTO, 'page': page-1+off, 'to': dest['to'], 'zoom': 0.0}
            # Keep each document's top-level bookmark and its subordinate sections.
            toc.append([level, title, page+off, target])
            m = re.match(r'(S\d+(?:\.\d+)?)\.', title)
            if off and m:
                targets[m.group(1)] = target
            if not off and title == 'References':
                targets['References'] = target
    assert all(f'S{i}' in targets for i in range(1,12))
    out.set_toc(toc, collapse=2)
    cover = {'kind': fitz.LINK_GOTO,'page':n,'to':fitz.Point(0,0),'zoom':0.0}
    # Keep every URI and resolved internal destination from both source documents.
    source_count = 0
    occupied = {}
    signpost = 0
    for doc, off in [(main,0),(supp,n)]:
        for idx, page in enumerate(doc):
            dst = out[off+idx]
            for link in page.get_links():
                rect = link['from']
                if link['kind'] == fitz.LINK_URI:
                    dest = {'kind':fitz.LINK_URI,'uri':link['uri']}
                    if off==0 and idx==0 and link['uri'].endswith('/Jones_final_statistical_supplement.pdf'):
                        dest = cover.copy(); signpost += 1
                elif link['kind'] in (fitz.LINK_GOTO,fitz.LINK_NAMED) and isinstance(link.get('page'),int) and link['page']>=0:
                    dest = {'kind':fitz.LINK_GOTO,'page':off+link['page'],'to':link.get('to',fitz.Point(0,0)), 'zoom':link.get('zoom',0.0)}
                else:
                    raise ValueError(f'Unsupported source link: {link}')
                dst.insert_link(dict(dest, **{'from':rect})); source_count += 1
                occupied.setdefault(off+idx,[]).append(rect)
    assert signpost == 1, 'Expected one first-page supplement signpost'
    # Link explicit supplementary references. Match complete identifiers (not S1 inside S11).
    # Use line text and character boxes for exact word boundaries, avoiding existing links.
    added = 0
    def add(idx, rect, target):
        global added
        if any((rect & r).get_area()>0.1 for r in occupied.get(idx, [])):
            return
        out[idx].insert_link(dict(target, **{'from':rect})); occupied.setdefault(idx,[]).append(rect); added+=1
    pat = re.compile(r'(?<![A-Za-z0-9])S(?:11(?:\.[1-6])?|10|[1-9])(?!\d|\.\d)')
    # Link explicit figure/table references to their actual captions, rather than section S1.
    special = {}
    for idx,page in enumerate(supp):
        for term in ('Figure S1.','Table S14.'):
            rects = page.search_for(term)
            if rects:
                special[term[:-1]] = {'kind':fitz.LINK_GOTO,'page':n+idx,'to':rects[0].tl,'zoom':0.0}
    assert set(special)=={'Figure S1','Table S14'}
    for idx,page in enumerate(main):
        for block in page.get_text('rawdict')['blocks']:
            for line in block.get('lines',[]):
                chars=[c for span in line['spans'] for c in span['chars']]
                txt=''.join(c['c'] for c in chars)
                for match in re.finditer(r'\b(?:Figure S1|Table S14)\b',txt):
                    rect=fitz.Rect(chars[match.start()]['bbox'])
                    for c in chars[match.start()+1:match.end()]:rect |= fitz.Rect(c['bbox'])
                    add(idx,rect,special[match.group()])
                for match in pat.finditer(txt):
                    # Standalone S labels in the article are supplementary references.
                    if match.group() not in targets:continue
                    rect=fitz.Rect(chars[match.start()]['bbox'])
                    for c in chars[match.start()+1:match.end()]:rect |= fitz.Rect(c['bbox'])
                    add(idx,rect,targets[match.group()])
    # The supplement already identifies the main article; link that phrase to its references.
    for rect in supp[0].search_for('Full references appear in the main article.'):
        add(n,rect,targets['References'])
    # Distinct PDF viewer page labels retain original printed page numbering.
    out.set_page_labels([{'startpage':0,'prefix':'','style':'D','firstpagenum':1},
                         {'startpage':n,'prefix':'S-','style':'D','firstpagenum':1}])
    metadata=main.metadata.copy();metadata['title']=' '.join(metadata['title'].split());metadata['subject']='Research preprint with complete statistical supplement';metadata.pop('format',None);metadata.pop('encryption',None)
    out.set_metadata(metadata)
    out.save(a.out,garbage=4,deflate=True)
    print(f'{len(main)} article + {len(supp)} supplement pages; {len(toc)} bookmarks; {source_count} source links (one retargeted to internal supplement); {added} additional internal links')
