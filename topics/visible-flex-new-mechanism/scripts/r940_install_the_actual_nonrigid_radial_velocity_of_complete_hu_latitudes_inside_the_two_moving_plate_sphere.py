"""Install complete nonrigid radial velocities on the attained physical Hu latitudes."""
from pathlib import Path
import json,sys
import numpy as np
from importlib.util import spec_from_file_location,module_from_spec

def module(p,name):
    s=spec_from_file_location(name,p);m=module_from_spec(s);s.loader.exec_module(m);return m

def pulse(r,c,w):
    h=(r-c)/w
    if abs(h)>=1:return np.zeros(3)
    s=1-h*h
    return np.array([w*h*s**4,s**3*(1-9*h*h),(-24*h+72*h**3)*s*s/w])

def close(M,z,base,D,ctr,b):
    w,s,sr,srr,su,*_=base
    T=z[2]/s[:,None];Tr=(z[4]-sr[:,None]*T)/s[:,None]
    Tu=(z[5]-su[:,None]*T)/s[:,None]
    Trr=(M.spec(z[3],1)-srr[:,None]*T-2*sr[:,None]*Tr)/s[:,None]
    v=T+b[0]*D;vr=Tr+b[1]*D;vrr=Trr+b[2]*D;vu=Tu+b[0]*M.spec(D,1)
    if np.min(np.linalg.norm(v,axis=1))<.45:raise ArithmeticError('raw tangent')
    a,ar,arr,au=M.normalize_jet(v,vr,vrr,vu)[:4]
    eta=np.mean(a-T,axis=0)
    for i in range(20):
        h=a-eta;d=np.linalg.norm(h,axis=1)
        if d.min()<.22:raise ArithmeticError('median singularity')
        tt=h/d[:,None];P=np.eye(3)-M.outer(tt,tt);A=P/d[:,None,None];H=(s[:,None,None]*A).mean(0)
        e=np.linalg.solve(H,(s[:,None]*tt).mean(0));eta+=e
        if np.linalg.norm(e)<2.e-14:break
    h=a-eta;d=np.linalg.norm(h,axis=1);tt=h/d[:,None]
    A=(np.eye(3)-M.outer(tt,tt))/d[:,None,None];H=(s[:,None,None]*A).mean(0)
    if np.linalg.eigvalsh(H)[0]<.025*s.mean() or np.max(abs((s[:,None]*tt).mean(0)))>1.e-13*s.mean():raise ArithmeticError('median or angular closure')
    er=np.linalg.solve(H,(sr[:,None]*tt+s[:,None]*M.apply(A,ar)).mean(0))
    raw=ar-er;tr=M.apply(A,raw);dr=(tt*raw).sum(1)
    ar2=M.apply(A,arr)-2*(dr/d)[:,None]*tr-(tr*tr).sum(1)[:,None]*tt
    err=np.linalg.solve(H,(srr[:,None]*tt+2*sr[:,None]*tr+s[:,None]*ar2).mean(0))
    tt,tr,trr,tu=M.normalize_jet(h,raw,arr-err,au)[:4]
    U=s[:,None]*tt;RU=sr[:,None]*tt+s[:,None]*tr
    return np.stack((z[0].mean(0)+b[0]*ctr+M.spec(U,-1),z[1].mean(0)+b[1]*ctr+M.spec(RU,-1),U,
      z[3].mean(0)+b[2]*ctr+M.spec(srr[:,None]*tt+2*sr[:,None]*tr+s[:,None]*trr,-1),RU,su[:,None]*tt+s[:,None]*tu))

class Actual:
    def __init__(self,old,Med,Plate,raw,ts):
        self.old=old;self.M=Med;self.P=Plate;self.raw=raw;self.ts=ts;self.num=1;self.n=old.n
        self.parents={};self.dirs={};self.refs=[(0.,0,[])]
    def ring_base(self,r):return self.old.ring_base(r)
    def interp(self,t,s):
        j=min(len(self.ts)-2,int(np.searchsorted(self.ts,t,side='right')-1));a=(t-self.ts[j])/(self.ts[j+1]-self.ts[j])
        return [(1-a)*x[j,s]+a*x[j+1,s] for x in self.raw]
    def register(self,t,side,bank):
        self.refs.append((float(t),side,bank));return np.array([len(self.refs)-1.])
    def ring(self,r,c,der):
        if der:raise ValueError('dedicated complete ring controls use attained finite changes')
        t,side,bank=self.refs[int(c[0])];key=(t,side,r)
        if key not in self.parents:
            coef,pose,_=self.interp(t,side)
            raw=self.old.ring(r,coef,False)
            R,d=self.P.pose(r,pose);self.parents[key]=self.P.act(raw,R,d,np.zeros(3))
        z=self.parents[key]
        for v in bank:
            if side!=v['side'] or not v['left']<=t<=v['right'] or abs(r-v['r'])>=v['width']:continue
            p=v['t'];wt=1. if t==p else (t-v['left'])/(p-v['left']) if t<p else (v['right']-t)/(v['right']-p)
            if wt<=0:continue
            k=v['key']
            if k not in self.dirs:self.dirs[k]=self.M.at_angle(np.asarray(v['tangent']),np.arange(self.n)*2*np.pi/self.n)
            b=pulse(r,v['r'],v['width'])*wt*v['gain']
            z=close(self.M,z,self.ring_base(r),self.dirs[k],np.array(v['center']),b)
        return z

