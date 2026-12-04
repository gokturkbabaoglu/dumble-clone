import sys,re,json
txt=open(sys.argv[1],encoding='utf-8').read()
# tiny sexpr parser
def tok(s):
    i=0;n=len(s)
    while i<n:
        c=s[i]
        if c in '()': yield c;i+=1
        elif c.isspace(): i+=1
        elif c=='"':
            j=i+1;buf=''
            while s[j]!='"':
                if s[j]=='\\': buf+=s[j+1];j+=2
                else: buf+=s[j];j+=1
            yield ('S',buf);i=j+1
        else:
            j=i
            while j<n and not s[j].isspace() and s[j] not in '()': j+=1
            yield ('A',s[i:j]);i=j
def parse(it):
    out=[]
    for t in it:
        if t=='(':out.append(parse(it))
        elif t==')':return out
        else: out.append(t[1])
    return out
tree=parse(tok(txt))[0]
def find(n,name): return [x for x in n if isinstance(x,list) and x and x[0]==name]
comps=find(find(tree,'components')[0],'comp')
C={}
for c in comps:
    d={x[0]:x[1] for x in c if isinstance(x,list) and len(x)>1 and isinstance(x[1],str)}
    ls=find(c,'libsource')[0]; lsd={x[0]:x[1] for x in ls if isinstance(x,list)}
    C[d['ref']]=dict(value=d.get('value'),fp=d.get('footprint'),part=lsd.get('lib','')+':'+lsd.get('part',''))
nets=find(find(tree,'nets')[0],'net')
N={};P={}
for n in nets:
    d={x[0]:x[1] for x in n if isinstance(x,list) and len(x)>1 and isinstance(x[1],str)}
    nodes=[]
    for nd in find(n,'node'):
        dd={x[0]:x[1] for x in nd if isinstance(x,list)}
        nodes.append((dd['ref'],dd['pin'],dd.get('pinfunction',''),dd.get('pintype','')))
        P[(dd['ref'],dd['pin'])]=(d['name'],dd.get('pinfunction',''))
    N[d['name']]=nodes
json.dump({'C':C,'N':N},open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
for r in sorted(C,key=lambda r:(re.sub(r'\d.*','',r),int(re.sub(r'\D','',r) or 0))):
    pins=sorted([(k[1],v) for k,v in P.items() if k[0]==r],key=lambda x:x[0])
    print(r,C[r]['value'],C[r]['part'],C[r]['fp'].split(':')[-1] if C[r]['fp'] else '', ' | '.join(f"{p}:{n}({f})" if f else f"{p}:{n}" for p,(n,f) in pins))
