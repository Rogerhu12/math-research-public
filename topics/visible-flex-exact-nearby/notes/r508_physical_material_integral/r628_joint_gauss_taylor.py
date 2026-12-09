"""Joint physical Gauss Taylor prices for the original R618 source direction."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np


UP = 1.00000001
ENERGY = 1.080154e-8
ETA = 1.85154e-12
XI = 1.349704e-8
LAMBDA = 7/2048
U = np.array([.000026409929,.000145159659])
MEAN = np.array([2.05307e-12,4.22579e-12])
D_CUT = np.array([.000712,.000128])


def majorants(row, jets):
    """Supremum of each path derivative, before the integral of the Taylor factor."""
    g = row['G']
    b = row['B']
    z,p,a,ss,sa,aa = jets[:6]*UP
    w = g['w']
    drift = ETA*g['g'] + XI*LAMBDA**2*g['shell']
    dmat = ETA*24.2*g['active'] + XI*LAMBDA*g['shell']
    g1 = dmat*g['iw']*UP
    g2 = (2502*ETA*g['active'] + XI*g['iw']**2*g['shell'])*UP
    drift *= UP
    E = np.exp(2*drift)*UP
    shift = np.expm1(2*drift)*UP
    p0,a0 = 1.54,.72
    P,A = p0+p,a0+a
    G0 = P*P+A*A
    Gm = E*G0
    Gd = 2*E*(drift*G0+P*p+A*a)
    Wd = 2*z+Gd
    dW = (2*z+shift*(p0*p0+a0*a0)+E*(2*p0*p+2*a0*a+p*p+a*a))*UP
    W = (g['W']-dW)/UP
    if W<=0: raise ValueError('unguarded positive material denominator')
    X0,M0,C0 = b['X']+.010301,b['M']+.00001801,b['C']+.00001001
    X = X0 + shift*(X0+1) + E*(ss+g1*P)
    M = M0 + shift*M0 + E*(sa+g1*A)
    C = C0 + shift*(C0+1) + E*(aa+g1*P)
    dx = E*(ss+g1*(p0+2*p)+2*drift*(X0+1+ss+g1*P))
    dm = E*(sa+g1*(a0+2*a)+2*drift*(M0+sa+g1*A))
    dc = E*(aa+g1*(p0+2*p)+2*drift*(C0+1+aa+g1*P))
    v = 2.23+z
    Km = E*(g['K']+g2)
    Kd = E*(g2+2*drift*(g['K']+g2))
    Fd = dx*C+X*dc+2*dm*M+Kd*2*v+Km*Wd
    Fm = row['F'][1]+Fd
    J = W**-1.5
    Jd = 1.5*W**-2.5*Wd
    Ap = J*(max(dx,dc)+dm)+Jd*(max(X,C)+M)
    cut = J*np.hypot(dc,dm)+Jd*np.hypot(C,M)
    beta = .5*J*Wd
    pot = w*w*E*(2*drift*(2*Km*J+3*Fm*W**-2.5)+2*Kd*J+
                  3*Km*W**-2.5*Wd+3*Fd*W**-2.5+7.5*Fm*W**-3.5*Wd)
    t0 = w*(J*(dc*P+C*p+dm*A+M*a)+Jd*(C*P+M*A))
    Lm = 2*Fm+4*Km*v+2*(X+C)+3*Fm*Gm/W
    Ld = 2*Fd+4*(Kd*v+Km*z)+2*(dx+dc)+3*(Fd*Gm/W+Fm*Gd/W+Fm*Gm*Wd/W**2)
    met = w*w*E*(J*Ld+(2*drift*J+Jd)*Lm)
    e0 = z
    e1 = min(w*np.hypot(p,a),w*w*np.hypot(*jets[6:8]))
    return (np.array([Ap,beta,pot,t0,met,cut,drift,dmat,e0,e1])*UP,W,
            max(drift,g1,g2))


def first_jet_coefficients(row,jets):
    """Bounds for (P,A,V) and their half second path derivatives in the Cartan identity."""
    geom,b=row['G'],row['B']
    w=geom['w'];iw=geom['iw'];u=geom['u']
    z,p,a,ss,st,tt=jets[:6]*UP
    drift=(ETA*geom['g']+XI*LAMBDA**2*geom['shell'])*UP
    gp=(ETA*24.2*geom['active']+XI*LAMBDA*geom['shell'])*UP
    normalized=gp*iw*UP
    def mul(x,y):
        return UP*np.array([x[0]*y[0],x[1]*y[0]+x[0]*y[1],
                            x[2]*y[0]+x[1]*y[1]+x[0]*y[2]])
    def power(t,lower,k):
        top=lower**k if k<0 else t[0]**k
        deriv=abs(k)*lower**(k-1)
        second=abs(k*(k-1))*.5*lower**(k-2)
        return UP*np.array([top,deriv*t[1],deriv*t[2]+second*t[1]**2])
    def scale(x):
        return np.exp(x)*np.array([1.,x,x*x*.5])*UP
    def affine(v,inc):
        return np.array([v+inc,inc,0.])*UP
    mat_p=affine(w*1.54,min(w*p,w*w*jets[6]))
    mat_a=affine(w*.72,min(w*a,w*w*jets[7]))
    P=mul(scale(drift),affine(1.54,p))
    A=mul(scale(drift),affine(.72,a))
    R=affine(4.46,2*z)
    C0=b['C']+.00001001;M0=b['M']+.00001801
    # The two connection terms have zero constant increment and a second
    # ordinary coefficient bounded by normalized times the matching gradient.
    du_c=np.array([normalized*(1.54+p),normalized*(1.54+2*p),normalized*p])*UP
    du_m=np.array([normalized*(.72+a),normalized*(.72+2*a),normalized*a])*UP
    C=mul(scale(2*drift),affine(C0+1,tt)+du_c)
    C[0]=(C0+np.expm1(2*drift)*(C0+1)+np.exp(2*drift)*(tt+du_c[0]))*UP
    M=mul(scale(2*drift),affine(M0,st)+du_m)
    D=R+mul(A,A);W=D+mul(P,P)
    D[0]=R[0];W[0]=R[0]
    change=(2*z+np.expm1(2*drift)*(1.54**2+.72**2)
            +np.exp(2*drift)*((3.08+p)*p+(1.44+a)*a))*UP
    lo=(geom['W']-change)/UP
    if lo<=0:raise ValueError('nonpositive Cartan denominator')
    rate=mul(power(D,lo,-1.),power(W,lo,-.5))
    iR=power(R,lo,-1.)
    pt=mul(rate,mul(mat_p,C)+mul(affine(u,gp),W))
    at=mul(rate,mul(mat_p,M)+mul(mat_a,mul(W,iR)))
    vt=mul(mul(scale(2*drift)*w*w,power(W,lo,.5)),mul(iR,iR))+mul(iR,mul(mat_p,pt)+mul(mat_a,at))
    return np.array([pt[2],at[2],vt[2]])*UP


def weighted_field(f, point, dt):
    """Bound ||f h||_2 from the point bounds and the joint global energy."""
    # The largest admissible positive allocation fills the largest f^2 first.
    # Subtracting a floating cumulative upper bound could lose admissible mass.
    # Use the dual parameter lambda and a sum of nonnegative upper bounds.
    f = np.abs(f)*UP
    a = point**2*dt*UP
    b = ENERGY**2*UP
    candidates = np.r_[0.,np.unique(f[::24]**2)]
    best = b*np.max(f)**2*UP
    for lam in candidates:
        bound = lam*b+np.dot(np.maximum(0.,f*f-lam+1e-13*np.maximum(lam,f*f)),a)
        best = min(best,bound*UP+1e-100)
    return np.sqrt(best)*UP


def evaluate(jets_file, bank_file, out):
    raw = json.loads(gzip.decompress(bank_file.read_bytes()))
    with np.load(jets_file,allow_pickle=False) as n:
        nodes,physical = n['nodes'],n['physical']
    if not np.array_equal(nodes,raw['nodes']) or physical.shape!=(4119,8):
        raise ValueError('expected complete original physical mesh')
    if np.min(physical)<0 or not np.isfinite(physical).all():
        raise ValueError('invalid physical component observation')
    if np.max(np.abs(nodes[2032:2034]-[5.244888502563817,5.2457629375173])) > 1.e-13:
        raise ValueError('different independent matching element')
    # Retain the eight separate real prices of the independent element.
    iw=.912030*UP
    h=2.172776e-11
    ha=5.256119e-9
    ht=np.sqrt(709.)*5.21238e-8*UP
    matching=np.array([h,iw*ht,iw*ha,.000718505,.000755430,.00000327936,iw**2*ht,iw**2*ha])*UP
    physical[2032]=np.minimum(physical[2032],matching)
    dt = (np.diff(nodes)+2e-13)*UP
    data = [majorants(row,x) for row,x in zip(raw['rows'],physical,strict=True)]
    coeff = np.array([t[0] for t in data]); Wmin=min(t[1] for t in data)
    Ap,Beta,Av,At,Am,Ac,G,Gp,Z,P = coeff.T
    # Price the direct local pair, or use the common H1 plus the two known
    # metric directions. The gradients and values are separate H1 coordinates.
    l2=lambda x: np.sqrt((x*x)@dt)*UP
    grad=min(l2(Ap*P+Beta*Gp),weighted_field(Ap,P,dt)+l2(Beta*Gp))*.5*UP
    value=min(l2(Av*Z+At*Gp+Am*G),weighted_field(Av,Z,dt)+l2(At*Gp+Am*G))*.5*UP
    h1=U/(3-1.003)*UP
    gamma=np.array([0.,1.236*ETA*UP])
    slope=(h1+(.0431/3+.0141/.9997)*U+(.00027/3+1.001/.9997)*MEAN+4.53*gamma)*UP
    epsilon=np.max(np.array([U,MEAN,slope,gamma]),axis=0)*UP
    if max(epsilon)>=.0002:raise ValueError('outside the two complete polar domains')
    matgrad=D_CUT*np.hypot(h1,slope)*UP
    cut=.5*1.26*np.linalg.norm(Ac[[0,-1]]*matgrad)*UP
    polar=1.26*np.linalg.norm(np.array([6.,34.])*D_CUT*epsilon**2)*UP
    cart=np.array([first_jet_coefficients(r,x) for r,x in zip(raw['rows'],physical,strict=True)])
    cg=np.sqrt((np.sum(cart[:,:2]**2,axis=1))@dt)*UP
    cv=l2(cart[:,2])
    ccut=1.26*np.linalg.norm(cart[[0,-1],0])*UP
    raw_primitive=(np.hypot(grad,value)+cut)*UP
    cartan_primitive=(np.hypot(cg,cv)+ccut)*UP
    res=dict(maxScalar=float(physical.max()),maxMetric=max(t[2] for t in data),
             minW=Wmin,completePolarDirectionalNorm=epsilon.tolist(),
             volumeGradient=grad,volumeValue=value,freeAnnularCuts=cut,
             fullPolarRows=polar,divergenceBodyWithBothCuts=raw_primitive,cartanBodyWithBothCuts=cartan_primitive,
             cartanVolumeGradient=cg,cartanVolumeValue=cv,cartanFreeCuts=ccut,
             completeWeakTaylor=(min(cartan_primitive,raw_primitive)+polar)*UP,
             inputs={fn.name:hashlib.sha256(fn.read_bytes()).hexdigest() for fn in (jets_file,bank_file)})
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/'local-gauss-directional-budgets.npz',nodes=nodes,coefficient=coeff,cartanCoefficient2=cart)
    (out/'complete-gauss-directional-budgets.json').write_text(json.dumps(res,sort_keys=True)+'\n')
    print('ACTUAL_FINITE_DIRECTION_COMPLETE_GAUSS',json.dumps(res),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('jets',type=Path)
    ap.add_argument('geometry',type=Path)
    ap.add_argument('out',type=Path)
    args=ap.parse_args()
    evaluate(args.jets,args.geometry,args.out)
