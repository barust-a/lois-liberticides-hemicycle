"""Construit public/index.html et ../donnees/*.json à partir des sources de ce dossier.

Lancer : python3 site/build.py
La mise en page et son code viennent de ../maquette/Main.dc.html, dont seules les données sont remplacées.
S'arrête si, pour un scrutin, la somme des groupes diffère du total officiel.
"""
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from edito import E
from controverses import C
ICI=Path(__file__).resolve().parent
DONNEES=ICI.parent/'donnees'
def charger(chemin): return json.loads((ICI/chemin).read_text(encoding='utf-8'))
P=charger('_partis.json')
par={p['cle']:p for p in P['partis']}
def at(lst,d):
    for x in lst:
        if x['de']<=d and (x['a'] is None or d<=x['a']): return x
# sigle -> (famille, partis)
FAM={'LFI':'LFI','FI':'LFI','LFI-NFP':'LFI','GDR':'PCF','ECO':'ECO','ECOS':'ECO','NG':'PS','SOC':'PS','LREM':'REN','LaREM':'REN','RE':'REN','EPR':'REN','MODEM':'MODEM','MoDem':'MODEM','DEM':'MODEM','HOR':'HOR','CONS':'UDI','UAI':'UDI','UDI':'UDI','UDI-I':'UDI','AE':'AGIR','AGIR':'AGIR','LR':'LR','DR':'LR','UDR':'UDR','RN':'RN','LT':'LT','LIOT':'LT','NI':'NI','EDS':'EDS'}
KEYS={'LFI':['LFI'],'PCF':['PCF'],'ECO':['EELV'],'PS':['PS'],'REN':['LREM'],'MODEM':['MODEM'],'HOR':['HORIZONS'],'LR':['LR'],'UDR':['UDR'],'RN':['RN'],'AGIR':['AGIR']}
G15={'LFI':'FI','PCF':'GDR','REN':'LAREM','LR':'LR','AGIR':'AGIR-E'}
def leaders(fam,sigle,leg,d):
    ks=KEYS.get(fam,[])
    if fam=='UDI': ks=['UDI'] if sigle.startswith('UDI') else (['UDI','AGIR'] if d>='2017-11-26' else ['UDI'])
    if fam=='NI': ks=['RN','DLF'] if leg==15 else ['DLF'] if leg==16 else []
    out=[]
    for k in ks:
        p=par[k]; n=at(p['noms'],d); l=at(p['dirigeants'],d)
        if not l: continue
        if k=='LFI':
            who='Jean-Luc Mélenchon';t='chef de file, sans titre officiel'
            if l['nom'] not in('Poste vacant',) and 'fait' not in l['titre']: t+=' ; coordinateur : '+l['nom']
        else: who,t=l['nom'],l['titre'].split(' (')[0]
        out.append(dict(parti=n['nom'].replace("À droite ! (Les Amis d'Éric Ciotti)",'UDR') if n else k,nom=who,titre=t))
    return out
def pres(g,leg,d):
    fam=FAM[g['sigle']]
    if fam=='NI': return None
    c=[x for x in P['groupes'] if x['legislature']==leg and x['de']<=d and (x['a'] is None or d<=x['a'])]
    pk={'LFI':'LFI','PCF':'PCF','ECO':'EELV','PS':'PS','REN':'LREM','MODEM':'MODEM','HOR':'HORIZONS','LR':'LR','UDR':'UDR','RN':'RN'}
    if fam=='EDS': c=[x for x in c if x['sigle']=='EDS']
    elif fam in pk: c=[x for x in c if pk[fam] in x['partis']]
    elif fam=='LT': c=[x for x in c if x['sigle'] in('LT','LIOT')]
    elif fam=='UDI': c=[x for x in c if 'UDI' in x['partis']]
    elif fam=='AGIR': c=[x for x in c if x['sigle']=='AGIR-E']
    assert len(c)==1,(g['sigle'],d,[x['sigle'] for x in c])
    q=at(c[0]['presidents'],d)
    return q['nom'] if q else None
