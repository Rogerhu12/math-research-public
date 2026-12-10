"""Uniform real-annular second derivative of the raw Gauss density and its weak rows."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import numpy as np

LD=np.longdouble
U=LD('1.00000001')
S=LD('1e-80')
GEOMETRY='fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
def up(x): return np.asarray(x,dtype=LD)*U+S
def down(x): return np.asarray(x,dtype=LD)/U-S
def exp_upper(x):
    if not 0<=x<=LD('.02'): raise ValueError('metric exponential range')
    term=LD(1);total=term
    for j in range(1,15):
        term=up(term*x/j);total=up(total+term)
    return up(total+2*term*x/15)


class Jet:
    """Upper bounds on the absolute value, two directional derivatives and their mixed derivative."""
    __array_priority__ = 1000
    def __init__(self,b,x=0,y=0,xy=0):self.b,self.x,self.y,self.xy=map(up,(b,x,y,xy))
    def __add__(self,o):
        if not isinstance(o,Jet):o=Jet(o)
        return Jet(self.b+o.b,self.x+o.x,self.y+o.y,self.xy+o.xy)
    __radd__=__add__
    def __mul__(self,o):
        if not isinstance(o,Jet):o=Jet(o)
        return Jet(self.b*o.b,self.x*o.b+self.b*o.x,self.y*o.b+self.b*o.y,
                   self.xy*o.b+self.x*o.y+self.y*o.x+self.b*o.xy)
    __rmul__=__mul__
    def value_bound(self,b):
        self.b=up(b)
        return self


def reciprocal(a,lower,p):
    if np.min(lower)<=0:raise ValueError('W reserve exhausted')
    top=up(lower**(-LD(p)))
    first=up(p*top/lower)
    return Jet(top,first*a.x,first*a.y,first*a.xy+(p+1)*first*a.x*a.y/lower)


def calculate(rows,radius,metric_radius,scalar_h,scalar_k):
    raw=lambda part,k:np.array([q[part][k] for q in rows],dtype=LD)
    r,s=LD(radius),LD(metric_radius)
    if min(r,s)<0:raise ValueError('negative ball')
    w=up(raw('G','w')); w2=up(w*w)
    X0=up(raw('B','X')+LD('.010301'));M0=up(raw('B','M')+LD('.00001801'))
    C0=up(raw('B','C')+LD('.00001001'));K0=up(raw('G','K'))
    W0=LD('7.2781');lower=down(raw('G','W'));F0=up([q['F'][1] for q in rows])
    p0,q0,v0=map(LD,('1.54','.72','2.23'))
    e=exp_upper(2*s)
    # exp(2s)-1 <= 2s exp(2s), including at s=0.
    change=up(2*s*e)
    da=up(change*(X0+1)+e*(r+s*(p0+r)))
    dc=up(change*(C0+1)+e*(r+s*(p0+r)))
    dm=up(change*M0+e*(r+s*(q0+r)))
    dk=up(change*K0+e*s)
    dw=up(2*r+change*(p0*p0+q0*q0)+e*(2*r*(p0+q0)+2*r*r))
    df=up(C0*da+X0*dc+da*dc+2*M0*dm+dm*dm+K0*dw+dk*(W0+dw))
    wmin=down(lower-dw)
    sh,sk=int(scalar_h),int(scalar_k);gh,gk=1-sh,1-sk
    E=Jet(e,2*e*gh,2*e*gk,4*e*gh*gk)
    H=Jet(r,sh,sk); rate=Jet(s,gh,gk)
    V=Jet(v0+r,sh,sk);P=Jet(p0+r,sh,sk);Q=Jet(q0+r,sh,sk)
    # All sums enclose the signed physical formulas; retain the centered
    # value bounds to avoid reintroducing the identity subtractions.
    X=(E*(X0+1+H+rate*P)).value_bound(X0+da)
    C=(E*(C0+1+H+rate*P)).value_bound(C0+dc)
    M=(E*(M0+H+rate*Q)).value_bound(M0+dm)
    K=(E*(K0+rate)).value_bound(K0+dk)
    W=(2*V+E*(P*P+Q*Q)).value_bound(W0+dw)
    F=(X*C+M*M+K*W).value_bound(F0+df)
    J=reciprocal(W,wmin,LD('1.5')); L=reciprocal(W,wmin,1)
    A=E*w2;N=A*J*F
    if scalar_h:
        # z_tau,z_theta,z coefficients of D_h N integrated against a test.
        # h is in the fixed anchor frame, so its coordinate derivatives
        # are bounded by w_anchor and do not vary with k.
        radial=(J*C+J*M)*w
        angular=(J*M+J*X)*w
        potential=2*(K0+rate)*w2*J+3*N*L
    else:
        # h is a pure log-metric variation with bounds (1,w_anchor,w_anchor^2).
        radial=reciprocal(W,wmin,LD('.5'))*w
        angular=Jet(0)
        potential=w2*J*(P*C+Q*M)+2*A*J*(X+C+2*K*V)+N*(1+6*V*L)
    return tuple(up(z) for z in (N.xy,radial.y,angular.y,potential.y)),wmin


def run(path,out,r,s):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=GEOMETRY:raise ValueError('different original material row table')
    data=json.loads(gzip.decompress(raw));rows=data['rows'];nodes=np.array(data['nodes'],dtype=LD)
    if len(rows)!=4119 or len(nodes)!=4120 or min(np.diff(nodes))<=0:raise ValueError('incomplete physical grid')
    width=up(np.diff(nodes));out.mkdir(exist_ok=True,parents=True)
    logs={};tables={}
    for key,sh,sk in [('scalar-scalar',True,True),('scalar-metric',True,False),('metric-metric',False,False)]:
        (val,gr,ga,gv),reserve=calculate(rows,r,s,sh,sk)
        # All weak estimates derive from one representation, used with its true
        # boundary flux. The strong value representation needs no extra flux.
        l2=up(np.sqrt(np.sum(width*val**2,dtype=LD)))
        weak=up(np.sqrt(np.sum(width*(gr**2+ga**2+gv**2),dtype=LD)))
        z=up(np.sqrt(np.sum(width**3*val**2/12,dtype=LD)))
        # The exact original bubble is (P_j-P_{j-2})/(2j-1) on [0,1].
        # Legendre orthogonality gives an L1 bound by its actual L2 norm.
        j=np.arange(2,7,dtype=LD)
        mean=up(np.r_[.5,.5,np.sqrt(1/(2*j+1)+1/(2*j-3))/(2*j-1)])
        dmean=up(np.r_[1,1,2/np.sqrt(2*j-1)])
        ns=up((width*val)[:,None]*mean)
        # Include the cell-end boundary terms if the weak identity is used
        # before the incident endpoint covectors have been assembled.
        face=np.array([1,1,0,0,0,0,0],dtype=LD)
        nw=up(gr[:,None]*(dmean+face)+(width*(1062*ga+gv))[:,None]*mean)
        zweak=up(np.sqrt(np.sum((np.sqrt(width)*gr+
                        width**LD('1.5')*(gv+1062*ga)/np.sqrt(LD(12)))**2,dtype=LD)))
        tables[key+'-seven-height-duals']=np.minimum(ns,nw)
        tables[key]=np.stack((val,gr+0*val,ga+0*val,gv+0*val),axis=1)
        logs[key]=dict(minW=float(down(reserve.min())),strongMax=float(up(val.max())),
                       strongL2=float(l2),weakBody=float(weak),zeroEndDerivativeDual=float(min(z,zweak)),
                       unrestrictedValueZeroEndDerivative=float(z),retainedWeakZeroEndDerivative=float(zweak),
                       zeroEndMethod="unrestricted value" if z<=zweak else "retained weak",
                       sevenMomentMaxima=up(np.max(np.minimum(ns,nw),axis=0)).astype(float).tolist(),
                       weakBoundaryFlux=[float(up(gr[0])),float(up(gr[-1]))])
    result=dict(geometry=GEOMETRY,cells=len(rows),scalarRadius=str(r),metricRadius=str(s),
                scale='six scalar slots and three log-metric slots in the anchor orthonormal frame',
                columns=['strong value','weak radial','weak angular','weak value'],prices=logs,
                momentDomain='Seven-moment and weak zero-end prices apply to 0..354. The strong-value columns and their zero-end price allow all angular frequencies.')
    np.savez_compressed(out/'uniform-material-source-coefficients.npz',nodes=nodes.astype(float),**{
        k:np.asarray(up(v),dtype=float) for k,v in tables.items()})
    result['tableSHA256']=hashlib.sha256((out/'uniform-material-source-coefficients.npz').read_bytes()).hexdigest()
    dest=out/'uniform-material-source-coefficients.json'
    dest.write_text(json.dumps(result,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n')
    print('UNIFORM_RAW_PHYSICAL_SOURCE',dest.read_text(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('geometry',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--scalar-radius',default='.001');p.add_argument('--metric-radius',default='.001')
    o=p.parse_args();run(o.geometry,o.out,LD(o.scalar_radius),LD(o.metric_radius))
