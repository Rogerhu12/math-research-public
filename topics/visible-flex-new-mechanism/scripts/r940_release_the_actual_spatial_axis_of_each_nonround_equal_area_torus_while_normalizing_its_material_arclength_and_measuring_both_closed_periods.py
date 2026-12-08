"""Price both physical conformal periods with a free three-dimensional centerline of exactly normalized arclength."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize
import support as S
import unoffset as raw
import anchored as an
import harm_world as hw
from sections import signed_witness
T=2*np.pi
class Axis:
    def __init__(self,p,R,t,nn=768):
        self.p=p;self.R=R;self.v=t;self.n=nn
        z=raw.center(p,nn,[t]);self.original=z['C'][0];self.u=z['u'];self.omega=z['omega'][0]
        self.speed=z['true_speed'];ss=raw.g.curve(self.speed).antiderivative();self.ss=ss(self.u)-ss(0.);self.L=float(ss(T)-ss(0.))
        u=self.u;self.warp=np.stack([np.sin(u),np.cos(u),np.sin(2*u),np.cos(2*u)],-1)
    def build(self,c):
        X=self.original+self.warp@c.reshape(4,3)
        f=raw.g.curve(X);l=np.linalg.norm(f(self.u,nu=1),axis=-1);s=raw.g.curve(l).antiderivative();total=float(s(T)-s(0.));tar=self.ss*total/self.L
        a=self.u.copy()
        for _ in range(5):
            a-=(s(a)-s(0.)-tar)/np.linalg.norm(f(a,nu=1),axis=-1)
        xx=(self.L/total)*f(a);cf=raw.g.curve(xx);u=self.u;Cu=cf(u,nu=1);speed=raw.norm(Cu)
        tt=Cu/speed[:,None];ss=np.column_stack([-self.omega*xx[:,1],self.omega*xx[:,0],np.full(len(xx),self.v)])
        nn=np.cross(ss,Cu);nn/=raw.norm(nn)[:,None];bb=np.cross(tt,nn);k=np.fft.fftfreq(len(xx),1/len(xx))
        tu=raw.diff(tt[None],k,1)[0];nu=raw.diff(nn[None],k,1)[0]
        obj=S.Body.__new__(S.Body);obj.raw=raw.Tube.__new__(raw.Tube);obj.raw.C=cf;obj.raw.Cu=cf.derivative();obj.raw.omega=self.omega;obj.raw.v=self.v
        obj.R=self.R;obj.v=self.v;obj.coeff=raw.g.curve(np.stack([speed,(tu*nn).sum(-1),(tu*bb).sum(-1),(nu*bb).sum(-1)],-1));obj.integrators={}
        obj.speed_error=float(abs(speed-self.speed).max());return obj
def fullH(b,z,target,n,m):
    u,x=S.grid(n,m);a=b.solve(z,target);W=b.six(u,x,z,a);P=hw.Periods(T*W[...,1:3,:]);return P.H,P,a
def inv2(H):
    d=np.sqrt(np.linalg.det(H));return np.array([np.log(H[0,0]/d),H[0,1]/d])
def dinv2(H,dH):
    dp=np.trace(np.linalg.solve(H,dH))/2;h=inv2(H)
    return np.array([dH[0,0]/H[0,0]-dp,dH[0,1]/np.sqrt(np.linalg.det(H))-h[1]*dp])
def derive(P,bp,bm,z,target,eps):
    n,m=P.shape;u,x=S.grid(n,m)
    G1=bp.metric(u,x,z,bp.solve(z,target))*T**2;G2=bm.metric(u,x,z,bm.solve(z,target))*T**2
    v=(G1-G2)/(2*eps);G=np.stack([v[...,0],v[...,1],v[...,1],v[...,2]],-1).reshape(n,m,2,2)
    tr=np.einsum('...ij,...ij->...',P.inverse,G)
    C=.5*tr[...,None,None]*P.C-P.density[...,None,None]*(P.inverse@G@P.inverse)
    return (P.D.swapaxes(-1,-2)@C@P.D).mean((0,1))
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    d=json.loads((Path('previous')/'both-orthogonal-branches-and-the-full-time-metric.json').read_text())
    ctrl=PchipInterpolator(np.linspace(0,1,len(d['old_rows'])),np.array([r['z'] for r in d['old_rows']]),axis=0)
    steps=np.array(d['steps']);C=np.array(d['coeff']);p=np.array(d['p']);R=d['R'];target=d['target']
    def z_at(t):
        ww=np.maximum(0,1-3*np.abs(t-np.arange(4)/3));return (1-(1-d['scale'])*t*t)*ctrl(t)+ww@(C*steps)
    stages=np.linspace(0,1,9);dv=d['pitches'];source=[Axis(p,R,(1-t)*dv[0]+t*dv[1]) for t in stages];zs=[z_at(t) for t in stages]
    initial=[np.zeros(12) for _ in stages];ref=[fullH(s.build(c),z,target,53,63)[0] for s,c,z in zip(source,initial,zs)]
    mean=np.mean([inv2(h) for h in ref],axis=0);priorrange=np.ptp(np.array([inv2(h) for h in ref]),axis=0)
    print('new free physical axis intrinsic period target',mean.tolist(),priorrange.tolist(),flush=True)
    rep=dict(target=mean.tolist(),area_target=target,range0=priorrange.tolist(),R=R,p=p.tolist(),phases=[],previous_pitch=dv,normalization='arclength of the real material center');allcontrol=[]
    def dump():(out/'released-spatial-axes-and-both-true-periods.json').write_text(json.dumps(rep,indent=1))
    ends0=None
    for i,(src,z) in enumerate(zip(source,zs)):
        c=initial[i];base=src.build(c);uh,xh=S.grid(69,79,.27);W,G,geo=S.actual(base,z,base.solve(z,target),uh,xh,r=None if i==0 else r)
        if i==0:r=geo['D']/10;ends0=W[::2,::2,0,:].reshape(-1,3)
        history=[];seed=fullH(base,z,target,47,55)[0];before=np.linalg.norm(inv2(seed)-mean)
        for it in range(7):
            b=src.build(c);H,PP,a=fullH(b,z,target,47,55);v=inv2(H)-mean
            if np.max(abs(v))<1.2e-6:break
            cols=[];eps=1.4e-5
            for j in range(12):
                q=np.zeros(12);q[j]=eps
                cols.append(dinv2(H,derive(PP,src.build(c+q),src.build(c-q),z,target,eps)))
            J=np.array(cols).T;direction=-J.T@np.linalg.solve(J@J.T+1e-4*np.eye(2),v)
            if i in (0,8) and it==0:
                h=1e-4;v0=np.zeros(12);v0[[0,4,8]]=[.03,-.06,.02]
                dd=(inv2(fullH(src.build(c+h*v0),z,target,47,55)[0])-inv2(fullH(src.build(c-h*v0),z,target,47,55)[0]))/(2*h)
                print('moving normalized-axis true adjoint check',i,float(abs(dd-J@v0).max()),flush=True)
            direction*=min(1.,.035/max(1e-15,abs(direction).max()));best=None
            for fac in (1.,.6,.32,.17,.085,.04):
                cc=c+fac*direction;bb=src.build(cc);hh,_,aa=fullH(bb,z,target,47,55);vv=inv2(hh)-mean
                if np.linalg.norm(vv)>=np.linalg.norm(v)*(1-1e-6):continue
                w,_,ge=S.actual(bb,z,aa,uh,xh,r)
                if ge['focal']>.985 or ge['ball']<-1e-7 or (i==0 and ge['D']>2.65):continue
                if i==len(stages)-1:
                    ma=min(signed_witness(ends0,w[::2,::2,0,:].reshape(-1,3),sg)['lower'] for sg in (1,-1))/stored_initial_d
                    if ma<.307:continue
                best=(cc,ge,fac,np.linalg.norm(vv));break
            if best is None:break
            c,geo,fval,val=best;history.append(dict(step=it,D=geo['D'],focal=geo['focal'],ball=geo['ball'],factor=fval,period_residual=val))
        allcontrol.append(c.copy());b=src.build(c);H,P,a=fullH(b,z,target,73,87)
        W,G,geo=S.actual(b,z,a,*S.grid(95,111,.31),r)
        if i==0:
            r=geo['D']/10;stored_initial_d=geo['D']
            W,G,geo=S.actual(b,z,a,*S.grid(95,111,.31),r)
            ends0=b.six(uh,xh,z,a)[::2,::2,0,:].reshape(-1,3)
        if i in (0,8):np.savez_compressed(out/f'new-free-axis-torus-{i}.npz',W=W,G=G,c=c,z=z,R=R,a=a,t=stages[i])
        rep['phases'].append(dict(t=float(stages[i]),c=c.tolist(),z=z.tolist(),H=H.tolist(),invariants=inv2(H).tolist(),geo=geo,speed_error=b.speed_error,steps=history,previous_norm=before))
        print('new actual axis period correction',i,len(history),before,inv2(H)-mean,geo['focal'],geo['ball'],b.speed_error,flush=True);dump()
    rep['new_range']=np.ptp(np.array([i['invariants'] for i in rep['phases']]),axis=0).tolist();dump()
    from signed import direction
    control=PchipInterpolator(stages,np.array(allcontrol),axis=0);Hvals=[];rows=[];gr=[];can=[];rho=[];ends=[]
    uy,vy=np.meshgrid((np.arange(27)+.3)/27,(np.arange(31)+.28)/31,indexing='ij');y=np.stack([uy.ravel(),vy.ravel()],-1)
    for j,t in enumerate(np.linspace(0,1,33)):
        src=Axis(p,R,(1-t)*dv[0]+t*dv[1]);b=src.build(control(t));z=z_at(t);aa=b.solve(z,target)
        w,G,ge=S.actual(b,z,aa,*S.grid(93,107,.29),None if j==0 else rr)
        if j==0:rr=ge['D']/10
        H0,PP,_=fullH(b,z,target,53,65);Hvals.append(inv2(H0));rows.append(ge);gr.append(G)
        if j%4==0:
            regular=b.six(*S.grid(61,71),z,aa)
            ob=an.ActualDensity(regular,lambda q:(b.six(T*q[:,0],T*q[:,1],z,aa),None),y);can.append(np.stack([ob.actual[:,0,0],ob.actual[:,0,1],ob.actual[:,1,1]],-1));rho.append(ob.eta)
        if j in (0,32):ends.append(w[::2,::2,0,:].reshape(-1,3))
    def mp(g):return max(float(direction(aa,bb)[0].max()) for i,aa in enumerate(g) for bb in g[:i])
    ww=[signed_witness(*ends,sg) for sg in (1,-1)]
    rep['independent']=dict(period_range=np.ptp(np.array(Hvals),axis=0).tolist(),raw_pair=mp(gr),canonical_pair=mp(can),density_range=np.ptp(np.array(rho),axis=0).max(),marked=min(k['lower'] for k in ww)/rows[0]['D'],image_change=abs(rows[0]['D']-rows[-1]['D'])/2,maximum_focal=max(x['focal'] for x in rows),minimum_ball=min(x['ball'] for x in rows),rows=rows,weights=ww)
    dump();print('whole released axis simultaneous independent', {k:v for k,v in rep['independent'].items() if k not in ('rows','weights')},flush=True)
if __name__=='__main__':main()