RN15=charger('rn15.json')
laws=[]
for i,e in E.items():
    d=charger(f'lois/{i}.json')
    cc=e.get('cc') or d['conseil_constitutionnel']
    L=dict(id=i,court=e['court'],score=e['score'],alertes=e['alertes'],pourquoi=e['pourquoi'],titre=e.get('titre') or d['titre_officiel'],
     promulgation=d['promulgation'],surnom=e.get('surnom',d.get('surnom')),gouvernement=e.get('gouvernement') or d['gouvernement'],origine=e.get('origine') or d['origine'],
     resume=e.get('resume') or d['resume'],mesures=e.get('mesures') or d['mesures'],libertes=e.get('libertes') or d['libertes'],
     critiques=e.get('critiques') or d['critiques'],defenseurs=e.get('defenseurs') or d['defenseurs'],cc=cc,aujourdhui=e.get('aujourdhui') or d['aujourdhui'],
     senat=e.get('senat') or d.get('senat'),remarque=e.get('remarque') or d.get('remarques_votes'),scrutins=[])
    L['defenseurs'] or print('sans defenseur',i)
    for s in d['scrutins']:
        if not s['groupes']: continue
        gs=[]
        for g in s['groupes']:
            f=FAM[g['sigle']]; m=g['membres']; v=[g['pour'],g['contre'] or 0,g['abstention'] or 0]
            censure=s['lecture']=='motion de censure'
            if censure: v=[0,g['pour'],0]
            ab=m-sum(v); assert ab>=0,(i,g)
            gs.append(dict(f=f,nom=g['nom'],s=g['sigle'],v=v+[ab],l=leaders(f,g['sigle'],s['legislature'],s['date']),p=pres(g,s['legislature'],s['date'])))
        ex=[sum(g['v'][k] for g in gs) for k in range(3)]
        off=[0,s['pour'],0] if s['lecture']=='motion de censure' else [s['pour'],s['contre'],s['abstention']]
        assert ex==off,(i,s['numero'],ex,off)
        L['scrutins'].append(dict(n=s['numero'],leg=s['legislature'],date=s['date'],lecture=s['lecture'],url=s['url'],groupes=gs,rn=RN15.get(f"{i}:{s['numero']}"),
           objet=s['objet']))
    assert L['scrutins'],i
    laws.append(L)
# Lois controversées : votes officiels dans votes_controverses.txt, une ligne par scrutin
ORDRE='LFI PCF ECO EDS PS LT MODEM REN HOR AGIR UDI LR UDR RN NI'.split()
SIG={'LAREM':'LREM','FI':'LFI','LC':'CONS','UDI-AGIR':'UAI','UDI-A-I':'UAI','UDI_I':'UDI-I','AGIR-E':'AE','LFI-NUPES':'LFI','GDR-NUPES':'GDR','ECOLO':'ECO','SOC-A':'SOC'}
NOMS={(x['legislature'],x['sigle']):x['nom'] for x in P['groupes']}
NOMS[15,'LAREM']='La République en Marche'
MO=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
def lire(ligne):
    cle,quand,tot,grp=ligne.rstrip('\n').split('#'); leg,n=map(int,cle.split(':'))
    j,m,a=quand.split(); date=f"{a}-{MO.index(m)+1:02d}-{int(j.replace('er','')):02d}"
    vot,*tot=map(int,tot.split(',')); gs=[]; rn=None
    for x in grp.split('~'):
        sg,nb,*det=x.split('|'); m,p,c,ab,_=map(int,nb.split(',')); s2=SIG.get(sg,sg)
        if sg=='NI' and leg==15:
            v=[y.split()[0] for y in (det[0].split(',') if det and det[0] else [])]; rn=[v.count(k) for k in 'pca']
            assert rn[0]<=p and rn[1]<=c and rn[2]<=ab
        g=dict(sigle=s2)
        gs.append(dict(f=FAM[s2],nom='Députés non inscrits' if sg=='NI' else NOMS[leg,sg],s=s2,v=[p,c,ab,m-p-c-ab],l=leaders(FAM[s2],s2,leg,date),p=pres(g,leg,date)))
    gs.sort(key=lambda g:ORDRE.index(g['f']))
    assert [sum(g['v'][k] for g in gs) for k in range(3)]==tot and sum(tot)==vot and min(min(g['v']) for g in gs)>=0,cle
    return cle,dict(n=n,leg=leg,date=date,url=f'https://www.assemblee-nationale.fr/dyn/{leg}/scrutins/{n}',groupes=gs,rn=rn)