def main(args):
    fs,ps,cs,bs,ds,ms,chsrc,medsrc,tws,pls,init,actual,radial,out=map(Path,args)
    F,P,C,B,D,M,Ch,Med,Tw,Plate=[module(p,n) for p,n in zip((fs,ps,cs,bs,ds,ms,chsrc,medsrc,tws,pls),'FPCBDMAZTL')]
    rad=D.reference(F,P,C,B,radial);ini=next(init.rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    initc=np.load(ini.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%len(json.loads(ini.read_text())['records'])))['coefficient']
    src=next(actual.rglob('two-independent-real-inner-hu-plates-over-the-frozen-initial-sphere.json'));jv=json.loads(src.read_text())
    if len(jv['records'])!=54:raise ValueError('wrong attained complete inner plates')
    a=np.load(src.parent/'physical-inner-plate-route-54.npz');ts=a['times'];raw=[a[k] for k in ('co','pose','beta')];phase=np.asarray(jv['phase'])
    parent=json.loads((src.parent/'independent-whole-hu-plate-integrals-and-registered-gram.json').read_text())
    pv=sorted([(max(q[0] for q in row['sides']),row['t']) for row in parent if min(abs(ts-row['t']))>1.e-8],reverse=True)
    times=np.unique(np.r_[ts,*[t for _,t in pv[:2]]]);layers=[];records=[];out.mkdir(parents=True,exist_ok=True)
    def make(n):
        old=Med.Circles(Ch.instrument(F),F,rad,initc,n)
        old.tags=[(k,i,p,j) for k in range(1,8) for i in range(3) for p in range(2) for j in range(7)]
        old.angular=len(old.tags);old.num=old.angular+21
        W=Actual(old,Med,Plate,raw,ts);return W,Tw.make_price(Med,F,W,rad)
    W,A=make(161);id_next=0
    mesh=np.unique(np.r_[rad.breaks,np.linspace(.0014,1.059,97),.123,.442,.751,.9633,np.array(Plate.SPANS).ravel()])
    def price(W,A,t,side,bank,mr):
        cc=W.register(t,side,bank);beta=W.interp(t,side)[2];return A.true(cc,beta,t*phase[side],mr)
    def mark(W,A,bank):
        return A.marks_full([W.register(1.,s,bank) for s in (0,1)],[W.interp(1.,s)[2] for s in (0,1)],phase,M,False)
    def source(t,j,side,r,kind,bank):
        nonlocal id_next
        c=W.register(t,side,bank);bc=W.interp(t,side)[2];A.b=bc;z=W.ring(r,c,False)
        (s,l,dr),H,w0=A.data(r,t*phase[side]);_,_,sr,_,su,*_=W.ring_base(r)
        h=w0-dr;T=z[2]/s[:,None];Tu=(z[5]-su[:,None]*T)/s[:,None];rate=np.linalg.norm(Tu,axis=1)
        if rate.min()<.03:return None
        e=Tu/rate[:,None];n=np.cross(T,e);coef=(Med.spec(h,1)-sr)/rate
        b=(z[1]*n).sum(1);disc=H-coef**2
        if kind:
            step=b*(disc-b*b)/(2*(b*b+.04));b=b+.24*np.tanh(step/.24)
        vel=h[:,None]*T+coef[:,None]*e+b[:,None]*n
        diff=vel-z[1];direction=Med.spec(diff,1)/s[:,None]
        id_next+=1
        base=dict(key=id_next,t=float(t),side=side,left=float(times[j-1]),right=float(times[min(j+1,len(times)-1)]),
          r=float(r),width=min(.81*(r-.035),.81*(1.052-r),.24),gain=1.,
          tangent=direction.tolist(),center=diff.mean(0).tolist(),minimum_discriminant=float(disc.min()))
        actual=W.ring(r,W.register(t,side,bank+[base]),False)
        load_error=float(np.max(abs(actual[1]-vel)));actual_h=(actual[1]*T).sum(1)
        return base,load_error,float(abs(actual_h-h).max()),float(abs((z[1]*T).sum(1)-h).max())
    def save():
        f=out/'finite-real-latitude-velocity-installations-on-the-physical-hu-sphere.json'
        tmp=f.with_suffix('.partial');tmp.write_text(json.dumps(dict(times=times.tolist(),layers=layers,records=records),separators=(',',':')));tmp.replace(f)
    save()
    p,d1,d2,d0=source(1.,len(times)-1,1,.442,0,[])
    # Distinguish the trigonometric-discretization error at the installed ring from the exact continuum identity.
    print('ACTUAL FULL RING RADIAL VELOCITY, MIXED BEFORE AND AFTER',d1,d0,d2,'remaining signed square',p['minimum_discriminant'],flush=True)
    if d2>.015*max(d0,1e-5):raise ArithmeticError('the retained angular resolution does not resolve the prescribed shear')
    focus_guard=1.0
    def check(tests,side,bank):
        return [price(W,A,t,side,bank,mesh) for t in tests]
    for ep in range(3):
        for j in range(len(times)-1,0,-1):
            t=times[j];peaks=[price(W,A,t,s,layers,mesh) for s in (0,1)]
            for side in np.argsort([-u[0][0] for u in peaks]):
                side=int(side);ini=peaks[side];tests=np.unique(np.r_[t,(t+times[j-1])/2,(t+times[min(j+1,len(times)-1)])/2])
                old=check(tests,side,layers);ref=np.max([k[0][:2] for k in old],axis=0)
                oldm=mark(W,A,layers) if j==len(times)-1 else {}
                cover=[float(ini[1][0]),.442,.751,.30];best=None
                for r in dict.fromkeys(cover):
                    if r<.075 or r>.995:continue
                    for mode in (0,1):
                        out1=source(t,j,side,r,mode,layers)
                        if out1 is None:continue
                        v,d1,d2,d0=out1
                        for gain in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                            pp=dict(v,gain=gain);bank=layers+[pp]
                            # Test this exact latitude, both edges of its support and all old rapid curvature peaks pre-line-search.
                            mini=np.unique(np.r_[r,np.clip(r+np.linspace(-.98,.98,19)*v['width'],.0014,1.059),ini[1],rad.breaks])
                            try:trial=price(W,A,t,side,bank,mini)[0]
                            except ArithmeticError:continue
                            if trial[1]>max(focus_guard,ref[1])+2.e-6 or trial[0]>ref[0]+.00003:continue
                            allv=check(tests,side,bank);vmax=np.max([k[0][:2] for k in allv],axis=0)
                            if vmax[1]>max(focus_guard,ref[1])+2.e-6 or vmax[0]>ref[0]+.00003:continue
                            if min(q[0][2] for q in allv)<.04 or min(q[0][3] for q in allv)<.278 or max(q[0][4] for q in allv)>1.06000006:continue
                            mv=mark(W,A,bank) if oldm else {}
                            if oldm and min(mv.values())<min(oldm.values())-.000005:continue
                            benefit=(ini[0][0]-allv[np.searchsorted(tests,t)][0][0])+.40*(ref[0]-vmax[0])
                            if oldm:benefit+=.35*(min(mv.values())-min(oldm.values()))
                            if benefit>3.e-6 and (best is None or benefit>best[0]):
                                best=(benefit,pp,dict(t=float(t),side=side,r=r,mode=mode,gain=gain,actual=vmax.tolist(),marks=mv,
                                  parent_shear=d0,full_installed_shear=d2,unscaled_velocity_error=d1))
                            break
                if best:
                    layers.append(best[1]);records.append(best[2]);save()
                    print('ATTAINED NONRIGID PHYSICAL RING',len(layers),best[2],flush=True)
    save();U,AU=make(189);fine=np.unique(np.r_[mesh,np.linspace(.0021,1.058,113),.4427,.7497]);report=[]
    qr,qw=Plate.quadrature(rad.breaks,5);zero=U.register(0.,0,[]);m0=2*Plate.measures(U,zero,qr,qw,False)
    for t in np.unique(np.r_[times,(times[1:]+times[:-1])/2,.024,.163,.3991,.663,.901,.976]):
        cc=[U.register(t,s,layers) for s in (0,1)];v=[AU.true(c,U.interp(t,s)[2],t*phase[s],fine)[0].tolist() for s,c in enumerate(cc)]
        mm=sum([Plate.measures(U,c,qr,qw,False) for c in cc])-m0
        report.append(dict(t=float(t),sides=v,area_mean_volume=mm.tolist()))
    (out/'independent-full-cap-radial-jet-installations-and-integrals.json').write_text(json.dumps(report))
    print('INDEPENDENT NONRIGID MOVING LATITUDES',len(layers),np.max([q[:2] for a in report for q in a['sides']],axis=0).tolist(),
      np.max(abs(np.array([a['area_mean_volume'] for a in report])),axis=0).tolist(),mark(U,AU,layers),flush=True)
if __name__=='__main__':main(sys.argv[1:])
