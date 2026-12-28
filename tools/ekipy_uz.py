"""Dopisuje przebieg współpracy do stron ekip. @plik, k: kim jest, t: jak długo i kiedy, p: przygotuj, w: przebieg, o: odbiór, z: zatrzymaj pracę"""
import sys,os
R=os.environ.get('REPO','/home/claude/budowadomu')+'/ekipy/';D={}
for l in open(sys.argv[1]):
    l=l.strip()
    if not l: continue
    if l[0]=='@': k=l[1:];D[k]={};continue
    a,b=l.split(':',1);D[k][a]=b.strip()
L=lambda x:[y.strip() for y in x.split('|')]
for k,d in D.items():
    f=R+k+'.md';s=open(f).read()
    if '## Jak wygląda ta praca' in s: continue
    a=f"{d['k']}\n\n## Jak wygląda ta praca\n\n"+''.join(f'{i}. {x}\n' for i,x in enumerate(L(d['w']),1))+f"\n**Ile to trwa:** {d['t']}\n\n## Przygotuj, zanim przyjadą\n\n"+''.join(f'- [ ] {x}\n' for x in L(d['p']))+'\n'
    s=s.replace('## O co zapytać',a+'## O co zapytać',1)
    b='## Odbiór: sprawdź przed zapłatą\n\n'+''.join(f'- [ ] {x}\n' for x in L(d['o']))+f"\n⚠️ **Zatrzymaj pracę i zadzwoń do kierownika**, gdy {d['z']}\n\n"
    i=s.rfind('\n---\n')+1;open(f,'w').write(s[:i]+b+s[i:]);print(k,end=' ')
