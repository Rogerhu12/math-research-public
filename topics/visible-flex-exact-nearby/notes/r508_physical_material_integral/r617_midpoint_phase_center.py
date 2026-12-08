"""First coefficients and a real uniform defect of the signed midpoint comparison."""
import ast
import hashlib
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from material_terminal_directed import roots
from r508_material_scalar import Ball, dot_matrix

NEGATIVE_CHART = "d3cd50b4da1bb4b886fbec59c02adcc21055b4b4b2ddcee01c73602ec1407186"
CLOCK = "86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8"
STATE = "27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203"
PI = Ball.endpoints(3.1415926535897927,3.141592653589794)
ALPHA = (-1114+3*Ball(3.).sqrt())/1693
N = 32768
HARMONICS = 64
TWIDDLES = roots(N)
EPS = 2.0**-48


def at_angle(x):
    j = np.rint(np.asarray(x.c)*(N/(2*np.pi))).astype('int64')
    t = x - 2*PI*Ball(j)/N
    a = TWIDDLES[j % N]
    c,s = Ball(a.real,EPS), Ball(a.imag,EPS)
    e = .5*t.mag()**2*(1+EPS)
    tc = Ball(1.,e)
    ts = Ball(t.c,t.r+t.mag()**3*(1+EPS))
    return c*tc-s*ts, s*tc+c*ts


def angles(x,n):
    dx = Ball(np.arange(n)[:,None],0)*Ball(x.c[None,:],np.broadcast_to(x.r,x.c.shape)[None,:])
    return at_angle(dx)


def eval_pair(cc,ss,x,identity=False):
    c,s=angles(x,len(cc.c))
    n=Ball(np.arange(len(cc.c)))
    value=dot_matrix(cc,c)+dot_matrix(ss,s)
    slope=dot_matrix(n*ss,c)-dot_matrix(n*cc,s)
    return (value+x,slope+1.) if identity else (value,slope)


