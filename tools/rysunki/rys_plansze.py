from rys_pary import *
import rys_pary
TW,TH_=298,170; PL={}
def plansza(plik,tyt,tiles,uw=""):
    """plik: ścieżka w modules/ bez .md; tiles: [(nazwa,opis,rysunek)]"""
    naz="abc-"+plik.split("/")[-1]; o="";y=52
    for r in range(0,len(tiles),2):
        row=tiles[r:r+2]; mx=0
        for k,(n,op,b) in enumerate(row):
            x=14+k*(TW+16); i=next(rys_pary._c); L="ABCDEFG"[r+k]
            o+=f'<g transform="translate({x} {y})"><clipPath id="c{i}"><rect width="{TW}" height="{TH_}" rx="8"/></clipPath><g clip-path="url(#c{i})"><rect width="{TW}" height="{TH_}" fill="#eef5fa"/>{b}</g><rect width="{TW}" height="{TH_}" rx="8" fill="none" stroke="#adb5bd" stroke-width="2"/><rect width="34" height="30" rx="8" fill="#1864ab"/>'+T(17,22,L,"o b","middle",'style="fill:#fff"')
            ls=wrap(n,30); os_=wrap(op,37)
            for j,l in enumerate(ls): o+=T(2,TH_+22+21*j,l,"o b")
            for j,l in enumerate(os_): o+=T(2,TH_+21*len(ls)+20+19*j,l,"m")
            o+='</g>'; mx=max(mx,21*len(ls)+19*len(os_))
        y+=TH_+mx+26
    for l in wrap(uw,76): o+=T(16,y+8,l,"m"); y+=20
    zapisz(naz,tyt,o,y+8,tyt+": "+"; ".join(n for n,_,_ in tiles)); PL[plik]=(naz,tyt,[t[0] for t in tiles])
GY=138
gr=lambda y=GY,m="ziel": R(0,y,298,170-y,m,"none",0)
zie=lambda y=GY: R(0,y,298,170-y,"grunt","none",0)
def okn(x,y,w=22,h=24): return R(x,y,w,h,"#a5d8ff","#495057",2)
def drz_(x,y,w=20,h=36): return R(x,y,w,h,"#8d5a2b","#495057",1.5)
SC="#f8f1e4"
def dw(x,y,w,dach=40,ok=20): return P([(x-ok,y+2),(x+w/2,y-dach),(x+w+ok,y+2)],"dach","#5a2417",1.5)
def dom_(x,w,h=44,d=44,okna=True,y=GY):
    o=R(x,y-h,w,h,SC)+dw(x,y-h,w,d)
    if okna: o+=drz_(x+w/2-10,y-36)+okn(x+14,y-32)+okn(x+w-36,y-32)
    return o
def slon(x,y,r=14): return Ci(x,y,r,"#ffd43b","#f08c00",2)
def drzewo(x,y=GY,r=20): return R(x-3,y-30,6,30,"#8d5a2b")+Ci(x,y-40,r,"#69a84f","#38761d",1.5)
def lt(x,y,s,a="middle"): return f'<text x="{x}" y="{y}" class="n" text-anchor="{a}" stroke="#eef5fa" stroke-width="4" paint-order="stroke">{esc(s)}</text>'
def auto(x,y,c="#4c6ef5"): return Pa(f"M{x} {y-8} h10 l8 -12 h24 l10 12 h10 v10 h-62Z","#364fc7",1.5,c)+Ci(x+14,y+3,6,"#212529")+Ci(x+48,y+3,6,"#212529")
def czl(x,y,c="#364fc7"): return Ci(x,y-34,6,"#e8b48c")+R(x-6,y-28,12,16,c,c,1,'rx="4"')+Ln(x-3,y-12,x-4,y,"#343a40",4)+Ln(x+3,y-12,x+4,y,"#343a40",4)
if __name__=="__main__" or True:
    pass
