# kullanim: python3 uygula.py <kart.kicad_pcb>
# Vida deliklerini kullanicinin guncel konumlarina tasir, B.Cu'ya kirik gitar (v2B) + GND'ye oyulmus yazi ekler.
import pcbnew, json, sys
import os
S=os.path.dirname(os.path.abspath(__file__))+'/'
F=pcbnew.FromMM
MH={'MH1':(38.0,33.0),'MH2':(109.1,32.9),'MH3':(194.2,32.799999),'MH4':(38.1,74.7),'MH5':(206.95,62.9)}
f=sys.argv[1]
b=pcbnew.LoadBoard(f)
assert not [g for g in b.Groups() if g.GetName()=='kirik_gitar_easter_egg'], 'zaten var'
for r,(x,y) in MH.items():
    b.FindFootprintByReference(r).SetPosition(pcbnew.VECTOR2I(F(x),F(y)))
g=pcbnew.PCB_GROUP(b); g.thisown=0; g.SetName('kirik_gitar_easter_egg'); b.Add(g)
keep=[]
def chain(pts):
    c=pcbnew.SHAPE_LINE_CHAIN()
    for x,y in pts: c.Append(int(x),int(y))
    c.SetClosed(True); return c
def addshape(one,net=None):
    one.Fracture(); one.thisown=0
    sh=pcbnew.PCB_SHAPE(b); sh.thisown=0; sh.SetShape(pcbnew.SHAPE_T_POLY); sh.SetPolyShape(one)
    sh.SetFilled(True); sh.SetWidth(0); sh.SetLayer(pcbnew.B_Cu)
    if net: sh.SetNet(net)
    b.Add(sh); g.AddItem(sh); keep.append(sh)
# 1) gitar (aynalanmis maske, 700 satir)
t=open(S+'gitar_v2B_aynali_700.pbm').read().split(); W,H=int(t[1]),int(t[2]); bits=''.join(t[3:])
X0,Y0,HM=41.75,36.95,35.0; px=HM/H
rects=[]; open_r={}
for j in range(H+1):
    row=bits[j*W:(j+1)*W] if j<H else ''
    cur=set(); i=0
    while i<len(row):
        if row[i]=='0':
            k=i
            while k<len(row) and row[k]=='0': k+=1
            cur.add((i,k)); i=k
        else: i+=1
    for r in list(open_r):
        if r not in cur: rects.append((r[0],open_r[r],r[1],j)); del open_r[r]
    for r in cur:
        if r not in open_r: open_r[r]=j
ps=pcbnew.SHAPE_POLY_SET()
for (i0,j0,i1,j1) in rects:
    ps.AddOutline(chain([(F(X0+a*px),F(Y0+c*px)) for a,c in [(i0,j0),(i1,j0),(i1,j1),(i0,j1)]]))
ps.Simplify()
for k in range(ps.OutlineCount()):
    one=pcbnew.SHAPE_POLY_SET(); one.AddOutline(ps.Outline(k))
    for h in range(ps.HoleCount(k)): one.AddHole(ps.Hole(k,h))
    addshape(one)
# 2) yazi: harf bicimli dolgu-yasak alanlar
yazi=json.load(open(S+'yazi_poligonlari.json'))
letters=pcbnew.SHAPE_POLY_SET()
for p in yazi:
    one=pcbnew.SHAPE_POLY_SET(); one.AddOutline(chain(p['o']))
    for h in p['h']: one.AddHole(chain(h))
    z=pcbnew.ZONE(b); z.thisown=0; z.SetIsRuleArea(True); z.SetLayer(pcbnew.B_Cu)
    z.SetDoNotAllowZoneFills(True); z.SetDoNotAllowTracks(False); z.SetDoNotAllowVias(False)
    z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
    z.SetZoneName('sakayazi'); one.thisown=0; z.SetOutline(one)
    b.Add(z); g.AddItem(z); keep.append(z)
    o2=pcbnew.SHAPE_POLY_SET(); o2.AddOutline(chain(p['o']))
    for h in p['h']: o2.AddHole(chain(h))
    letters.BooleanAdd(o2)
# 3) harfleri oyulmus GND bakir + harf ici adalar (agsiz)
bb=letters.BBox(); m=F(1.6)
r=pcbnew.SHAPE_POLY_SET(); r.AddOutline(chain([(bb.GetX()-m,bb.GetY()-m),(bb.GetRight()+m,bb.GetY()-m),(bb.GetRight()+m,bb.GetBottom()+m),(bb.GetX()-m,bb.GetBottom()+m)]))
r.BooleanSubtract(letters)
parts=[]
for k in range(r.OutlineCount()):
    one=pcbnew.SHAPE_POLY_SET(); one.AddOutline(r.Outline(k))
    for h in range(r.HoleCount(k)): one.AddHole(r.Hole(k,h))
    parts.append((one.Area(),one))
parts.sort(key=lambda a:-a[0])
gnd=b.FindNet('GND')
for idx,(a,one) in enumerate(parts): addshape(one, gnd if idx==0 else None)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
pcbnew.SaveBoard(f,b)
print('tamam: gitar',ps.OutlineCount(),'harf',len(yazi),'gnd parca',len(parts))
