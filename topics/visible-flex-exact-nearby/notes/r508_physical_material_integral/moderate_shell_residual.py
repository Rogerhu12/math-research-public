"""Budget the complete physical nonlinear load for both simultaneous locks."""
import math,json,os
import moderate_shell_lock as g
from moderate_shell_lock import Ball,E,PI,AF,Z,R,H,L,EW,N
from r508_material_scalar import root_table
import numpy as np
from r508_material_scalar import AngleField
moments=os.environ.get("R540_MOMENTS")=="1"
if moments:
    AF=AngleField(Z,N,arcs=False)
    # The strip proof is for the selected complete rectangle.
    g.controls=(7.76e-7,7.439e-6)
c,s=root_table(N)
a=Ball(.43)
den=1+a*a+2*a*c
cx=((1+a*a)*c+2*a)/den
sx=(1-a*a)*s/den
sets=[
    [2.084810476073277,-.21652544470742024,.01112847350650719,.004986358903710523],
    [2.084810944658081,-.21652675625225987,.011124854198601803,.004986294624008643,-.0014261575307741975,-.0004134729375787314,-8.101863530654725e-06,.00017590592239492635]]
def angular_shape(cf):
    co,si=Ball(1.),Ball(0.)
    A,Ad,Add=Ball(cf[0]),Ball(0.),Ball(0.)
    for j,h in enumerate(cf[1:],1):
        co,si=co*cx-si*sx,si*cx+co*sx
        # x=3theta and dx/dy=1/jac. Each sample prices its whole closed cell.
        rad=0.0 if moments else (PI*j/(N*AF.jac)).hull()[1]
        C=co+Ball(0.,rad); S=si+Ball(0.,rad)
        A+=h*C;Ad-=3*j*h*S;Add-=9*j*j*h*C
    return A,Ad,Add
shapes=[angular_shape(c) for c in sets]
assert not moments or N>=2048
def l2(z):
    # Both squared analytic continuations have trapezoidal alias below 1e-15.
    return np.sqrt(max(0.,g.upper((z*z/AF.jac).sum()/N))+1e-15)*(1+1e-13)
# Actual material cosine coefficients, in the unweighted physical circle norm.
basis=[angular_shape([0.]*j+[1.])[0] for j in range(1,8)]
def projection_norm(alpha,m):
    d=alpha/AF.jac
    cs=[(d*c).sum()/N for c in basis[:m]]
    a0=d.sum()/N
    return Ball(np.sqrt(((g.mag(a0)+1e-15)**2+sum(2*(g.mag(v)+1e-15)**2 for v in cs))*(1+1e-12))+1e-30)

left=g.lower(R)-H*(max(g.design)+4*L+EW)-2e-14
right=g.upper(R)-H*min(g.design)+2e-14
edges=sorted(set([left,right,*[t for t in Z.times if left<t<right],
                  *np.linspace(left,right,801)]))
results=[{} for _ in sets]
def maximum(di,name,z):
    di[name]=max(di.get(name,0.),g.mag(z))
for l,r in zip(edges,edges[1:]):
    lr=E(l,r);i=int(np.searchsorted(Z.times,(l+r)/2)-1)
    assert Z.times[i]<=l<=r<=Z.times[i+1]
    (v,a,aa),(p,pa,paa),(q,_,_)=g.finite_fields(AF,i,lr)
    u,k,kp,w=g.metric(None,lr);w2=w*w;K=k/w2
    W=2*v-(p*p+a*a)/w2
    C=(aa+u*p)/w2-1;M=(pa-u*a)/w2;S=(q-u*p)/w2-1
    F=S*C-M*M-K*W
    Wt=2*p-2*(p*q+a*pa)/w2+2*u*(p*p+a*a)/w2
    Ct=(paa-k*p+u*q)/w2-2*u*(C+1)
    weight=(W*W.sqrt()).recip()
    for di,(A,Ad,Add) in zip(results,shapes):
        alpha=(W+A*C)*weight
        beta=((A*u+p)*(S-C)-2*M*(Ad-a)+2*K*p*A+3*F*p*A/W)*weight
        WG=2*A-2*Ad*a/w2+2*(2*v-W)
        G=(S*Add+2*M*u*Ad+w2*(-2*C*(S+1)-2*S*(C+1)+4*M*M+2*K*W-K*WG+F*(2-1.5*WG/W)))*weight
        at=(A*Ct-(.5+1.5*A*C/W)*Wt)*weight
        di['wmin']=min(di.get('wmin',10.),g.lower(w))
        di['Dmin']=min(di.get('Dmin',10.),g.lower(-C*weight))
        di['directionalWmin']=min(di.get('directionalWmin',10.),g.lower(W))
        mx=3 if di is results[0] else 7
        di['projectionAlpha']=max(di.get('projectionAlpha',0.),g.upper(projection_norm(alpha,mx)))
        di['Wmin']=min(di.get('Wmin',10.),g.lower(W))
        if moments:
            for key,z in [('alphaL2',alpha),('betaL2',beta),('GL2',G),('betaMinusAlphaTauL2',beta-at)]:
                di[key]=max(di.get(key,0.),l2(z))
        for key,z in [('S',S),('C',C),('M',M),('v',v),('p',p),('a',a),('alpha',alpha),('beta',beta),('G',G),('betaMinusAlphaTau',beta-at)]:
            maximum(di,key,z)
for m,di,x,y in zip((3,7),results,(4.752e-7,7.737e-7),(4.515e-6,7.439e-6)):
    amp=(x+y)*(1+1e-12); suffix='L2' if moments else ''
    A=di['alpha'+suffix]; G=di['G'+suffix]; B=di['beta'+suffix]
    di.update(m=m,leaves=len(edges)-1,supportLength=right-left,
        shellWeak=(1+1e-12)*amp*(A*math.sqrt(4*H**3*L**3/3)+1.000000001*(di['betaMinusAlphaTau'+suffix]*2*H**2*L**2+G*2*H**3*L**3)),
        shellStrongWeighted=(1+1e-12)*amp*(A+B*H*L+G*H**2*L**2))
    if moments:
        di={k:v for k,v in di.items() if k.endswith('L2') or k in ('m','leaves','projectionAlpha','shellWeak','shellStrongWeighted')}
    print(json.dumps(di),flush=True)
