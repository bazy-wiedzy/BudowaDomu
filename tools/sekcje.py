"""Dopisuje sekcje na końcu „Co jeszcze warto wiedzieć” działu. @NN Tytuł | pytanie, potem treść do następnego @"""
import sys,glob,os,re
R=os.environ.get('REPO','/home/claude/budowadomu')+'/modules/';n=0
for b in re.split(r'^@',open(sys.argv[1]).read(),flags=re.M)[1:]:
    h,t=b.split('\n',1);nr,h=h.split(' ',1);h,q=[x.strip() for x in h.split('|')]
    f=glob.glob(f'{R}{nr}-*/README.md')[0];s=open(f).read()
    if f'### {h}\n' in s: continue
    i=s.index('## Co jeszcze warto wiedzieć\n')+5
    m=re.search(r'\n(## |---\n)',s[i:]);j=i+m.start()
    open(f,'w').write(s[:j].rstrip('\n')+f'\n\n### {h}\n\n*{q}*\n\n{t.strip()}\n'+s[j:]);n+=1
print('sekcji',n)
