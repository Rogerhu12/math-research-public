"""Pair the corrected physical residual with two independently selected left tests.

The nodal boundary values and both gauge components are evaluated before
absolute values. Time-model errors are paired with each actual nodal slope
and height, not with an unrestricted unit H1 function.
"""
from pathlib import Path
import json,sys
import numpy as np

root=Path(sys.argv[1]).resolve();area=root
case=int(sys.argv[2]);notes=Path(__file__).resolve().parent
base=notes/'2026-12-08-e68bc6c3-R596-centered-meridian-posterior.py'
design=base.read_text().split("scope=dict(globals(),__name__='corrected_residual'")[0]
# The bubble positive table was used for arbitrary test functions. These
# two tests are exactly nodal P1, so the table never enters their pairing.
design=design.replace("rates=np.load(area/'local-rates.npy')","rates=np.ones((19601,8))")
ctx=dict(__file__=str(base),__name__='signed_source')
exec(compile(design,str(base),'exec'),ctx)
src=ctx['src']
a=src.index("positive=np.zeros")
b=src.index("for start in range(0,N,48):",a)
src=src[:a]+"""leftTrial=np.load(next(area.rglob('left-physical-meridians.npy')))
gm=np.load(next(area.rglob('left-physical-borders.npy')))
assert leftTrial.shape==(len(grid),47,2) and gm.shape==(2,2)
center=np.zeros(2);radius=np.zeros(2);size=np.zeros(2)
""" +src[b:]
a=src.index("    def masses(zz):");b=src.index("    block=coeff",a);src=src[:a]+src[b:]
a=src.index("    h=(R[ix]-L[ix])[:,None]");b=src.index("    samples=[]",a);src=src[:a]+src[b:]
a=src.index("    sf=samples");b=src.index("sg=np.array",a)
src=src[:a]+"""    # Weak coefficients carry their own cosine integration weights.
    hs=(R[ix]-L[ix])[:,None,None];h0=(grid[i+1]-grid[i])[:,None,None]
    step=leftTrial[i+1]-leftTrial[i];wp=step/h0
    wa=leftTrial[i]+((L[ix]-grid[i])[:,None,None]/h0)*step
    wb=leftTrial[i]+((R[ix]-grid[i])[:,None,None]/h0)*step
    cp,ep=b.average(b.Ball(P.c));cq,eq=b.average(b.Ball(Q.c))
    qx,ex=b.average(b.times(b.extend(tx),b.Ball(Q.c)))
    prod=(cp*wp+cq*leftTrial[i]+qx*step)*hs
    extent=(abs(cp*wp)+abs(cq*leftTrial[i])+abs(qx*step))*hs
    wr=np.maximum(abs(wa),abs(wb))+3e-13*(abs(leftTrial[i])+abs(leftTrial[i+1]))
    er0=(abs(wp)*(ep+P.e)+abs(leftTrial[i])*eq+abs(step)*ex+wr*Q.e)*hs
    center+=prod.sum((0,1))
    radius+=er0.sum((0,1));size+=extent.sum((0,1))
""" +src[b:]
a=src.index("node,zero=measure.finish");b=src.index("g=(1-.43",a);src=src[:a]+src[b:]
a=src.index("gr=abs(")
src=src[:a]+"""v=np.array([y[0,0,0]-y[-1,0,0],g@y[anchor,:,0]])
target=v-expected
center+=np.sum(bound[:,:,None]*leftTrial[[0,-1]],axis=(0,1))+target@gm
size+=np.sum(abs(bound[:,:,None]*leftTrial[[0,-1]]),axis=(0,1))+abs(target)@abs(gm)
radius+=(np.array([abs(bd[0,0])+abs(bd[1,0]),abs(g)@abs(y[anchor,:,0])])*2e-13+1e-30)@abs(gm)
sd=np.sqrt(nu*np.sqrt(omega))
for k,of,mf in [(0,.000088312,8.147e-8),(1,.000016163,1.235e-9)]:
    v=leftTrial[0 if k==0 else -1]
    wn=np.linalg.norm(v*sd[:,None],axis=0)*(1+1e-11)+1e-160
    radius+=abs(v).T@er[k]+wn*(of*upper_norm(bd[k,1:]*sd[1:])+mf*abs(bd[k,0])+1e-25)
    if k:radius+=wn*(1.71713e-8*abs(eta))
h=np.diff(grid)[:,None,None];dw=np.diff(leftTrial,axis=0)
norm=np.sqrt(np.sum(nu[None,:,None]*(dw*dw/h+h*omega[None,:,None]*((.5*(leftTrial[1:]+leftTrial[:-1]))**2+dw*dw/12)),axis=(0,1)))
radius+=4.283e-8*abs(raw[-2])*norm
radius=(radius+8e-11*size)*(1+8e-10)+1e-80
print('R596_SIGNED_TWO_LEFT_SOURCE',json.dumps(dict(case=case,center=center.tolist(),radius=radius.tolist(),
    scope='reference residual at the corrected Bernstein coefficient, including both raw cuts and two gauge reactions')),flush=True)
"""
sc=dict(ctx,__file__=str(notes/'2026-12-07-e68bc6c3-R580-material47-response-certification.py'))
assembled=area/'two-left-assembled.py'
assembled.write_text(src)
exec(compile(src,str(assembled),'exec'),sc)
