"""Change an interior metric annulus while matching both physical mirror modes.

A finite logarithmic-radius annulus replaces part of the straight cone. Its
true slope is multiplied by a positive exponential with two independent
smooth-at-the-seams pulses. A surviving straight subannulus still allows
analytic elimination of its length for the two physical Jacobi boundary rows.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from hermite_mirror_waist import Model,JOIN,linear_ramp
from hermite_mirror_cubic_jets import Background,XB
from hermite_mirror_multiple_jets import Assembly,series

OUT=Path("detuning_native")
OUT.mkdir(exist_ok=True)
Y=.41
RIN=np.exp(JOIN)
ROUT=RIN*np.exp(Y)
HH=.45
WIDTH=1.25
EASE=.06
CYL=.12
JJ=np.array([2.,5.])
modes=[2,3,4,5,7,10]


def bell(t):
    if t<=0 or t>=1:return 0.,0.
    a=256.*(t*(1-t))**4
    return a,a*4*(1-2*t)/(t*(1-t))


class Pulse:
    def __init__(self,x,y):
        self.x=x;self.y=y
        def fun(t,z):
            pp=self.log(t)[1];h=z[:4].reshape(2,2);v=z[4:].reshape(2,2)
            return np.r_[v.ravel(),((1-pp)*v+pp*JJ[:,None]**2*h).ravel()]
        v=solve_ivp(fun,(0.,Y),[1.,0.,1.,0.,0.,1.,0.,1.],method="DOP853",
                    rtol=2e-11,atol=4e-13,max_step=Y/24)
        self.matrix=np.stack([v.y[:4,-1].reshape(2,2),v.y[4:,-1].reshape(2,2)],axis=1)
    def log(self,y):
        a,da=bell((y/Y-.025)/.67)
        b,db=bell((y/Y-.305)/.67)
        return self.x*a+self.y*b,(self.x*da+self.y*db)/(.67*Y)
    def boundary(self,mod,T):
        _,_,_,_,_,wc,join=mod.boundary(T)
        z=join.y[:,-1]
        v=np.einsum('jab,jb->ja',self.matrix,np.stack([z[3:5],z[5:7]],axis=-1))
        f,df=v[:,0],v[:,1]/ROUT
        a=wc*(v[:,1]-JJ*JJ*f)/(JJ*JJ-1)
        row=mod._turn_cache.get(T)
        if row is None:
            row=mod.turn(wc);mod._turn_cache[T]=row
        u=a*row[:,0]+f*row[:,1]
        w=df*(row[:,1]-wc*row[:,0])
        return u[0]*w[1]-u[1]*w[0],u,w


class TrueCap(Background):
    def __init__(self,mod,pulse,T,length):
        self.pulse=pulse
        super().__init__(dict(height=HH,width=WIDTH,ease=EASE,roots=[dict(T=T,cone=length)]),
                         [mod.rho,mod.q])
        self.rc=ROUT+length
        def rad(t,_):return [self.rc*self.width*np.cos(self.angle(t)[0])]
        self.turnR=solve_ivp(rad,(0.,1.),[self.rc],method="DOP853",dense_output=True,
                             rtol=1e-13,atol=1e-15,max_step=.025).sol
        self.rw=float(self.turnR(1)[0])
        self.parts=self.parts[:-3]+[(0.,Y,self.pulse_at),(0.,length,self.cone),
                                    (0.,1.,self.turn),(0.,CYL*self.rw,self.cylinder)]
    def pulse_at(self,t):
        f,k=self.pulse.log(t)
        r=RIN*np.exp(t)
        return self.ray(r,self.wc*np.exp(f),k/r,r)
    def cone(self,t):return self.ray(ROUT+t,self.wc,0.,1.)


def price(bg):
    rr=np.linspace(0.,bg.r0,101);z=.5*bg.curv*rr**2
    p=1/np.hypot(1.,bg.curv*rr);c=bg.curv*rr*p
    cur=bg.curv*p**3
    for a,b,f in bg.parts:
        v=np.array([f(t) for t in np.linspace(a,b,97)])
        R,P,C,K,S=v.T
        ZZ=z[-1]+np.r_[0,np.cumsum(((S*C)[1:]+(S*C)[:-1])*(b-a)/192)]
        rr=np.r_[rr,R[1:]];z=np.r_[z,ZZ[1:]];p=np.r_[p,P[1:]]
        c=np.r_[c,C[1:]];cur=np.r_[cur,K[1:]]
    D=2*np.max(np.hypot(rr,z-z[-1]));S=np.min(rr*c+(z[-1]-z)*p)
    C=max(bg.curv,max(abs(cur)),max(abs(c[1:]/rr[1:])))
    return dict(D=float(D),C=float(C),CD=float(C*D),support=float(S/D))


def roots(mod,pulse):
    # All brackets in the fixed physical cut range are kept, including roots
    # without a positive straight segment. Select the nearest feasible T.
    ts=np.linspace(.32,1.16,26)
    vals=[pulse.boundary(mod,t)[0] for t in ts]
    roots=[]
    for i in range(len(ts)-1):
        if vals[i]*vals[i+1]>0:continue
        t=brentq(lambda t:pulse.boundary(mod,t)[0],ts[i],ts[i+1],xtol=4e-12)
        _,u,w=pulse.boundary(mod,t)
        if min(abs(w))<1e-8:continue
        d=-np.dot(u,w)/np.dot(w,w)
        roots.append([float(t),float(d),float(max(abs(u+d*w)))])
    ok=[v for v in roots if .005<v[1]<22.]
    return roots,min(ok,key=lambda v:abs(v[0]-.57)) if ok else None


def direction(asm,j):
    z=asm.polar[j].real
    for p in asm.transfer[j][-1]:
        z=p@z
        z=z/np.linalg.norm(z)
    return float(z[1])


def main():
    old=json.loads(Path('mirror_parent/records.json').read_text())
    row=next(x for x in old if x['width']==WIDTH and x['height']==HH and x['ease']==EASE)
    mod=Model(row['source'],HH,WIDTH,EASE)
    mod._turn_cache={}
    saved=[];ret=[]
    for x in [-1.1,-.75,-.40,-.18,0.,.18,.40,.75,1.1]:
        for y in [-1.1,-.75,-.40,-.18,0.,.18,.40,.75,1.1]:
            pulse=Pulse(x,y)
            cand,sel=roots(mod,pulse)
            rec=dict(x=x,y=y,roots=cand,selected=sel)
            if sel:
                bg=TrueCap(mod,pulse,*sel[:2])
                geo=price(bg);rec['geometry']=geo
                asm=Assembly(bg,16,CYL)
                rec['lines']=[direction(asm,j) for j in modes]
            saved.append(rec)
    (OUT/'scan.json').write_text(json.dumps(saved,allow_nan=False))
    feasible=[v for v in saved if v['selected'] and v['geometry']['CD']<10.
              and v['geometry']['support']>.1]
    # Cover four oriented Robin-sign cells, both proximity rankings and a
    # diversity ranking in the signed pair, restricted to true thick screens.
    choice=[]
    def put(v):
        if v and v not in choice:choice.append(v)
    for s1 in [-1,1]:
        for s2 in [-1,1]:
            cell=[v for v in feasible if np.sign(v['lines'][2])==s1 and np.sign(v['lines'][5])==s2]
            if cell:
                put(min(cell,key=lambda v:max(abs(v['lines'][2]),abs(v['lines'][5]))))
                put(min(cell,key=lambda v:v['geometry']['CD']))
    for j in (2,5):
        for v in sorted(feasible,key=lambda a:abs(a['lines'][j]))[:3]:put(v)
    while len(choice)<min(12,len(feasible)):
        more=[v for v in feasible if v not in choice]
        put(max(more,key=lambda a:min((a['x']-b['x'])**2+(a['y']-b['y'])**2 for b in choice)))
    summary=dict(count=len(saved),withRoot=sum(bool(x['selected']) for x in saved),
                 thick=len(feasible),ranked=len(choice),
                 signs=[[a,b,sum(np.sign(v['lines'][2])==a and np.sign(v['lines'][5])==b
                                for v in feasible)] for a in [-1,1] for b in [-1,1]])
    # Explicit Python ints keep the receipt portable to stdlib JSON.
    summary['signs']=[[a,b,int(n)] for a,b,n in summary['signs']]
    print('DETU_SCAN '+json.dumps(summary),flush=True)
    for v in choice:
        pulse=Pulse(v['x'],v['y']);bg=TrueCap(mod,pulse,*v['selected'][:2])
        for sub in (32,64):
            asm=Assembly(bg,sub,CYL);fac={}
            ans=[]
            for weights in [(1,0),(0,1),(1,1)]:
                ep,norm=series(bg,asm,weights,fac)
                ans.append([float(2*ep[2,2,1].real),float(-2*ep[2,5,1].imag)])
            a,b,c=np.array(ans)
            mat=np.array([[a[0],c[0]-a[0]],[c[1]-b[1],b[1]]])
            rec=dict(x=v['x'],y=v['y'],sub=sub,T=v['selected'][0],cone=v['selected'][1],
                 CD=v['geometry']['CD'],support=v['geometry']['support'],
                 lines=[direction(asm,j) for j in modes],matrix=mat.tolist(),
                 normalizedDet=float(np.linalg.det(mat)/np.prod(np.linalg.norm(mat,axis=1))))
            ret.append(rec)
            (OUT/'cubic.json').write_text(json.dumps(ret,allow_nan=False))
            print('DETU_CUBIC '+json.dumps(rec),flush=True)
    print('ALL_DETU '+json.dumps([len(saved),len(ret)]),flush=True)


if __name__=='__main__':main()
