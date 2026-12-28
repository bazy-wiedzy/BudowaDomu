"""Rozwija opis opcji A/B/C na stronach wyborów.
@NN/slug, potem wiersze: A tekst dopisywany do krótkiego opisu opcji A"""
import sys,glob,os,re
R=os.environ.get('REPO','/home/claude/budowadomu')+'/modules/'
n=0;f=None
for l in open(sys.argv[1]):
    l=l.strip()
    if not l: continue
    if l[0]=='@':
        nr,sl=l[1:].split('/');g=glob.glob(f'{R}{nr}-*/{sl}.md');f=g[0] if g else print('BRAK',l);continue
    if not f: continue
    s=open(f).read();m=re.search(rf'^## {l[0]}\. .*?\n\n',s,re.M)
    if not m: print('BRAK opcji',f,l[0]);continue
    e=s.index('\n\n',m.end()); p=s.index('- **Plusy',m.end()) if '- **Plusy' in s[m.end():] else -1
    if e>p>0: print('uklad?',f,l[0]);continue
    t=l[2:].strip()
    if t in s: continue
    open(f,'w').write(s[:e]+' '+t+s[e:]);n+=1
print('rozwinięto',n)
