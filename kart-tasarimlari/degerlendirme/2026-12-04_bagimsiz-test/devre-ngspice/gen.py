# KiCad netlist.net (kicad.json) -> ngspice netlist. Bagimsiz: Micro-Cap dosyasini kullanmaz.
import json,re,sys,os
D=os.path.dirname(os.path.abspath(__file__))
K=json.load(open(D+'/kicad.json'))
def nn(n):
    if n=='GND': return '0'
    n=n.replace('Net-(','').replace(')','').replace('+)','P').strip('/')
    if n.endswith('--'): n=n[:-2]+'_INM'
    elif n.endswith('-+'): n=n[:-2]+'_INP'
    return re.sub(r'[^A-Za-z0-9_]','_',n)
pinnet={}
_seen={}
for net,nodes in K['N'].items():
    m=nn(net); assert _seen.setdefault(m,net)==net,(m,net)
    for ref,pin,f,t in nodes: pinnet[(ref,pin)]=m
def val(s):
    s=s.replace('µ','u').replace('Ω','').lstrip('B').replace('K','k')
    m=re.match(r'^([\d.]+)([pnumkM]?)',s)
    mult={'':1,'p':1e-12,'n':1e-9,'u':1e-6,'m':1e-3,'k':1e3,'M':1e6}[m.group(2)]
    return float(m.group(1))*mult
def build(gain=0.5,isf=0.5,vol=0.5,drive=0.5,sw=0,rsrc=3450,vs=12.0,rs_src=0.0,hp=False,rhp=32,
          src='VGIT IN 0 DC 0 AC 1',jfet='BF245B_DS',extra='',c23=None,rspk=4.0,load_override=None,r5=None,ov=None):
    ov=ov or {}
    L=['* KiCad netlist -> ngspice (gen.py)','.include '+D+'/models.lib']
    P=lambda r,p: pinnet[(r,p)]
    for r,c in sorted(K['C'].items()):
        part=c['part'];v=c['value']
        if r.startswith('MH') or r.startswith('P'): continue
        if part in('Device:R',):
            x=val(v)
            if r=='R5' and r5: x=r5
            x=ov.get(r,x)
            L.append(f'{r} {P(r,"1")} {P(r,"2")} {x:g}')
        elif part in('Device:C','Device:C_Polarized'):
            x=val(v)
            if r=='C23' and c23: x=c23
            x=ov.get(r,x)
            L.append(f'{r} {P(r,"1")} {P(r,"2")} {x:g}')
        elif r=='RV1': a=val(v.split()[1]); L+= [f'RV1a {P(r,"3")} {P(r,"2")} {a*(1-gain)+10:g}',f'RV1b {P(r,"2")} {P(r,"1")} {a*gain+10:g}']
        elif r=='RV2': a=val(v.split()[1]); L+= [f'RV2a {P(r,"1")} {P(r,"2")} {a*isf+10:g}',f'RV2b {P(r,"2")} {P(r,"3")} {a*(1-isf)+10:g}']
        elif r=='RV3': a=val(v.split()[1]); L+= [f'RV3a {P(r,"3")} {P(r,"2")} {a*(1-vol)+10:g}',f'RV3b {P(r,"2")} {P(r,"1")} {a*vol+10:g}']
        elif r=='RV4':
            a=val(v.split()[1]); assert P(r,'1')==P(r,'2')=='0'
            L.append(f'RV4 {P(r,"3")} {P(r,"2")} {a*(1-drive)+1e-3:g}')  # 3-2 arasi; CW -> azalir
        elif r=='TR1': assert P(r,'2')==P(r,'3')=='0'; L.append(f'RTR1 {P(r,"1")} 0 {rsrc:g}')
        elif r=='Q1': L.append(f'J1Q {P(r,"3")} {P(r,"1")} {P(r,"2")} {jfet}')  # D G S
        elif r=='U1':
            # LM386EE: inn inp byp g1 g8 out vs gn4  <- pins 2 3 7 1 8 5 6 4
            L.append('XU1 '+' '.join(P('U1',p) for p in ['2','3','7','1','8','5','6','4'])+' LM386EE')
        elif r=='U2':
            L.append(f'XU2 {P("U2","1")} {P("U2","2")} 0 U2OUT_i U2VS_i TDA2003_DS')
            L.append(f'VAMO U2OUT_i {P("U2","4")} 0'); L.append(f'VAMS {P("U2","5")} U2VS_i 0'); assert P('U2','3')=='0'
        elif r=='D1': L.append(f'D1 {P(r,"2")} {P(r,"1")} D1N5822')
        elif r=='D2': L.append(f'D2 {P(r,"2")} {P(r,"1")} DLEDY')
        elif r=='F1': L.append(f'RF1 {P(r,"1")} {P(r,"2")} 0.1')  # 1 A sigorta soguk direnci ~0.1 ohm (yaklasik)
        elif r=='TB1': L.append(f'VSUP {P(r,"1")}_s {P(r,"2")} DC {vs}'); L.append(f'RSUP {P(r,"1")}_s {P(r,"1")} {rs_src+1e-3:g}')
        elif r=='TB2':
            if load_override: L.append(load_override.format(spk=P(r,'1')))
            else: L.append(f'RSPK {P(r,"1")} {P(r,"2")} {rspk}')
        elif r=='J1':
            L.append(src.replace('IN ',P('J1','T')+' ',1))  # fis takili: T-TN acik
        elif r=='J2':
            if hp: L.append(f'RHP {P(r,"T")} {P(r,"S")} {rhp}')
            else: L.append(f'RJ2TN {P(r,"T")} {P(r,"TN")} 0.02')
        elif r in('SW1',): pass
        else: L.append(f'* ?? {r} {part} {v}')
    # anahtarlar (kablo): guc anahtari P4-P5 kapali; SW1 ortak=P2
    L.append(f'RPWR {P("P4","1")} {P("P5","1")} 0.02')
    if sw==1: L.append(f'RSW1 {P("P2","1")} {P("P1","1")} 0.05')
    if sw==-1: L.append(f'RSW1 {P("P2","1")} {P("P3","1")} 0.05')
    L.append(f'RFL1 {P("P1","1")} 0 1G'); L.append(f'RFL3 {P("P3","1")} 0 1G')
    L.append('.nodeset v(V12)=11.77 v(V2)=11.24 v(V3)=10.68 v(C25_Pad1)=5.64 v(C14_Pad1)=5.65 v(Q1_D)=6.9 v(Q1_S)=1.93')
    L.append(extra); return '\n'.join(L)
if __name__=='__main__': print(build())
