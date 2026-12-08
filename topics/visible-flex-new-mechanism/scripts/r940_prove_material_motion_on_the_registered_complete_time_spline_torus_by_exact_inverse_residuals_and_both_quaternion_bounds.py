"""Prove both material-motion branches for the actual positive spline atlas using exact rational evaluations."""
import hashlib
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates
from sections import signed_witness

N,M=81,73
POS_Q=10**8
PARAM_Q=2**45

def values(c,xy):
    p=(np.asarray(xy)*np.array([N,M])).T
    return np.stack([map_coordinates(v,p,order=5,mode='grid-wrap',prefilter=False)
                     for v in c.transpose(2,0,1)],axis=-1)

def inverse(c,y):
    x=y.copy();h=2e-6
    for k in range(28):
        f=x+values(c,x)[:,:2]-y
        if max(abs(f).ravel())<5e-13:return x
        J=np.eye(2)+np.stack([(values(c,x+h*d)[:,:2]-values(c,x-h*d)[:,:2])/(2*h) for d in np.eye(2)],axis=-1)
        z=np.linalg.solve(J,f[...,None])[...,0];orig=np.max(abs(f),axis=1)
        unresolved=orig>8e-14
        for a in [1.,.5,.25,.125,.0625,.03125,.015625]:
            ids=np.flatnonzero(unresolved)
            if not len(ids):break
            trial=x[ids]-a*z[ids]
            ok=np.max(abs(trial+values(c,trial)[:,:2]-y[ids]),axis=1)<orig[ids]
            good=ids[ok];x[good]=trial[ok];unresolved[good]=False
        if unresolved.any():raise ValueError('inverse world-parameter chart failed')
    raise ValueError('inverse iteration limit')

def cardinal(z,n,order=0):
    z=z*n;i=z.numerator//z.denominator;t=z-i;ans=[]
    for l in range(-2,4):
        weight=n**order*sum((-1)**j*math.comb(6,j)*(t+3-l-j)**(5-order) for j in range(4-l))/math.factorial(5-order)
        ans.append(((i+l)%n,weight))
    if sum(w for _,w in ans)!=(1 if order==0 else 0) or (order==0 and min(w for _,w in ans)<0):raise ArithmeticError('quintic partition')
    return ans

def exact_at(c,x,du=0,dv=0):
    w=cardinal(x[0],N,du);v=cardinal(x[1],M,dv)
    return [sum(b*d*F(float(c[i,j,k])) for i,b in w for j,d in v) for k in range(3)]

def det(a):
    if len(a)==1:return a[0][0]
    return sum((-1)**j*a[0][j]*det([r[:j]+r[j+1:] for r in a[1:]]) for j in range(len(a)))

def verify(a,b,weights,hand,lower):
    # Positions as integers in units POS_Q^-1. The bound is for their weighted RMS residual.
    x=[[F(int(v),POS_Q) for v in p] for p in a];y=[[F(int(v),POS_Q)*(hand if j==2 else 1) for j,v in enumerate(p)] for p in b]
    w=[F(p,sum(weights)) for p in weights]
    cx=[sum(t*p[j] for t,p in zip(w,x)) for j in range(3)];cy=[sum(t*p[j] for t,p in zip(w,y)) for j in range(3)]
    x=[[v-c for v,c in zip(p,cx)] for p in x];y=[[v-c for v,c in zip(p,cy)] for p in y]
    C=[[sum(t*p[i]*q[j] for t,p,q in zip(w,x,y)) for j in range(3)] for i in range(3)]
    tr=sum(C[j][j] for j in range(3));v=[C[1][2]-C[2][1],C[2][0]-C[0][2],C[0][1]-C[1][0]]
    K=[[tr]+v]+[[v[i]]+[C[i][j]+C[j][i]-(tr if i==j else 0) for j in range(3)] for i in range(3)]
    A=sum(t*(sum(v*v for v in p)+sum(v*v for v in q)) for t,p,q in zip(w,x,y));beta=(A-lower**2)/2
    B=[[(beta if i==j else 0)-K[i][j] for j in range(4)] for i in range(4)]
    return [det([row[:k] for row in B[:k]]) for k in (1,2,3,4)]