def midpoint_chart_coefficients(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=NEGATIVE_CHART:
        raise ValueError("different two-foot chart")
    with np.load(path,allow_pickle=False) as f:
        xs=f["nodes"]
        tm=(Fraction("4.671418214845624")+Fraction("6.230920331077978"))/2
        i=int(np.searchsorted(xs,float(tm)))-1
        s0,s1=map(Fraction.from_float,map(float,xs[i:i+2]))
        h=s1-s0
        v=(tm-s0)/h
        if not 0<v<1: raise ValueError("missing midpoint")
        a=(1-v)**2*(1+2*v)
        b=v**2*(3-2*v)
        factors=[a,b,h*v*(1-v)**2,-h*v*v*(1-v)]
        arrays=[f["p"][i],f["p"][i+1],f["l"][i],f["r"][i]]
        def weights(imag):
            vals=[z.imag if imag else z.real for z in arrays]
            out=Ball(0.)
            for weight,z in zip(factors,vals):
                w=float(weight)
                out=out+Ball(w,abs(w)*EPS)*Ball(z)
            mul=np.full(len(out.c),-2. if imag else 2.)
            mul[0]=0. if imag else 1.
            return out*Ball(mul)
        return weights(False),weights(True)


def midpoint_data(notes):
    file=notes/"2026-12-07-e68bc6c3-amplitude-locked-midpoint-phase.py"
    specs={}
    for node in ast.parse(file.read_text()).body:
        if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
            label=node.targets[0].id
            if label in ("RE","IM"):
                specs[label]=np.asarray(ast.literal_eval(node.value),dtype=np.int64)
    if sorted(specs)!=["IM","RE"] or len(specs["RE"])!=33: raise ValueError("missing R524 model")
    a,b=specs["RE"].copy()*2,-2*specs["IM"]
    a[0]//=2
    ref=Ball(a)/1e9,Ball(b)/1e9
    data=json.loads((notes/"2026-12-06-e68bc6c3-amplitude-anchored-physical-foot-receipt.json").read_text())
    if data["stateSha256"]!=STATE or data["timesSha256"]!=CLOCK: raise ValueError("wrong northern label")
    s=Ball(np.r_[0.,data["phase"]["physicalOutputLabel"]])*3.
    return ref,(Ball(np.zeros(len(s.c))),s)


def observations(chart,ref,label,offset,arc):
    ids=np.arange(offset,min(N,offset+128))
    x=2*PI*Ball(ids)/N
    x=Ball(x.c,x.r+(3.141593/N if arc else 0.))
    g,gx=eval_pair(*chart,x,True)
    u,hp=eval_pair(*label,g,True)
    D,_=eval_pair(*ref,x)
    jac=hp*gx
    if np.any(jac.c-jac.r<=0): raise ValueError("midpoint transport lost orientation")
    return u-PI*ALPHA,jac,D


def main(chart_file,notes,roots_file,dest):
    chart=midpoint_chart_coefficients(chart_file)
    ref,label=midpoint_data(notes)
    re=np.zeros(HARMONICS+1)
    im=re.copy()
    # These binary64 numbers define comparison polynomials. Their uniform
    # validity is settled below on closed arcs independently of the quadrature.
    for i in range(0,N,128):
        u,j,d=observations(chart,ref,label,i,False)
        c,s=angles(u,HARMONICS+1)
        re+=(c.c@d.c)/N
        im-=(s.c@d.c)/N
    cc,ss=2*re,-2*im
    cc[0]=re[0];ss[0]=0.
    cf=(Ball(cc),Ball(ss))
    error=0.;m=math.inf;M=qd=bodymax=0.
    for i in range(0,N,128):
        u,j,d=observations(chart,ref,label,i,True)
        v,vp=eval_pair(*cf,u)
        error=max(error,float(np.max((d/j-v).mag())))
        qd=max(qd,float(np.max(vp.mag())))
        bodymax=max(bodymax,float(np.max((d/j).mag())))
        m=min(m,float(np.min(j.c-j.r)))
        M=max(M,float(np.max(j.c+j.r)))
    # For the paired first symbol q/reflection only the even midpoint
    # certificate is required after the odd density and southern face gauge.
    # The even reference cos coefficients are cc[j]; a_j =
    # cc[j]*(1+e^{ij omega})/6. A real sine gauge has g_n =
    # i cc[n] cot(pi*n*alpha)/6 at positive n.
    k=np.arange(1,HARMONICS+1)
    c,s=at_angle(PI*ALPHA*Ball(k))
    s_abs=np.abs(s.c)-s.r
    if np.min(s_abs)<=0: raise ValueError("small divisor enclosure hit zero")
    size=np.sum(np.abs(cc[1:])*(np.abs(c.c)+c.r)/s_abs)/3
    out=dict(degree=HARMONICS,mesh=N,cosine=cc.tolist(),sine=ss.tolist(),
             comparisonMean=float(cc[0]),realUniformResidual=error*(1+1e-10)+1e-12,
             coordinateSlopeLower=m-1e-12,coordinateSlopeUpper=M+1e-12,
             modelDerivativeUpper=qd*(1+1e-10)+1e-12,
             bodyModelUpper=bodymax*(1+1e-10)+1e-12,
             finiteEvenGaugeNorm=float(size)*(1+1e-10)+1e-12,
             rawChartSHA256=NEGATIVE_CHART)
    root_data=json.loads(roots_file.read_text())
    bounds=[]
    for rows in root_data:
        if min(r['l'] for r in rows)>1e-13 or max(r['r'] for r in rows)<.000900000001:
            raise ValueError("incomplete aligned root collar")
        a=np.array([r['jet'] for r in rows],dtype=float)
        if a.shape[1:]!=(4,3) or np.min(a)<0: raise ValueError("invalid real jets")
        bounds.append(a.max(axis=0)[:3].tolist())
    if len(bounds)!=2: raise ValueError("missing root")
    out["alignedPhysicalRootJets"]=bounds
    out["rootJetSHA256"]=hashlib.sha256(roots_file.read_bytes()).hexdigest()
    dest.write_text(json.dumps(out,separators=(",",":"))+"\n")
    print("R617_MIDPOINT_CENTER",json.dumps({k:v for k,v in out.items() if not isinstance(v,list)}),
          hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)


if __name__=="__main__":
    main(*(Path(s) for s in sys.argv[1:]))
