"""Discard only the selected finite positive graph-error columns, keeping the whole joined negative trial."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys,json,struct
from flint import arb,ctx
ctx.prec=192
def A(x):
    z=F(x);return arb(z.numerator)/z.denominator
def up(x):
    return F(int((x.upper()*2**120).ceil().unique_fmpz()),2**120)
p,anc=map(Path,sys.argv[1:3])
s=p.read_bytes();assert sha256(s).hexdigest()=='cfb04e8352dbf6ea44f1509f594b2dbfd7e76f66fb7e70624d7d928164e1854d'
d=json.loads(s);cubes=[]
for lab,dig in [('lower','eab7884711212b1ef70adae892b3f0ff6b0371d74e35e8fd6bb47f1c5ee928f2'),('upper','1fab7277cb62337129044ceb2eea247b88faea812e067433c437714439e15e47')]:
    b=(anc/('common_root_'+lab+'_192')/'0.bin').read_bytes();assert len(b)==394240 and sha256(b).hexdigest()==dig
    cubes.append(list(struct.iter_unpack('<128d',b)))
G=[]
for a,b in zip(*cubes):
    G.append([A(x).union(A(y)) for x,y in zip(a[96:],b[96:])])
assert all(x==0 for row in G[193:289] for x in row)
for cut in [100,102,103,104,105,106,107,108,109,110,112,116]:
    norm=arb(0);individual=[];Sg=[]
    for j in range(97,101):
        t=[A(a).union(A(b)) for a,b in d[str(j)]['t97_192'][:32]];t[:cut-96]=[arb(0)]*(cut-96)
        T=sum((4*A(l))**A(F(-1,3))*abs(z).upper()**2 for l,z in enumerate(t,97)).sqrt()
        tsub=t[cut-96:];C=[sum(x*y for x,y in zip(row[cut-96:],tsub)) for row in G]
        B=sum(abs(C[l-1]).upper()**2*(1+16*A(l)**2)**A(F(-2,3)) for l in range(1,97))+abs(C[192]).upper()**2
        for l in range(97,193):
            m=4*A(l);v=C[192+l];tt=t[l-97] if l<=128 else 0
            g=(v-tt/2)*m**A(F(-1,6))
            hw=m**A(F(-1,3))*(1+m*m)**A(F(-2,3))+m**A(F(1,3))/(1+m*m)
            B+=hw*abs(g).upper()**2
        S=(1+16*A(j)**2)**A(F(2,3))
        eta=S*A('15.85')*(A('1.938748')*T/arb(2).sqrt()+B.sqrt())
        norm+=eta.upper()**2;individual.append(str(up(eta)));Sg.append(str(up(S*A('15.85')*B.sqrt())))
    z=A('1.019')*norm.sqrt()
    print(json.dumps(dict(cut=cut,original_joint=str(up(z)),actual_cube_components=Sg,individual=individual),sort_keys=True),flush=True)
