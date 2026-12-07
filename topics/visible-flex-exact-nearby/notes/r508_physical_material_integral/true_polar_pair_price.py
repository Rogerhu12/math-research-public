"""Final two-by-two true cap pairing for both R540 locks."""
import hashlib,json,struct,sys
from decimal import Decimal as D
from pathlib import Path
from matched_critical_comparison import match

def digest(a):
    b=[a['side'],a['mid'],a['midA'],a['midK']]
    for key in ('strong','weak'):
        for v in a[key]:
            b.extend([v['weight'],v['fullGain'],v['tail']]);b.extend(n for n,_ in v['bands'])
    return hashlib.sha256(b''.join(struct.pack('<d',z) for z in b)).hexdigest()

def price(a,b):
    s=list(map(D,['.00260821','.00362170']));n=list(map(D,['.00188200','.00207145']))
    ys=list(map(D,['.262','.373']));yn=list(map(D,['.745','.913']))
    t=match(a,b)
    if D.from_float(t['all'])>=D('85.826'):raise ValueError('critical price')
    known=[('.272846161','.281647668'),('-.000930768','.010671465'),('-.003743764','.013498303'),('.024190801','.043857713')]
    mid=[];bnd=[];dd=[]
    for j,(lo,hi) in enumerate(known):
        i,k=divmod(j,2)
        fee=s[i]*yn[k]+ys[i]*n[k]+D('85.826')*s[i]*n[k]
        L=(D(lo)-fee).quantize(D('1e-8'),rounding='ROUND_FLOOR')
        R=(D(hi)+fee).quantize(D('1e-8'),rounding='ROUND_CEILING')
        mid.append([L,R]);bnd.append(str(fee));dd.append(str(D('85.826')*s[i]*n[k]))
    def product(i,k):return [u*v for u in mid[i] for v in mid[k]]
    x,y=product(0,3),product(1,2)
    return dict(run=47772187701,jobs=[146471003202,146471003466],strongPolarRun=47763855739,
      inputDigests=[digest(a),digest(b)],completeT12=t['all'],highBoth=t['highBoth'],
      midK=[a['midK'],b['midK']],midA=[a['midA'],b['midA']],
      doubleDefect=dd,allThreeDefects=bnd,actualRawPair=[[str(x) for x in v] for v in mid],
      determinant=[str(min(x)-max(y)),str(max(x)-min(y))])
if __name__=='__main__':
    a,b=[json.loads(Path(f).read_text()) for f in sys.argv[1:]]
    print(json.dumps(price(a,b),indent=2))
