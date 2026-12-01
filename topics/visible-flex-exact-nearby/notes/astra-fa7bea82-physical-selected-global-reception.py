"""Selected-Lambda physical reception with zero through seven original finite border coordinates."""
from fractions import Fraction
from hashlib import sha256
from math import inf, nextafter
from pathlib import Path
import json, sys
from flint import arb, ctx

model,p271,p293,p297,inf297,p318,p316=map(Path,sys.argv[1:8])
def paid(path,digest):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==digest
    return raw
r=json.loads(paid(p293,'3f3919386aac13dbb2163177046df265d32e47a48656f7356ca161005e9f6421'))
finite=json.loads(paid(p297,'bc03f4e984a83321c53ba00b410ba0a06dfb614259fe0943017d2c38b0c708da').splitlines()[-1])
oldinf=json.loads(paid(inf297,'773726c4cf21ea0f2914d6b995c81d2ac5a3601d89ac870d5d6c2e6bb46526b0').splitlines()[-1])
newinf=json.loads(paid(p318,'4465a3e6641669ce1e3b15ac37b4d0c3589b852e8a8d60939a05f250f7334a26'))
sel=paid(p316,'21f31b67fbadaa39b3c547d3031ea0dd7e8f51545fd77b0602c81a876c1365b1').decode().splitlines()
assert sel[1]=='complete selected count 3073'
src=paid(model,'89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6')
old=sys.argv[:];sys.argv[1]=str(p271);ns={'__file__':str(model)}
exec(compile(src[:src.index(b'cuts = [97,')],str(model),'exec'),ns);sys.argv[:]=old
q=ns['exact'];up=ns['upper'];ng=q(sel[-1].split()[-1]);oldlambda=q('10.611');ratio=ng/oldlambda
assert ng<q('1.374329')
axes=r['signed_original_axis_order']; rem7=set(axes[7:]); coeff={}
for j in axes:
    n=arb(4*j);v=ns['nu']/n
    sn,cs=(ns['pi']*ns['rho']*j+v.atan()-ns['pi']/4).sin_cos()
    coeff[j]=1/(n*(1+v*v).sqrt()*abs(sn+ns['signed_shear'](j)*cs))
def moments(indices,lower):
    results=[]
    for theta in (Fraction(1,2),Fraction(5,6)):
        t=q(theta); cuts=[q(Fraction(1,32))/arb(388)**t,q('1.275676')**(1-t)*q('.000009199229')**t]
        cuts.extend(coeff[j]/arb(4*j)**t for j in indices)
        if lower:results.append(max(v.lower() for v in cuts))
        else:results.append(max(v.upper() for v in cuts))
    return results
lo=moments(rem7,True);b7=list(map(q,r['bounds']['7']))
table={}
for d in range(8):
    bd=list(map(q,r['bounds'][str(d)]));rest=set(axes[d:]);hi=moments(rest,False)
    chi=arb(1) if d==7 else max(arb(1),*(a/b for a,b in zip(hi,lo)))
    rel=max(arb(1),bd[3]/b7[3],bd[4]/b7[4])
    tail=sum((q(finite['finite'][k]) for k in (1,3,4)),arb(0))
    d297=q('.186983208')*chi+tail*rel+q(oldinf['total'])
    odd=q('407.816749')*q('1.008186')*ng*q('.571')*q('4.394308')*(bd[3]*bd[4]).sqrt()
    even=q('694.174901')*q('1.008186')*ng*q('.571')*q('7.83')*bd[4]
    root=odd+even+q('4.352e-20')
    collar=ratio*(bd[0]+q('.018475156'))
    seams=ratio*q('.000001739619')
    r297=ratio*d297; exterior=ratio*q(newinf['revised_R307']['0'])
    known=q('.468285598')+root+seams+collar+r297+exterior
    table[d]=[up(v) for v in (chi,rel,root,seams,collar,r297,exterior,known)]
print(json.dumps(dict(fields=['diagonal factor 297','other factor 297','complete root','all original seams',
    'entire root collar','rest of 2549','infinity of 2548','known high operator'],selected=up(ng),lambda_ratio=up(ratio),
    retained=axes[:7],table=table),separators=(',',':')))
