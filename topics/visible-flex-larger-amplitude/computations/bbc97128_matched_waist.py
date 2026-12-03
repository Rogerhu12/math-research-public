"""Keep one frozen global metric and both real caps, with a new perimeter-matched geodesic waist."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from bbc97128_matched_waist_core import Waist,make_recipe
from bbc97128_weak_cylindrical import CurvedRaw,SLOTS
from bbc97128_fixed_clock import FixedModel,Metric,metric_audit,primitive
from bbc97128_sparse_free import optimize

REF='7172666242cbf7cc4c3c5e029d1b0a74fb4d48bb66b0046eb042a5c005c75dcd'
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

class MatchedRaw(CurvedRaw):
    def __init__(self,path,ref,nu=2048):
        super().__init__(path);self.recipe=self.d['matched_waist']
        if self.recipe['reference_sha256']!=REF:raise ValueError('wrong waist reference')
        self.waist=Waist(ref,self.recipe,nu)
    def at(self,t,u,ds=0,du=0):
        z=super().at(t,u,ds,du);t=np.atleast_1d(t);near=t<self.waist.end
        if near.any():z[:,near]+=self.waist.lift(t[near],u)[SLOTS.index((ds,du))]*self.l**ds
        return z

class Model(FixedModel):
    def __init__(self,ref,recipe,K,J,peak):
        self.waist=Waist(ref,recipe,2048);self.recipe=recipe;self.Lq=Q(ref.d['meridian_scale'])
        if K<26 or J%ref.j:raise ValueError('retain all new waist modes and nest the original radial domain')
        opts=dict(stream=True,peak=0.,frozen_peak=peak,collar_points=18,gauge=0.,arc_fair=0.,
                  cw=.70,kr=3.84,rw=2.,rb=1.28,ball_weight=8.,mirror_ball=.255,support_weight=1.5,support=.253)
        super().__init__(K,J,ref.l,0.,np.pi/2,.52,4*K,3,opts,ref.endcap,reference=Metric(ref,512))
        old=self.rows;self.rows=[];self.next=0
        for c,k,A,p,_ in old:
            want=np.asarray(self.initial3(c,k),float);active=np.flatnonzero(abs(A[:3]).max(0)>0)
            v=np.linalg.lstsq(A[:3,active],want-p[:3],rcond=1.e-13)[0];p=p+A[:,active]@v
            if abs(p[:3]-want).max()>1.e-11:raise ValueError('incompatible first three controls')
            A=np.delete(A,active,axis=1);ids=np.arange(self.next,self.next+A.shape[1]);self.next+=len(ids)
            self.rows.append((c,k,A,p,ids))
        self.anchor=np.zeros((2,self.next));self.rhs=np.array((0.,-ref.rho))
        for c,k,A,p,ids in self.rows:
            if c and k==1:
                self.anchor[0,ids[-1]]=1
                if c==1:self.anchor[1,ids[-1]]=1
        self.reset_constraints()
        self.grid=np.unique(np.r_[self.grid[self.grid>1.e-12],np.arange(1,31)*self.waist.end/30]);self.rings=None
    def initial3(self,c,k):
        gamma=Q(0);acc=Q(0);d=Q(0)
        if c==0 and k==0:d=self.Lq*Q(self.recipe['speed_polynomial'])
        elif c and k<=25:
            suf='y' if c==1 else 'z'
            gamma=Q(self.recipe['gamma_'+suf][k//2]);acc=self.Lq**2*Q(self.recipe['acc_'+suf][k//2])
        return [gamma,gamma+d/(3*self.j),gamma+d/self.j+acc/(3*self.j**2)]
    def ring(self,t,opts):
        b,ids=super().ring(t,opts)
        if t<self.waist.end:b.base+=self.waist.lift([t],self.u)[:,:,0,:]
        return b,ids
    def write(self,z,path):
        super().write(z,path);p=Path(path);d=json.loads(p.read_text())
        for row in d['rows']:row['coefficients'][:3]=list(map(str,self.initial3(row['component'],row['frequency'])))
        d['matched_waist']=self.recipe;d['fixed_metric_reference_sha256']=REF;p.write_text(json.dumps(d,separators=(',',':'))+'\n')
    def start(self,raw,target=None):
        if self.j%raw.j or self.k<raw.k:raise ValueError('non-nested seed')
        spl=raw.sp;ratio=self.j//raw.j
        for i in range(1,self.j):
            if i%ratio:spl=spl.insert_knot(i/self.j)
        x=np.zeros(self.next)
        if target is not None:tt,fc,Bend=target;B=self.B(tt)
        for c,k,A,p,ids in self.rows:
            coef=spl.c[:,c,k].copy() if k<=raw.k else np.zeros(len(p))
            coef[:3]=np.asarray(self.initial3(c,k),float);base=np.linalg.lstsq(A,coef-p,rcond=1e-13)[0]
            if target is not None:
                # Other original complete controls remain exact. Only coefficients meeting the initial sector may move here.
                rows=np.arange(len(p));eligible=np.array([np.all(rows[abs(A[:,j])>0]<=int(np.ceil(Bend*self.j))+2) for j in range(A.shape[1])])
                mat=B@A[:,eligible];res=fc[:,c,k]-B@(A@base+p)
                base[eligible]+=np.linalg.lstsq(mat,res,rcond=1e-10)[0]
            x[ids]=base
        return x[self.kept]

def initial_field(model,ref,Bend=.26):
    m=512;u=2*np.pi*np.arange(m)/m;ext=np.r_[u,2*np.pi]
    w=model.waist;curve,W,_=w.world(u)
    def angle(speed):
        a=cumulative_simpson(np.r_[speed,speed[0]],x=ext,initial=0.)
        return 2*np.pi*a/a[-1]
    vnew=angle(np.linalg.norm(curve[1],axis=0))[:-1]
    def evaluate(s,ds,du):return ref.at([s],u,ds,du)[:,0]
    V=evaluate(0,0,1);Vt=evaluate(0,1,1);Vtt=evaluate(0,2,1);speed=np.linalg.norm(V,axis=0)
    wtt=(np.sum(Vt*Vt+V*Vtt,axis=0)/speed-np.sum(V*Vt,axis=0)**2/speed**3)
    ht=(primitive(wtt)-(wtt.mean()/speed.mean())*primitive(speed))/speed
    zero=np.interp(vnew,angle(speed),ext)
    h0=CubicSpline(ext,np.r_[ht,ht[0]],bc_type='periodic')(zero)
    old0=ref.at([0.],zero)[:,0];old1=ref.at([0.],zero,1)[:,0];old2=ref.at([0.],zero,2)[:,0]-h0*ref.at([0.],zero,0,1)[:,0]
    n0=np.vstack((0*u,curve[0]));n1=np.zeros_like(n0);n1[0]=ref.l*w.v;n2=np.vstack((0*u,ref.l**2*W[0]))
    d0,d1,d2=n0-old0,n1-old1,n2-old2
    t=np.linspace(0,min(1.,Bend+5/model.j),int(16*model.j*(Bend+5/model.j))+1)
    arr=[]
    for q in t:
        z=np.clip(q/Bend,0,1);sw=z**3*(10-15*z+6*z*z);wv=angle(np.linalg.norm(evaluate(q,0,1),axis=0))
        v=(1-sw)*vnew+sw*wv[:-1];theta=np.interp(v,wv,ext)
        pos=ref.at([q],theta)[:,0]+(1-sw)*d0+Bend*(z-6*z**3+8*z**4-3*z**5)*d1+.5*Bend**2*z*z*(1-z)**3*d2
        if q<w.end:pos-=w.lift([q],u)[0,:,0]
        arr.append(pos)
    f=np.fft.rfft(arr,axis=2)/m;fc=2*f.real;fc[:,1]=-2*f[:,1].imag;fc[:,:,0]*=.5
    return t,fc,Bend

def audit(raw,ref,per,nu,pairs):
    metric=metric_audit(raw,ref,per,nu);w=raw.waist;u=2*np.pi*np.arange(nu)/nu
    t=np.unique(np.r_[np.linspace(0,1,per*raw.j+1),np.linspace(0,w.end,55),1-np.linspace(0,raw.endcap.width,49)/raw.l])
    X,S,V,SS,SV,VV=[raw.at(t,u,a,b).reshape(3,-1)/raw.l**a for a,b in SLOTS]
    dot=lambda a,b:np.sum(a*b,axis=0)
    n=np.cross(V.T,S.T).T;area=np.linalg.norm(n,axis=0);n/=area
    E,F,G=dot(S,S),dot(S,V),dot(V,V);l,m,q=dot(n,SS),dot(n,SV),dot(n,VV)
    H=(l*G-2*m*F+q*E)/(2*area**2);K=(l*q-m*m)/area**2;pc=abs(H)+np.sqrt(np.maximum(0,H*H-K))
    j,k=np.unravel_index(pc.argmax(),(len(t),nu))
    cap,ncap,kcap=raw.endcap.polar(raw.p,np.linspace(0,raw.rho,9),u)
    P=np.column_stack((X,cap.reshape(3,-1)));N=np.column_stack((n,ncap.reshape(3,-1)))
    D=2*np.linalg.norm(P,axis=0).max();km=max(pc.max(),abs(kcap).max())
    exact=Q(raw.recipe['axis_target']);wr=Waist(ref,raw.recipe,4096);theta=np.arange(4096)*2*np.pi/4096;gg,ww,kappa=wr.world(theta)
    target0=np.vstack((theta*0,gg[0]));target1=np.vstack((0*theta+wr.v,0*theta,0*theta));target2=np.vstack((theta*0,ww[0]))
    eq=[float(np.max(abs(raw.at([0.],theta,a,b)[:,0]/raw.l**a-true))) for a,b,true in [(0,0,target0),(1,0,target1),(2,0,target2)]]
    radius=np.linalg.norm(gg[1],axis=0).mean()
    out=dict(**metric,sampled_diameter=float(D),exact_waist_gap=str(exact),waist_ratio_sample=float(exact)/D,
             kappa_times_sample_D=float(km*D),kappa_peak_at=[float(t[j]),float(u[k])],support_min=float(dot(P,N).min()),
             actual_waist_Gauss_range=[float(K[:nu].min()),float(K[:nu].max())],reference_Gauss=wr.K,reference_radius=wr.r,
             reference_meridian_speed=wr.v,finite_waist_curvature_range=[float(kappa.min()),float(kappa.max())],
             required_meridional_peak=float(np.max(abs(wr.K/kappa))),independent_initial_jets=eq,
             radius_difference=float(radius-wr.r),reference_2048_to_4096=[abs(wr.r-w.r),abs(wr.v-w.v),abs(wr.K-w.K),abs(wr.c-w.c)],
             radius_correction=wr.c,exact_radius_monotonicity_lower=raw.recipe['monotone_radius_dot_lower'],
             exact_all_angle_determinant_lower=float(Q(raw.recipe['determinant_lower'])))
    if pairs:
        allp=np.column_stack((P,np.array([-1,1,1])[:,None]*P));src=np.flatnonzero((P[1]>=-1e-12)&(P[2]>=-1e-12));best=np.inf
        for i in range(0,len(src),16):
            ix=src[i:i+16];dx=allp[:,None,:]-P[:,ix,None];dd=np.einsum('cij,cij->ij',dx,dx);dn=2*abs(np.einsum('cij,ci->ij',dx,N[:,ix]))
            val=np.divide(dd,dn,out=np.full_like(dd,np.inf),where=(dd>1e-10)&(dn>1e-12));best=min(best,val.min())
        out['sample_two_point_radius']=float(best)
    return out

def cap_edge(reference):
    from bbc97128_free_polar_audit import Raw
    cap=reference.endcap;vals=[]
    for nu in (512,2048,8192):
        u=np.arange(nu)*2*np.pi/nu;rho=cap.rho
        J=-Raw.at(reference,[1.],u,3,0)[:,0]/reference.l**3
        _,_,_,angle,kappa=cap.values(rho*np.cos(u))
        unit=np.array([np.cos(angle),np.zeros(nu),-np.sin(angle)])
        vals.append(float(np.mean(kappa*np.sin(u)**2*np.sum(unit*J,axis=0))))
    mf=Metric(reference,1024);x,w=np.polynomial.legendre.leggauss(12);rho=cap.rho;fd=[]
    for d in (.0008,.0004,.0002):
        a=.5*d*np.dot(w,[np.sqrt(mf.at(1-.5*d*(1+v)/reference.l)[0]) for v in x])
        rad=mf.at(1-d/reference.l)[1]
        fd.append(float(6*(rho+a-rad)/(rho*d**3)))
    return dict(exterior_K_linear_coeff=vals,independent_distance_radius_cubic=fd,distances=[.0008,.0004,.0002])

def six(raw,ref):
    t=np.linspace(0,1,181);u=np.arange(160)*2*np.pi/160
    return {key:[float(np.max(abs(raw.at(t[ss],u,a,b)-ref.at(t[ss],u,a,b)))/raw.l**a) for a,b in SLOTS]
            for key,ss in [('whole',np.ones(len(t),bool)),('waist',t==0),('outer',t>.55)]}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['seed','solve','audit'])
    p.add_argument('ref');p.add_argument('source_or_out');p.add_argument('out',nargs='?')
    p.add_argument('--k',type=int,default=26);p.add_argument('--j',type=int,default=30);p.add_argument('--steps',type=int,default=95)
    p.add_argument('--peak',type=float,default=.006);p.add_argument('--per',type=int,default=7);p.add_argument('--nu',type=int,default=208);p.add_argument('--pairs',action='store_true');d=p.parse_args()
    if sha(d.ref)!=REF:raise ValueError('incorrect original reference metric')
    ref=CurvedRaw(d.ref)
    if d.mode=='audit':
        raw=MatchedRaw(d.source_or_out,ref);print(json.dumps(audit(raw,ref,d.per,d.nu,d.pairs)),flush=True);return
    if d.mode=='seed':
        out=d.source_or_out;recipe=make_recipe(ref,REF);model=Model(ref,recipe,d.k,d.j,d.peak)
        z=model.start(ref,initial_field(model,ref));model.write(z,out)
        raw=MatchedRaw(out,ref);print(json.dumps(dict(world_six_change=six(raw,ref),original_cap_edge=cap_edge(ref),geometry=audit(raw,ref,d.per,d.nu,False))),flush=True)
    else:
        if d.out is None:raise ValueError('missing output')
        src=MatchedRaw(d.source_or_out,ref);model=Model(ref,src.recipe,d.k,d.j,d.peak);z=model.start(src)
        model.write(z,d.out);p0=MatchedRaw(d.out,ref);before=metric_audit(p0,ref,6,176)['fixed_spectral'];best=before
        check0=six(p0,src)
        if max(check0['whole'])>1.e-7:raise ArithmeticError('the same-input pre-solve six jets were not retained')
        bestpath=Path(d.out).with_name(Path(d.out).stem+'-best.json');bestpath.write_bytes(Path(d.out).read_bytes());write=model.write
        def save(x,path):
            nonlocal best
            write(x,path);m=metric_audit(MatchedRaw(path,ref),ref,6,176)['fixed_spectral']
            if m<best:best=m;bestpath.write_bytes(Path(path).read_bytes())
        model.write=save;print(json.dumps(dict(exact_restart_six=check0,initial_fixed_spectral=before)),flush=True)
        optimize(model,z,d.steps,d.out)
        for fn in [d.out,str(bestpath)]:print(json.dumps(dict(checkpoint=Path(fn).name,geometry=audit(MatchedRaw(fn,ref),ref,d.per,d.nu,False))),flush=True)
if __name__=='__main__':main()
