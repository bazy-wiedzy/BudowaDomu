import textwrap,os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','assets','schematy','')
W=640
DEFS='''<defs>
<pattern id="beton" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#bcc2c7"/><circle cx="4" cy="4" r="1.5" fill="#7f878d"/><circle cx="10" cy="10" r="1.1" fill="#7f878d"/></pattern>
<pattern id="mur" width="28" height="20" patternUnits="userSpaceOnUse"><rect width="28" height="20" fill="#dd9a78"/><path d="M0 0H28M0 10H28M7 0V10M21 10V20" stroke="#a8603f" stroke-width="1.2" fill="none"/></pattern>
<pattern id="bloczek" width="28" height="28" patternUnits="userSpaceOnUse"><rect width="28" height="28" fill="#d5d9dc"/><path d="M0 0H28M0 14H28M8 0V14M22 14V28" stroke="#8a9298" stroke-width="1.2" fill="none"/></pattern>
<pattern id="styropian" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#fbd3dc"/><circle cx="3" cy="3" r="2" fill="none" stroke="#e08aa0"/><circle cx="9" cy="9" r="2" fill="none" stroke="#e08aa0"/></pattern>
<pattern id="welna" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#fdeb9b"/><path d="M0 8Q4 0 8 8T16 8" stroke="#c9a21b" stroke-width="1.3" fill="none"/></pattern>
<pattern id="drewno" width="30" height="12" patternUnits="userSpaceOnUse"><rect width="30" height="12" fill="#e3b877"/><path d="M0 4Q15 1 30 4M0 9Q15 12 30 9" stroke="#b07d35" stroke-width="1" fill="none"/></pattern>
<pattern id="grunt" width="18" height="18" patternUnits="userSpaceOnUse"><rect width="18" height="18" fill="#a98560"/><path d="M2 6L7 2M11 15L16 11" stroke="#7a5a3a" stroke-width="1.4"/></pattern>
<pattern id="piasek" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#f1dfae"/><circle cx="2" cy="3" r="1" fill="#bf9f52"/><circle cx="7" cy="8" r="1" fill="#bf9f52"/></pattern>
<pattern id="zwir" width="18" height="16" patternUnits="userSpaceOnUse"><rect width="18" height="16" fill="#d9d4c7"/><ellipse cx="5" cy="5" rx="4" ry="3" fill="#a9a294"/><ellipse cx="13" cy="12" rx="4" ry="3" fill="#928b7d"/></pattern>
<pattern id="wylewka" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#d8d3cb"/><circle cx="5" cy="6" r=".9" fill="#9b948a"/><circle cx="12" cy="12" r=".9" fill="#9b948a"/></pattern>
<pattern id="ziel" width="12" height="16" patternUnits="userSpaceOnUse"><rect width="12" height="16" fill="#cfe8bd"/><path d="M3 16L2 5M6 16L7 3M9 16L11 6" stroke="#4d8a34" stroke-width="1.6"/></pattern>
</defs>'''
CSS='<style>text{fill:#1d2327;font-family:Arial,Helvetica,sans-serif}.t{font-size:22px;font-weight:bold}.o{font-size:18px}.m{font-size:16px;fill:#4a545b}.n{font-size:15px;font-weight:bold}.b{font-weight:bold}</style>'
COL=dict(hydro="#22282c",folia="#2f86c9",klej="#8f979d",tynk="#f3efe6",plytka="#9cc3d6",powietrze="#eaf6fd",stal="#6b7780",gips="#ffffff",panel="#c98d52",dach="#b5523a",tasma="#2c9c6a")
def F(m): return COL.get(m) or f"url(#{m})"
def esc(s): return s.replace("&","&amp;")
def R(x,y,w,h,m,s="#3b444a",sw=1,ex=""): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{F(m) if not m.startswith(("#","n")) else m}" stroke="{s}" stroke-width="{sw}" {ex}/>'
def P(pts,m,s="#3b444a",sw=1,ex=""): return f'<polygon points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="{F(m) if not m.startswith(("#","n")) else m}" stroke="{s}" stroke-width="{sw}" {ex}/>'
def Ln(x1,y1,x2,y2,s="#1d2327",sw=1.5,ex=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{s}" stroke-width="{sw}" {ex}/>'
def Pa(d,s="#1d2327",sw=2,f="none",ex=""): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" {ex}/>'
def T(x,y,s,c="o",a="start",ex=""): return f'<text x="{x}" y="{y}" class="{c}" text-anchor="{a}" {ex}>{esc(s)}</text>'
def N(x,y,n): return f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="#1d2327" stroke-width="1.6"/>'+T(x,y+5.5,str(n),"n","middle")
def Ci(x,y,r,f,s="#3b444a",sw=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def wrap(s,n): return textwrap.wrap(s,n)
def zapisz(nazwa,tytul,body,h,alt=None):
    tt=wrap(tytul,50); dy=26*(len(tt)-1)
    head="".join(T(W/2,34+26*i,l,"t","middle") for i,l in enumerate(tt))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h+dy:.0f}" role="img" aria-label="{esc(alt or tytul)}">{DEFS}{CSS}<rect width="{W}" height="{h+dy:.0f}" rx="12" fill="#fff"/>{head}<g transform="translate(0 {dy})">{body}</g></svg>'
    open(OUT+nazwa+'.svg','w').write(svg)
def legenda(y,items,kol=1,zn=58,start=1):
    o=[];w=W/kol; 
    if kol==1:
        for i,s in enumerate(items):
            ls=wrap(s,zn); o.append(N(34,y+12,start+i)); 
            for j,l in enumerate(ls): o.append(T(58,y+18+21*j,l))
            y+=max(32,21*len(ls)+10)
        return "".join(o),y
    hf=-(-len(items)//kol)
    for i,s in enumerate(items):
        x=(i//hf)*w; yy=y+(i%hf)*32; o.append(N(x+30,yy+12,start+i)); o.append(T(x+52,yy+18,s))
    return "".join(o),y+hf*32
# ---------- warstwy ----------
def warstwy(nazwa,tytul,kier,lay,a,b,uwaga):
    """kier 'S' ściana (od zewnątrz do wnętrza), 'P' poziomo (od góry)."""
    o=[]
    if kier=="S":
        tot=sum(l[1] for l in lay); sc=min(1.0,560/tot) if tot>560 else 1.0
        x=(W-tot*sc)/2; y0=92; H=190
        o+=[T(20,80,"← "+a,"m b"),T(620,80,b+" →","m b","end")]
        for i,l in enumerate(lay):
            w=l[1]*sc; o.append(R(x,y0,w,H,l[2]))
            if len(l)>4 and l[4]=="slupek": o.append(R(x,y0+70,w,34,"drewno"))
            ny=y0+H+24+(28 if (i%2 and any(q[1]*sc<30 for q in lay)) else 0)
            o.append(Ln(x+w/2,y0+H-8,x+w/2,ny-13)); o.append(N(x+w/2,ny,i+1)); x+=w
        y=y0+H+76
    else:
        x0,w=26,226; y=84; o.append(T(x0+w/2,72,a,"m b","middle")); lab=[]
        for i,l in enumerate(lay):
            h=l[1]; o.append(R(x0,y,w,h,l[2]))
            if len(l)>4:
                if l[4]=="rury":
                    for k in range(5): o.append(Ci(x0+26+k*44,y+h*0.62,7,"#fff","#d23b2f",3))
                if l[4]=="krokiew": o.append(R(x0+70,y,30,h,"drewno")); o.append(R(x0+w-34,y,30,h,"drewno"))
                if l[4]=="lata": o.append(R(x0,y,w,h,"drewno"))
                if l[4]=="kontr": o.append(R(x0+70,y,30,h,"drewno")); o.append(R(x0+w-34,y,30,h,"drewno"))
                if l[4]=="laty": o.append(R(x0,y,w,h/2,"drewno")); o.append(R(x0+70,y+h/2,30,h/2,"drewno")); o.append(R(x0+w-34,y+h/2,30,h/2,"drewno"))
                if l[4]=="belka": o.append(R(x0+30,y,34,h,"drewno")); o.append(R(x0+160,y,34,h,"drewno"))
                if l[4]=="prety":
                    for k in range(6): o.append(Ci(x0+18+k*38,y+h-9,3.5,"#7b2d12")); 
                    for k in range(6): o.append(Ci(x0+18+k*38,y+9,3.5,"#7b2d12"))
                if l[4]=="wsporniki":
                    for k in range(3): o.append(R(x0+24+k*78,y,20,h,"#59646b"))
            lab.append(y+h/2); y+=h
        o.append(T(x0+w/2,y+20,b,"m b","middle"))
        n=len(lay); hs=[max(30,21*len(wrap(l[0],31))+8) for l in lay]; need=sum(hs); top=max(66,(84+y)/2-need/2); yy=top
        for i,l in enumerate(lay):
            cy=yy+hs[i]/2; o.append(Pa(f"M{x0+w-6} {lab[i]:.1f} L{x0+w+14} {lab[i]:.1f} L{x0+w+34} {cy:.1f} L{x0+w+42} {cy:.1f}","#1d2327",1.4))
            o.append(N(x0+w+55,cy,i+1)); ls=wrap(l[0],31)
            for j,s in enumerate(ls): o.append(T(x0+w+75,cy+6-10.5*(len(ls)-1)+21*j,s))
            yy+=hs[i]
        y=max(y+34,yy+8)
    if kier=="S":
        b_,y=legenda(y,[l[0] for l in lay]); o.append(b_)
    y+=6
    for s in wrap(uwaga,66): o.append(T(24,y+16,s,"m")); y+=21
    zapisz(nazwa,tytul,"".join(o),y+22,tytul+": "+", ".join(l[0] for l in lay))
