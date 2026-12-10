"""Directed finite-amplitude realization on both planar windows of the first cone.

All spherical length, shape, true outer-to-outer fold, marked diameter and
centroid estimates enclose an exact length root. No integration of an
approximate surface replaces the exact isometry of the cylinder fold.
"""
from pathlib import Path
from fractions import Fraction as F
import json
from mpmath import iv
iv.dps=36
OUT=Path("directed_glancing_cone_native");OUT.mkdir(exist_ok=True)
def q(x):
    h=F(x)
    return iv.mpf(h.numerator)/h.denominator
def hull(a,b):return a+(b-a)*iv.mpf([0,1])
def scaled(a,s):return a*iv.mpf([0,1])*s
def bounds(a):return [float(a.a),float(a.b)]
def ease(t):return t**3*(10-15*t+6*t*t)
def run(N,foldN):
    a=q('.94');eta=q('.07');end=iv.pi/2;gamt=q('.6')/q('2.0134')
    p=1/iv.sqrt(1+gamt**2);rin=q('1.25');rout=q('2.9561');R=rout/p
    blocks=[q(0),a,a+eta*(end-a),end]
    arcs=[];A=q(0)
    for k,(l,r) in enumerate(zip(blocks[:-1],blocks[1:])):
        n=N if k in (0,2) else N//2;h=(r-l)/n
        for i in range(n):
            h0,h1=F(i,n),F(i+1,n)
            g0,g1=(q(0),q(0)) if k==0 else ((q(1),q(1)) if k==2 else (q(ease(h0)),q(ease(h1))))
            f=hull(g0,g1);x=l+(r-l)*q(h0);y=l+(r-l)*q(h1)
            A+=f*(iv.cos(x)-iv.cos(y));arcs.append((h,f,k))
    low=q('1.00');high=q('1.04');both=hull(low,high)
    lengths=[q(0),q(0)];w=A;dw=q(0)
    for h,f,k in arcs:
        cs=iv.cos(h);sn=iv.sin(h);cb=hull(cs,q(1));sb=hull(q(0),sn)
        wb=cb*w+sb*dw+(1-cb)*f;vb=-sb*w+cb*dw+sb*f
        for j,c in enumerate([low,high]):
            lengths[j]+=4*h*iv.sqrt(1+c*c*(wb**2+vb**2))/(1+(c*wb)**2)
        w,dw=cs*w+sn*dw+(1-cs)*f,-sn*w+cs*dw+sn*f
    length0=lengths[0]-2*iv.pi*p;length1=lengths[1]-2*iv.pi*p
    AA=A*both;W=iv.sqrt(1+AA**2)
    alpha=iv.atan2(iv.sin(a),W*iv.cos(a));base=R*iv.cos(alpha);dt=R-base
    # angle=.85 integral_0^t(1-exp(-(v/.11)^2))dv; monotone by construction.
    # The full Gaussian integral yields angle_lo at each t, angle_hi=.85*t.
    rate=q('.85');smooth=q('.11');tail=iv.sqrt(iv.pi)*smooth/2
    dz=q(0);dxloss=q(0)
    for j in range(foldN):
        x0=dt*j/foldN;x1=dt*(j+1)/foldN
        lowangle=rate*max(q(0),(x0-tail).a)
        topangle=rate*x1
        # Width-safe at all five phases for the entire known positive arc.
        dz+=dt/foldN*hull(iv.sin(lowangle),iv.sin(topangle))
        dxloss+=dt/foldN*hull(1-iv.cos(lowangle),1-iv.cos(topangle))
    # A sharper maximum angle follows by integrating the Gaussian just up to .11.
    # exp(-v^2) >= 1-v^2 for 0<=v<=1.
    topangle=rate*(dt-2*smooth/3)
    graph=iv.cos(topangle)-AA*iv.sin(topangle)
    witness=2*AA*dz/W
    result=dict(N=N,foldN=foldN,lengthAtOneMinusTarget=bounds(length0),
        lengthAt104MinusTarget=bounds(length1),trueRootBracket=[1,1.04],
        trueHalfWidth=bounds(alpha),A=bounds(AA),innerDirectionMargin=bounds(base-rin/p),
        curvUpper=bounds(high*p/rin),foldCurvUpper=bounds(rate),maxTurnUpper=bounds(topangle),
        graphJacLower=bounds(graph),verticalPrimitive=bounds(dz),horizontalLoss=bounds(dxloss),
        materialWitness=bounds(witness),positive=list(map(bool,[length0>0,length1<0,base>rin/p,
        high*p/rin<q('.81'),rate<10/q('11.74'),topangle<iv.pi/2,graph>0,
        witness>q('.36')])))
    return result
def main():
    rows=[]
    for n,m in [(128,64),(512,256),(2048,512)]:
        row=run(n,m);rows.append(row);print("DIRECTED-GLANCING",json.dumps(row),flush=True)
    (OUT/"bounds.json").write_text(json.dumps(rows,indent=2))
if __name__=="__main__":main()
