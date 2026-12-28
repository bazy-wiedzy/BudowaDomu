"""python3 zrodla.py plik.py : dopisuje sekcję Źródła na stronach działów (Z = {nr: (zdanie, [(tytuł, adres)])})"""
import glob,sys
exec(open(sys.argv[1]).read())
for nr,(t,l) in Z.items():
    p=glob.glob(f'/home/claude/budowadomu/modules/{nr}-*/README.md')[0]; s=open(p).read()
    if '## Źródła' in s: print('jest',nr); continue
    i=s.rindex('\n---\n'); blok=f"\n## Źródła\n\n{t}\n\n"+"\n".join(f"- [{a}]({b})" for a,b in l)+"\n"
    open(p,'w').write(s[:i].rstrip('\n')+"\n"+blok+s[i:])
