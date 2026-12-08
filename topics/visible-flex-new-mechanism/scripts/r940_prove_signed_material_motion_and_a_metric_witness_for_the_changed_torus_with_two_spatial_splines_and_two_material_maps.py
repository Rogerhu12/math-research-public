"""Exact endpoint motion, material derivative and coefficientwise chart and target checks for the composite torus."""
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import math
import numpy as np
from scipy.spatial.distance import pdist,squareform
import geometry as E
import marks

def exact(c,x,du=0,dv=0):
    a=marks.cardinal(x[0],c.shape[0],du);b=marks.cardinal(x[1],c.shape[1],dv)
    return [sum(s*t*F(float(c[i,j,k])) for i,s in a for j,t in b) for k in range(c.shape[2])]
def qroot(z,n=10**14):
    return F(math.isqrt((z.numerator*n*n)//z.denominator),n)
def chart_bound(C):
    z=C[:,E.NW:].reshape(E.NK,E.NU,E.NV,2)
    total=F(0)
    for axis,q in [(1,E.NU),(2,E.NV)]:
        s=np.roll(z,-1,axis=axis)
        for k in range(2):
            v=max(abs(F(float(a))-F(float(b))) for a,b in zip(z[...,k].ravel(),s[...,k].ravel()))
            total+=(q*v)**2
    return qroot(total)+F(1,10**14)
def common_spd(h):
    best=0
    for s in range(1000):
        p=F(s,1000)
        for aa,bb,cc in h.reshape(-1,3):
            a,b,c=1+F(float(aa))-p,F(float(bb)),1+F(float(cc))-p
            if min(a,c,a*c-b*b)<=0:return F(best,1000)
        best=s
    return F(best,1000)
class Endpoint:
    def __init__(self,W,P,C):
        self.W=W;self.P=P;self.V=C[:E.NW].reshape(E.NU,E.NV,3);self.C=C[E.NW:].reshape(E.NU,E.NV,2)
        self.B=2+math.ceil(float(abs(W).max()))+math.ceil(float(abs(self.V).max()))
        self.M=2+math.ceil(float(abs(P).max()))
    def inversion(self,y,x):
        target=[a+b for a,b in zip(y,exact(self.C,y))]
        x=[F(round(float(v)*2**45),2**45) for v in x]
        for _ in range(4):
            p=exact(self.P,x);u=exact(self.P,x,1,0);v=exact(self.P,x,0,1);u[0]+=1;v[1]+=1
            r=[x[i]+p[i]-target[i] for i in range(2)];delta=marks.inv2(u,v,r)
            x=[F(round((z-d)*2**96),2**96) for z,d in zip(x,delta)]
        p=exact(self.P,x);err=sum(abs(x[i]+p[i]-target[i]) for i in range(2))
        return x,err
    def position(self,y,x):
        x,e=self.inversion(y,x);f=[a+b for a,b in zip(exact(self.W,x),exact(self.V,x))]
        q=[round(v*10**9) for v in f]
        return q,10*450*self.B*e+sum(abs(a-F(b,10**9)) for a,b in zip(f,q))
    def speed(self,y,x,d):
        x,err=self.inversion(y,x);u=exact(self.C,y,1,0);v=exact(self.C,y,0,1)
        t=[d[0]*(u[k]+int(k==0))+d[1]*(v[k]+int(k==1)) for k in range(2)]
        u=exact(self.P,x,1,0);v=exact(self.P,x,0,1);u[0]+=1;v[1]+=1
        k=marks.inv2(u,v,t);u=[a+b for a,b in zip(exact(self.W,x,1,0),exact(self.V,x,1,0))]
        v=[a+b for a,b in zip(exact(self.W,x,0,1),exact(self.V,x,0,1))]
        a=qroot(sum((a*k[0]+b*k[1])**2 for a,b in zip(u,v)))
        # The two spatial first derivatives of the compound world have norm below 450B together.
        # Its second derivative and the retained chart second derivative have norms below 200000B and 200000M.
        # The retained chart inverse norm is <10, and the entire small material chart differential has norm <2.
        e=F(4*10**11*self.B*self.M)*err+F(1,10**14)
        return a-e,a+e,err

def main():
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    c=np.load(src/'actual-diameter-torus-shape-registration-and-target.npz');C=c['controls'];h=c['common_controls']
    w=E.World(src)
    for file,sha in [('world-time-spline-sites.bin','31055e5b445c872dc8d88a5406c769f3d82e4dd9e2060543b35ea64547bf2e21'),
                     ('registered-chart-spline-sites.bin','b2b6be436372b0fcd43c64976fc333f0bab8ea4d03b529fed30c6f1864137281')]:
        if hashlib.sha256((src/file).read_bytes()).hexdigest()!=sha:raise ArithmeticError('different retained map')
    cb=chart_bound(C);sb=common_spd(h)
    if cb>=1 or sb<=0:raise ArithmeticError('uniform charts and target')
    sides=[Endpoint(w.w[t],w.u[t],C[k]) for t,k in ((0,0),(64,6))]
    n,m=41,47;labels=[(F(i*1000+319,n*1000),F(j*1000+319,m*1000)) for i in range(n) for j in range(m)]
    y=np.asarray(labels,float);g=E.grid(n,m,.319)
    if np.max(abs(g.y-y))>2e-14:raise ArithmeticError('periodic material gauge')
    X=[];states=[]
    for t,k in ((0.,0),(1.,6)):
        delta=g.b[0]@C[k,E.NW:].reshape(-1,2)
        X.append(w.inverse(t,y+delta));states.append(E.Registered(w,t,C[k],g))
    P=[q.Y for q in states];G=[q.G for q in states]
    witnesses=[marks.signed_witness(P[0],P[1],k) for k in (1,-1)]
    D=squareform(pdist(P[1],metric='sqeuclidean'));a,b=map(int,np.unravel_index(np.argmax(D),D.shape))
    ids={a,b}|{int(i) for w0 in witnesses for i in w0['labels']};Q={};error=F(0)
    for t in (0,1):
        for i in ids:Q[t,i],e=sides[t].position(labels[i],X[t][i]);error=max(error,e)
    report=dict(world_position_error=float(error),small_chart_global_derivative_upper=float(cb),common_factor_min_eigen_lower=float(sb),signed=[])
    if error>F(1,10**7):raise ArithmeticError('endpoint enclosure too wide')
    # The inherited quaternion routine takes integer positions in units of POS_Q^-1.
    marks.POS_Q=10**9
    for hand in (1,-1):
        best=None
        for w0 in witnesses:
            ii=list(map(int,w0['labels']));weight=[int(round(float(z)*10**9)) for z in w0['weights']]
            xx=[Q[0,i] for i in ii];yy=[Q[1,i] for i in ii]
            lo,hi=0,1900000
            while hi-lo>1:
                mid=(lo+hi)//2
                if min(marks.verify(xx,yy,weight,hand,F(mid,10**6)))>0:lo=mid
                else:hi=mid
            lower=F(lo,10**6)-2*error
            if best is None or lower>best[0]:best=(lower,ii,weight,lo)
        report['signed'].append(dict(hand=hand,lower=float(best[0])-1e-13,labels=best[1],weights=best[2],microunits=best[3]))
    chord=qroot(sum(F(x-y,10**9)**2 for x,y in zip(Q[1,a],Q[1,b])))-2*error
    report['terminal_chord_lower']=float(chord)-1e-13;report['terminal_labels']=[a,b];choices=[]
    for hi,lo in ((0,1),(1,0)):
        L=np.linalg.inv(np.linalg.cholesky(G[lo]));val,V=np.linalg.eigh(L@G[hi]@L.swapaxes(1,2))
        i=int(np.argmax(val[:,-1]));d=L[i].T@V[i,:,-1];d/=sum(abs(d))
        choices.append((val[i,-1],i,hi,[F(int(round(z*1e9)),10**9) for z in d]))
    _,i,hi,d=max(choices);d=[v/max(1,sum(abs(j) for j in d)) for v in d]
    speed=[sides[t].speed(labels[i],X[t][i],d) for t in (0,1)]
    if min(s[0] for s in speed)<=0:raise ArithmeticError('true labeled speed')
    ratio=(speed[hi][0]/speed[1-hi][1])**2;eps=(ratio-1)/(ratio+1)
    report['tensor_witness']=dict(label=[str(k) for k in labels[i]],direction=[str(k) for k in d],phase=hi,
                                  ratio=float(ratio)-1e-13,necessary_common_tolerance=float(eps)-1e-13,
                                  residuals=[float(s[2]) for s in speed])
    (out/'rational-motion-physical-chord-and-pointwise-metric-of-the-changed-torus.json').write_text(json.dumps(report,indent=1))
    print('true composite chart and target',float(cb),float(sb),'world error',float(error),'motion',[(x['hand'],x['lower']) for x in report['signed']],
          'terminal chord',report['terminal_chord_lower'],'one material tangent',report['tensor_witness'],flush=True)
if __name__=='__main__':main()
