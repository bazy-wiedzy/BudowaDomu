"""Dopisuje do materiałów: w (w praktyce), m (jak przechować), z (zapas i ilość). @plik/Nazwa sekcji"""
import sys,os
R=os.environ.get('REPO','/home/claude/budowadomu')+'/materialy/';n=0
E={'w':'W praktyce','m':'Przechowywanie','z':'Ile zamówić'}
k=None;D=[]
for l in open(sys.argv[1]):
    l=l.strip()
    if not l: continue
    if l[0]=='@': k=l[1:].split('/',1);D.append((k,[]));continue
    a,b=l.split(':',1);D[-1][1].append(f'- **{E[a]}:** {b.strip()}')
for (p,h),x in D:
    f=R+p+'.md';s=open(f).read();i=s.find(f'## {h}\n')
    if i<0: print('BRAK',p,h);continue
    j=s.find('\n## ',i+3);j=len(s) if j<0 else j
    c=s[i:j]
    if '**W praktyce:**' in c: continue
    u=c.index('- **Uwaga:**');e=c.find('\n',u);e=len(c) if e<0 else e
    c=c[:e]+'\n'+'\n'.join(x)+c[e:]
    open(f,'w').write(s[:i]+c+s[j:]);n+=1
print('materiałów',n)
