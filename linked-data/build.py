"""Rebuild the 30 December 2026 linked catalogue from public tables.
Python 3.9+. Run inside linked-data/ in a checkout that includes the original files.
The manifest pins input bytes. Output is UTF-8 and deterministic.
"""
from pathlib import Path
import csv, json, hashlib, collections, datetime, re
from urllib.parse import urlsplit
base=Path(__file__).resolve().parent
source=base.parent
expected=json.loads((base/'inputs.json').read_text())
def table(rel):
    p=source/rel
    assert hashlib.sha256(p.read_bytes()).hexdigest()==expected[rel],rel
    with p.open(encoding='utf-8-sig',newline='') as fp: return list(csv.DictReader(fp))
root='https://in-sightpublishing.com/'
who='https://orcid.org/0009-0009-2880-3300'
issn='https://portal.issn.org/resource/ISSN/2369-6885'
doctor=root+'2018/07/08/doctorow-one/'
thesis='https://openaccess.hacettepe.edu.tr/items/794c487d-4d32-45f9-be50-ebed33939885'
old=table('catalogue/issue-15A-versions.csv')
ref=table('archives/international/references-2026-12-30.csv')
epub=table('catalogue/epub-editions.csv')
context={'dc':'http://purl.org/dc/terms/','s':'https://schema.org/','rel':'http://id.loc.gov/vocabulary/relators/','xsd':'http://www.w3.org/2001/XMLSchema#','id':'@id','type':'@type','title':'dc:title','identifier':'dc:identifier','description':'dc:description','category':'dc:type','role':'s:creditText','name':'s:name','isbn':'s:isbn','language':'dc:language','access':'dc:accessRights','edition':'s:bookEdition','format':'dc:format','label':'s:alternativeHeadline','topic':'s:keywords','sourceDateNote':'dc:bibliographicCitation'}
for term,iri in dict(author='rel:aut',interviewer='rel:ivr',compiler='rel:com',partOf='dc:isPartOf',version='dc:hasVersion',original='dc:isVersionOf',related='dc:relation',citedBy='dc:isReferencedBy',references='dc:references',url='s:url',about='s:about').items():
    context[term]={'@id':iri,'@type':'@id'}
for term,iri,typ in [('issued','dc:issued','date'),('listed','dc:date','dateTime')]:
    context[term]={'@id':iri,'@type':'xsd:'+typ}
out={}
seen=set()
def rec(group,url,t,kind='s:WebPage',**kw):
    assert url.startswith(root) and not re.search(r'\s',url) and t and url not in seen,url
    seen.add(url)
    x={'id':url,'type':kind,'title':t,'category':group,**{k:v for k,v in kw.items() if v}}
    out.setdefault(group,[]).append(x)
    return x
def role(v):
    d={'role':'Scott Douglas Jacobsen · '+v}
    if 'author' in v.lower():d['author']=who
    if 'interviewer' in v.lower():d['interviewer']=who
    if v=='Compiler':d['compiler']=who
    return d
catalogue=table('journal/Scott-Douglas-Jacobsen.csv')
catalogue.append({'Article URL':doctor,'Publication date':'2018-07-08','Record ID':'7988','Contributor':'Scott Douglas Jacobsen','Role':'Interviewer','Title':'An Interview with Cory Efram Doctorow (Part One)'})
for row in catalogue:
    u=row['Article URL']
    assert row['Contributor']=='Scott Douglas Jacobsen'
    x=rec('Journal',u,row['Title'],'s:Article',identifier=row['Record ID'],issued=datetime.date.fromisoformat(row['Publication date']).isoformat(),partOf=issn,**role(row['Role']))
    for v in old:
        if v['Later archive page']==u:
            assert v['First publication']==x['issued']
            x.update(original=v['Original page'],partOf=[issn,v['Issue record']])
    if u==doctor:
        x.update(citedBy=thesis,version=root+'2023/02/11/an-interview-with-cory-efram-doctorow-part-one/',partOf=[issn,root+'issues/insight-issues/all-journal-issues/2018-issue-17-outliers-and-outsiders/'])
