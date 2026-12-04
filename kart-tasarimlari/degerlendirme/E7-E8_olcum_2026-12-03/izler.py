import sys, pcbnew
from PIL import Image, ImageDraw
H=0.2
renk={"Net-(C25-Pad1)":(0,255,0),"Net-(C25-Pad2)":(0,200,255),"Net-(TB2-Pin_1)":(255,0,255),"/V12":(255,80,80),"Net-(TB1-Pin_1)":(255,160,0),"Net-(J2-PadS)":(255,255,255)}
yol, png, out = sys.argv[1:4]
b=pcbnew.LoadBoard(yol); bb=b.GetBoardEdgesBoundingBox()
x0,y0=pcbnew.ToMM(bb.GetX())-2,pcbnew.ToMM(bb.GetY())-2
im=Image.open(png).convert("RGB"); dr=ImageDraw.Draw(im)
P=lambda v:(2*(pcbnew.ToMM(v.x)-x0)/H,2*(pcbnew.ToMM(v.y)-y0)/H)
for t in b.GetTracks():
    c=renk.get(t.GetNetname())
    if c: dr.line([P(t.GetStart()),P(t.GetEnd())],fill=c,width=5)
for f in b.GetFootprints():
    r=f.GetReference()
    if r in ("U2","C25","J2","TB1","TB2","R33","C7","C1","F1","D1","SW2","C6","C24","R27","R29","RV3"):
        x,y=P(f.GetPosition()); dr.text((x+6,y+6),r,fill=(255,255,255))
    for p in f.Pads():
        c=renk.get(p.GetNetname())
        if c: x,y=P(p.GetPosition()); dr.ellipse([x-7,y-7,x+7,y+7],outline=c,width=3)
    # Eco1 teller
for d in b.GetDrawings():
    if d.GetLayer()==pcbnew.Eco1_User and hasattr(d,"GetShape") and d.GetShape()==pcbnew.SHAPE_T_SEGMENT:
        dr.line([P(d.GetStart()),P(d.GetEnd())],fill=(0,255,255),width=3)
im.save(out)
