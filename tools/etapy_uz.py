"""Rozbudowuje etapy budowy. @NN, s: warunki startu, d: kiedy być na budowie, q: pytania, z: co zamówić teraz, g: kiedy iść dalej"""
import sys,os,glob
R=os.environ.get('REPO','/home/claude/budowadomu')+'/proces/';D={}
for l in open(sys.argv[1]):
    l=l.strip()
    if not l: continue
    if l[0]=='@': k=l[1:];D[k]={};continue
    a,b=l.split(':',1);D[k][a]=b.strip()
L=lambda x,p:''.join(f'{p}{y.strip()}\n' for y in x.split('|'));n=0
for k,d in D.items():
    f=glob.glob(R+k+'-*.md')[0];s=open(f).read()
    if '## Zanim zaczniesz' in s: continue
    assert set(d)==set('sdqzg'),k
    s=s.replace('## Co się dzieje po kolei',f"## Zanim zaczniesz\n\n{L(d['s'],'- [ ] ')}\n## Co się dzieje po kolei",1)
    q=''.join(f'{i}. {x.strip()}\n' for i,x in enumerate(d['q'].split('|'),1))
    s=s.replace('## Typowe błędy',f"## Kiedy warto tam być\n\n{d['d']}\n\n## O co zapytać\n\n{q}\n## Typowe błędy",1)
    s=s.replace('## Wybory związane z tym etapem',f"## Zamów już teraz\n\n{L(d['z'],'- ')}\n## Możesz iść dalej, gdy\n\n{L(d['g'],'- [ ] ')}\n## Wybory związane z tym etapem",1)
    open(f,'w').write(s);n+=1
print('etapów',n)