assert sum('original' in x for x in out['Journal'])==16
for row in table('catalogue/issue-preservation.csv'):
    rec('Issue records',row['Publisher record'],row['Archive title'],partOf=issn,description='Issue catalogue date '+row['Archive date'],related=row['Archived issue page'])
for row in table('catalogue/book-preservation.csv'):
    u=row['Publisher record']
    x=rec('Book records',u,row['Catalogue title'],description=('Catalogue year '+row['Catalogue year']) if row['Catalogue year'] else None)
    for e in epub:
        if e['Catalogue URL']==u:
            assert e['EPUB ISBN-13'].replace('-','')==row['EPUB ISBN-13']
            x['about']='urn:isbn:'+e['EPUB ISBN-13'].replace('-','')
extras=[{'id':who,'type':'s:Person','name':'Scott Douglas Jacobsen','url':root+'scott-douglas-jacobsen/'},{'id':issn,'type':'s:Periodical','identifier':'2369-6885','url':root+'publications/journal-overview/'},{'id':thesis,'type':'s:Thesis','references':doctor,'description':'Şükran Eda Marangoz Yemenici, Hacettepe University, 2023. Discussion of Cory Doctorow in chapter 2, pp. 64–65. The bibliography cites issue 17.A.'}]
for e in epub:
    extras.append({'id':'urn:isbn:'+e['EPUB ISBN-13'].replace('-',''),'type':'s:Book','title':e['Title'],'format':'application/epub+zip','isbn':e['EPUB ISBN-13'],'edition':e['Edition'],'url':e['Catalogue URL'],**role(e['Role'])})
for file,group in [('contributors','Contributor profiles'),('interview-excerpts','Interview excerpts'),('photographs','Photograph records'),('recordings-and-texts','Recordings and texts')]:
    for r in table('archives/2026-12-30/'+file+'.csv'):
        x=rec(group,r.get('record_url') or r['profile_url'],r.get('record_title') or r.get('photographic_title') or r.get('title') or r.get('name'),identifier=r.get('accession'),listed=r.get('record_published_utc'))
        if file=='recordings-and-texts':
            x.update(topic=r['subject'],description=r['series']+' · '+r['format'])
            if r['access']:x['access']=r['access']
pub=collections.defaultdict(list)
for r in table('archives/2026-12-30/publication-index.csv'):pub[r['record_url']].append(r)
allrows={x['id']:x for v in out.values() for x in v}
for u,rs in pub.items():
    x=allrows.get(u) or rec('Publication index',u,rs[0]['title'])
    x['sourceDateNote']=[r['collection_index']+' | '+r['recorded_date_label']+' | '+r['date_basis'] for r in rs]
    if len({r['title'] for r in rs}|{x['title']})>1:x['label']=sorted({r['title'] for r in rs}-{x['title']})
allrows={x['id']:x for v in out.values() for x in v}
for r in ref:
    u=r['record_url']
    if u not in allrows: allrows[u]=rec('International references',u,r['record_title'],identifier=r['in_sight_id'])
    x=allrows[u]
    target=r['reference_url']
    x.setdefault('related',[]).append(target)
    x.setdefault('description',[])
    if isinstance(x['description'],str):x['description']=[x['description']]
    x['description'].append(r['publisher']+' · '+r['reference_language']+' · '+r['relationship']+' · '+r['jacobsen_role']+' · '+target)
out['Authority and edition links']=extras
stats={}
for group,rows in out.items():
    name=group.lower().replace(' ','-')+'.jsonld'
    data={'@context':context,'@graph':sorted(rows,key=lambda x:x['id'])}
    (base/name).write_bytes((json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('},{','},\n{')+'\n').encode())
    stats[name]=len(rows)
print(stats, len(seen))