def inv2(ax,ay,u):
    # ax and ay are the columns.
    d=ax[0]*ay[1]-ax[1]*ay[0]
    return [(ay[1]*u[0]-ay[0]*u[1])/d,(-ax[1]*u[0]+ax[0]*u[1])/d]

def metric_witness(W,C,X,labels):
    if abs(C).max()>=2:raise ValueError('the global chart Hessian estimate requires control components below two')
    G=[]
    for w,c,x in zip(W,C,X):
        jets=np.stack([(values(w,x+1.e-6*d)-values(w,x-1.e-6*d))/(2.e-6) for d in np.eye(2)],axis=2)
        J=np.eye(2)+np.stack([(values(c,x+1.e-6*d)[:,:2]-values(c,x-1.e-6*d)[:,:2])/(2.e-6) for d in np.eye(2)],axis=2)
        T=jets@np.linalg.inv(J);G.append(T.swapaxes(1,2)@T)
    choices=[]
    for hi,lo in [(0,1),(1,0)]:
        L=np.linalg.inv(np.linalg.cholesky(G[lo]));ev,V=np.linalg.eigh(L@G[hi]@L.swapaxes(1,2))
        i=int(ev[:,-1].argmax());v=L[i].T@V[i,:,-1];v=v/sum(abs(v))
        choices.append((ev[i,-1],i,hi,[F(round(float(h)*1.e9),10**9) for h in v]))
    _,i,hi,w=max(choices);w=[h/max(F(1),sum(abs(k) for k in w)) for h in w]
    intervals=[];residuals=[]
    for t in range(2):
        x=[F(float(a)) for a in X[t][i]]
        for step in range(4):
            d=exact_at(C[t],x);res=[x[j]+d[j]-labels[i][j] for j in (0,1)]
            ax=exact_at(C[t],x,1,0);ay=exact_at(C[t],x,0,1);ax[0]+=1;ay[1]+=1
            vals=inv2(ax,ay,res);x=[F(round((a-b)*2**94),2**94) for a,b in zip(x,vals)]
        d=exact_at(C[t],x);bad=sum(abs(x[j]+d[j]-labels[i][j]) for j in (0,1))
        ax=exact_at(C[t],x,1,0);ay=exact_at(C[t],x,0,1);ax[0]+=1;ay[1]+=1
        z=inv2(ax,ay,w);wx=exact_at(W[t],x,1,0);wy=exact_at(W[t],x,0,1)
        ds=sum((z[0]*a+z[1]*b)**2 for a,b in zip(wx,wy))
        q=10**13;n=math.isqrt((ds.numerator*q*q)//ds.denominator)
        # Each component Hessian of physical world and chart is <=8*81^2 from the two coefficient differences.
        # The inverse norm is <10 and the world first differential <800 in both positions.
        err=F(3*10**11)*bad
        intervals.append((max(F(0),F(n,q)-err),F(n+1,q)+err));residuals.append(float(bad))
    ratio=(intervals[hi][0]/intervals[1-hi][1])**2
    return dict(material_index=int(i),y=[str(c) for c in labels[i]],direction=[str(c) for c in w],numerator_phase=hi,
                residuals=residuals,guaranteed_ratio_lower=float(ratio)-1e-13,
                necessary_relative_defect=float((ratio-1)/(ratio+1))-1e-13)

def main():
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    lines=[s.split() for s in (src/'continuous-chart-coverage.txt').read_text().splitlines() if s and s[0].isdigit()]
    if len(lines)!=64 or any(int(s[3])!=0 or float(s[5])<.473 or float(s[6])>4.256 for s in lines):raise ArithmeticError('all-chart certificate required')
    D=float((src/'certified-spline-radius.txt').read_text().split()[1])
    if not D<2.658001:raise ArithmeticError('initial diameter budget')
    bits=[('world-time-spline-sites.bin','31055e5b445c872dc8d88a5406c769f3d82e4dd9e2060543b35ea64547bf2e21'),
          ('registered-chart-spline-sites.bin','b2b6be436372b0fcd43c64976fc333f0bab8ea4d03b529fed30c6f1864137281')]
    fields=[]
    for f,expected in bits:
        data=(src/f).read_bytes()
        if hashlib.sha256(data).hexdigest()!=expected:raise ValueError('whole world or chart coefficients changed')
        fields.append(np.frombuffer(data,'<f8').reshape(65,N,M,3)[[0,64]])
    W,C=fields
    if abs(W).max()>=2:raise ValueError('the 800 world Lipschitz bound requires control components below two')
    labels=[(F(i*1000+379,33000),F(j*1000+379,43000)) for i in range(33) for j in range(43)]
    y=np.array(labels,float);X=[inverse(c,y) for c in C];P=[values(w,x) for w,x in zip(W,X)]
    support=[signed_witness(P[0],P[1],s) for s in (1,-1)]
    used=set(i for w in support for i in w['labels']);point={};err=F(0)
    for i in used:
        for t in range(2):
            x=[F(round(z*PARAM_Q),PARAM_Q) for z in X[t][i]];d=exact_at(C[t],x)
            residual=sum(abs(x[j]+d[j]-labels[i][j]) for j in (0,1))
            val=exact_at(W[t],x);integer=[round(z*POS_Q) for z in val]
            # degree-one global inverse Lipschitz <10 and world Lipschitz <800 in the unit-period material chart.
            eps=8000*residual+sum(abs(z-F(k,POS_Q)) for z,k in zip(val,integer));err=max(err,eps)
            point[(t,i)]=integer
    if err>=F(1,500000):raise ArithmeticError('actual attained world error too large')
    rep=dict(vertices=len(used),position_error=float(err),diameter_upper=D,chart_inverse_upper=10,world_spatial_lipschitz_upper=800,branches=[])
    for hand in (1,-1):
        best=None
        for w in support:
            ids=list(map(int,w['labels']));weights=[int(round(float(a)*10**9)) for a in w['weights']]
            x=[point[0,i] for i in ids];yy=[point[1,i] for i in ids];lo,hi=0,1600000
            while hi-lo>1:
                middle=(lo+hi)//2;M0=verify(x,yy,weights,hand,F(middle,10**6))
                if min(M0)>0:lo=middle
                else:hi=middle
            bound=F(lo,10**6)-2*err
            if best is None or float(bound)>best['lower']:
                minors=verify(x,yy,weights,hand,F(lo,10**6))
                best=dict(hand=hand,lower=float(bound),ratio_lower=float(bound/F(2658001,1000000)),
                          rational_microunits=lo,integers=weights,material_indices=ids,
                          positive_principal_minors=[float(v) for v in minors],initial=x,terminal=yy)
        rep['branches'].append(best)
    lower=min(b['ratio_lower'] for b in rep['branches'])
    after=[s.split() for s in (src/'continuous-spatial-coverage.txt').read_text().splitlines() if s.startswith('terminal_bounds')][0]
    rep['initial_upper']=D;rep['terminal_chord_lower']=float(after[-1]);rep['fixed_atlas_tensor_witness']=metric_witness(W,C,X,labels)
    print('one true material derivative at both times and its required common metric error',rep['fixed_atlas_tensor_witness'],flush=True)
    rep['hausdorff_lower']=(float(after[-1])-D)/2-1e-13
    (out/'actual-registered-spline-rigid-motion-witnesses.json').write_text(json.dumps(rep,indent=2))
    print('rigorous actual fixed spline atlas two material branches',[(w['hand'],w['lower'],w['ratio_lower'],len(w['integers'])) for w in rep['branches']],
          'world_error',rep['position_error'],'D0',D,'D1 lower',rep['terminal_chord_lower'],'physical Hausdorff lower',rep['hausdorff_lower'],flush=True)
    if lower<=.3:print('The actual mark certificate did not meet the requested threshold.')

if __name__=='__main__':main()
