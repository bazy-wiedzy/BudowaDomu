"""Dopisuje do stron wyborów część praktyczną z prostego pliku tekstowego.
@NN/slug, s: sytuacja > kierunek, p: przykład, c: a | b, q: a | b, e: pomyłka"""
import sys,glob,os,re
R=os.environ.get('REPO','/home/claude/budowadomu')+'/modules/'
def main(plik):
    n=0;K={}
    for l in open(plik):
        l=l.rstrip('\n')
        if not l.strip(): continue
        if l[0]=='@': k=l[1:].strip();K[k]={'s':[]};continue
        a,b=l.split(':',1);b=b.strip()
        if a=='s': K[k]['s'].append([x.strip() for x in b.split('>',1)])
        elif a in 'cq': K[k][a]=[x.strip() for x in b.split('|')]
        else: K[k][a]=b
    for k,d in K.items():
        nr,sl=k.split('/');f=glob.glob(f'{R}{nr}-*/{sl}.md')
        if len(f)!=1: print('BRAK',k);continue
        s=open(f[0]).read()
        if '## Twoja sytuacja' in s: print('jest',k);continue
        jest='## O co zapytać' in s
        assert len(d['s'])>=2 and len(d['c'])>=3 and d['p'] and (jest or (len(d['q'])==3 and d['e'])),k
        o='## Twoja sytuacja\n\n| Sytuacja | Od czego zacząć |\n|----------|-----------------|\n'
        o+=''.join(f'| {a} | {b} |\n' for a,b in d['s'])
        o+=f"\n## Przykład\n\n{d['p']}\n\n## Na co patrzeć\n\n"+''.join(f'- [ ] {x}\n' for x in d['c'])
        if jest:
            i=s.index('## O co zapytać');open(f[0],'w').write(s[:i]+o+'\n'+s[i:]);n+=1;continue
        o+='\n## O co zapytać\n\n'+''.join(f'{i}. {x}\n' for i,x in enumerate(d['q'],1))
        o+=f"\n## Najczęstsza pomyłka\n\n⚠️ {d['e']}\n\n"
        i=s.rfind('\n---\n')+1
        for h in ('## Uwaga\n','## Źródła\n','## Ile to kosztuje\n'):
            j=s.find(h)
            if j>0: i=min(i,j)
        open(f[0],'w').write(s[:i]+o+s[i:]);n+=1
    print('uzupełniono',n)
main(sys.argv[1])
