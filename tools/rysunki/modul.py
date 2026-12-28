"""python3 modul.py dane.py : tworzy moduły z listy M i sekcji KI"""
import os,re,sys
exec(open(sys.argv[1]).read())
os.chdir('/home/claude/budowadomu')
L="ABCDE"; CZ="XI. Tematy, które łączą cały dom"
dirs=[f"{m[0]}-{m[1]}" for m in M]
p0=sorted(x for x in os.listdir("modules") if x[:2].isdigit() and x<dirs[0])[-1]
prev=(p0,re.search(r"^# \d+ — (.*)",open(f"modules/{p0}/README.md").read()).group(1))
nw=no=0
for mi,(nr,sl,ty,kiedy,wst,ry,alt,wy,dal,zr) in enumerate(M):
    d=f"modules/{nr}-{sl}"; os.makedirs(d,exist_ok=True)
    o=f"# {nr} — {ty}\n\n> **Część XI** — Tematy, które łączą cały dom · **Kiedy to potrzebne:** {kiedy}\n\n{wst}\n\n![{alt}](../../assets/schematy/{ry}.svg)\n\n## Wybory\n\n| Wybór | Opcje | Co zwykle warto | Najpóźniej |\n|-------|-------|-----------------|------------|\n"
    for (f,t,p,k,w,op,q,bl) in wy: o+=f"| [{t}]({f}.md) | {' / '.join(x[0] for x in op)} | {w} | {k} |\n"
    o+="\n## Co jeszcze warto wiedzieć\n\n"+"\n\n".join(f"### {a}\n\n*{b}*\n\n{c}" for a,b,c in dal)
    o+="\n\n## Źródła\n\n"+"\n".join(f"- [{a}]({b})" for a,b in zr)
    nx=M[mi+1] if mi+1<len(M) else None
    o+=f"\n\n---\n\n[← {prev[1]}](../{prev[0]}/README.md) · [wszystkie działy](../../README.md#mapa-modułów)"+(f" · [{nx[2]} →](../{nx[0]}-{nx[1]}/README.md)" if nx else "")+"\n"
    open(d+"/README.md","w").write(o); prev=(f"{nr}-{sl}",ty)
    for wi,(f,t,p,k,w,op,q,bl) in enumerate(wy):
        nw+=1; no+=len(op)
        s=f"# {t}\n\n**{p}**\n\n> **Dział:** [{ty}](README.md) · **Zdecyduj najpóźniej:** {k}\n\n## Co zwykle warto\n\n{w}\n\n## Opcje w skrócie\n\n| Opcja | Koszt | Wybierz, gdy |\n|-------|-------|--------------|\n"
        s+="".join(f"| **{L[i]}. {x[0]}** | {x[1]} | {x[2]} |\n" for i,x in enumerate(op))
        for i,x in enumerate(op): s+=f"\n## {L[i]}. {x[0]}\n\n{x[3]}\n\n- **Plusy:** {x[4]}\n- **Minusy:** {x[5]}\n- **Wybierz, gdy:** {x[2]}\n"
        s+="\n## O co zapytać\n\n"+"\n".join(f"{i+1}. {x}" for i,x in enumerate(q))+f"\n\n## Najczęstsza pomyłka\n\n{bl[0].upper()+bl[1:]}\n\n---\n\n"
        nav=[]
        if wi: nav.append(f"[← {wy[wi-1][1]}]({wy[wi-1][0]}.md)")
        nav.append("[wszystkie wybory w dziale](README.md)")
        if wi+1<len(wy): nav.append(f"[{wy[wi+1][1]} →]({wy[wi+1][0]}.md)")
        open(f"{d}/{f}.md","w").write(s+" · ".join(nav)+"\n")
def rd(f): return open(f).read()
def wr(f,s): open(f,"w").write(s)
low=lambda t:t[0].lower()+t[1:]
s=rd("README.md"); assert dirs[0] not in s
s=s.replace("\n\n<!-- mapa:end -->","\n"+"".join(f"| {m[0]} | [{m[2]}](modules/{m[0]}-{m[1]}/README.md) | {len(m[7])} | {'; '.join(low(w[1]) for w in m[7])} |\n" for m in M)+"\n<!-- mapa:end -->",1); assert dirs[0] in s
WZ=re.compile(r"(\d+) wyb\w+ i (\d+) opisan\w+ opcj\w+"); w0,o0=map(int,WZ.search(s).groups()); W,O=w0+nw,o0+no
fw=lambda n:"wybory" if n%10 in(2,3,4) and n%100 not in(12,13,14) else "wyborów"
fo=lambda n:"opisane opcje" if n%10 in(2,3,4) and n%100 not in(12,13,14) else "opisanych opcji"
s=WZ.sub(f"{W} {fw(W)} i {O} {fo(O)}",s); wr("README.md",s)
s=WZ.sub(f"{W} {fw(W)} i {O} {fo(O)}",rd("DECYZJE.md"))
s=s.rstrip()+"\n"
for m in M:
    s+=f"\n### {m[2]}\n\n| Wybór | Opcje | Najpóźniej |\n|-------|-------|------------|\n"+"".join(f"| [{w[1]}](modules/{m[0]}-{m[1]}/{w[0]}.md) | {' / '.join(x[0] for x in w[5])} | {w[3]} |\n" for w in m[7])
wr("DECYZJE.md",s)
s=rd("KIEDY.md")
for m in M:
    for w,sek in zip(m[7],KI[m[0]]):
        i=s.index(f"## {sek}\n"); j=s.find("\n## ",i+3); j=len(s) if j<0 else j
        blok=s[i:j].rstrip(); s=s[:i]+blok+f"\n| [{w[1]}](modules/{m[0]}-{m[1]}/{w[0]}.md) | {w[3]} | {m[2]} |\n"+("\n" if j<len(s) else "")+s[j:].lstrip("\n") if False else s[:i]+blok+f"\n| [{w[1]}](modules/{m[0]}-{m[1]}/{w[0]}.md) | {w[3]} | {m[2]} |\n"+s[j:]
wr("KIEDY.md",s)
f=f"modules/{p0}/README.md"; s=rd(f).rstrip(); s+=f" · [{M[0][2]} →](../{dirs[0]}/README.md)\n"; wr(f,s)
print(W,O)

import glob
def etap(n,l):
    p=glob.glob(f'proces/{n}-*.md')[0]; s=rd(p); m=re.search(r"## Wybory związane z tym etapem\n\n(?:- .*\n)+",s); wr(p,s[:m.end()]+l+"\n"+s[m.end():])
for n,l in ET: etap(n,l)
for f,a,b in ED:
    s=rd(f); assert a in s,(f,a); wr(f,s.replace(a,b,1))
s=rd('SLOWNICZEK.md').split('\n'); tr=str.maketrans("ąćęłńóśźż","acelnoszz"); key=lambda l:l.split('**')[1].lower().translate(tr)
for a,b,c,d in SL:
    n=f"| **{a}** | {b} | [{c}]({d}) |"; i=[k for k,l in enumerate(s) if l.startswith('| **')]
    if any(key(s[k])==key(n) for k in i): print('jest',a); continue
    s.insert(next((k for k in i if key(s[k])>key(n)),i[-1]+1),n)
wr('SLOWNICZEK.md','\n'.join(s))