V=dict(lire(l) for l in (ICI/'votes_controverses.txt').read_text(encoding='utf-8').splitlines())
for i,c in C.items():
    assert i not in E
    sc=[dict(V[k],lecture=lec) for k,lec in c.pop('scrutins')]
    t=[sum(sum(g['v'][:3]) for g in s['groupes']) for s in sc]; assert t[0]==max(t),(i,t)
    laws.append(dict(id=i,set='c',**c,scrutins=sc))
partis=[]
for k,lab in [('LFI','La France insoumise'),('PCF','Parti communiste'),('EELV','Les Écologistes (EELV)'),('PS','Parti socialiste'),('MODEM','MoDem'),('LREM','Renaissance (LREM)'),('HORIZONS','Horizons'),('UDI','UDI'),('AGIR','Agir'),('LR','Les Républicains'),('UDR','UDR'),('RN','Rassemblement national (FN)')]:
    x=[dict(nom=l['nom'],titre=l['titre'].split(' (')[0],de=l['de'],a=l['a']) for l in par[k]['dirigeants'] if (l['a'] or '9')>='2017-10' and l['nom']!='Poste vacant']
    if k=='LFI': x=[dict(nom='Jean-Luc Mélenchon',titre='chef de file, sans titre officiel',de='2016-02-10',a=None)]+[l for l in x if 'fait' not in l['titre']]
    if k=='UDR': x=[dict(nom='Éric Ciotti',titre='président',de='2024-08-31',a=None)]
    partis.append(dict(nom=lab,d=x))
class Modele(HTMLParser):
    """Transforme le HTML de la maquette en arbre pour moteur.js (HTMLParser met les noms en minuscules)."""
    def __init__(self):
        super().__init__(); self.pile=[dict(b='',a={},c=[])]
    def handle_starttag(self,b,attrs):
        n=dict(b=b,a={'viewBox' if k=='viewbox' else k:v or '' for k,v in attrs if not k.startswith('hint-')},c=[])
        self.pile[-1]['c'].append(n)
        if b not in('input','br','img'): self.pile.append(n)
    def handle_endtag(self,b):
        n=self.pile.pop(); assert n['b']==b,(n['b'],b,self.getpos())
    def handle_data(self,s):
        if s.strip() or '\n' not in s: self.pile[-1]['c'].append(s)
def modele(html):
    m=Modele(); m.feed(html); m.close(); assert len(m.pile)==1,m.pile[-1]['b']
    return m.pile[0]['c']
def js(x): return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def entre(t,debut,fin):
    a=t.index(debut)+len(debut); return t[a:t.index(fin,a)]
def lire_texte(chemin): return (ICI/chemin).read_text(encoding='utf-8')
maquette=lire_texte('../maquette/Main.dc.html')
corps=entre(maquette,'<x-dc>','</x-dc>'); tete=entre(corps,'<helmet>','</helmet>')
corps=corps.replace('<helmet>'+tete+'</helmet>','')
code=re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>',maquette,re.S)[1]
avant,apres=code.split('/*DATA*/'); _,fin=json.JSONDecoder().raw_decode(apres)
code=avant+js(dict(lois=laws,partis=partis))+apres[fin:]
out=lire_texte('template.html')
for marque,contenu in {'<!--TETE-->':tete.strip(),'/*MOTEUR*/':lire_texte('moteur.js')+'const MODELE = '+js(modele(corps))+';','/*MAQUETTE*/':code.strip(),'/*SITE*/':lire_texte('site.js').strip()}.items():
    assert out.count(marque)==1,marque
    out=out.replace(marque,contenu)
(ICI/'public').mkdir(exist_ok=True)
(ICI/'public/index.html').write_text(out,encoding='utf-8')
def ecrire(nom,contenu): (DONNEES/nom).write_text(json.dumps(contenu,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
ecrire('lois-liberticides.json',dict(lois=[l for l in laws if l.get('set')!='c'],partis=partis))
ecrire('lois-controversees.json',dict(lois=[l for l in laws if l.get('set')=='c']))
print(len(out)//1000,'Ko',len(laws),'lois')
