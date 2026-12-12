"""Repair three proved terminal material defects on the actual affine two-ridge torus and reprice the full fixed tensor."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
import post_ridge_tensor as source

parent=source.parent
two=source.two
RUN=48946687804
HASH='2187912181c0f23cc7872ad15944d5fa5b62b391f4b24cf6ed5e09f1f230f1bb'
CHOICE=3
UNIT=1<<26
OUT='exact_local_congruences_at_three_terminal_material_obstructions_and_joint_true_physical_scaling_of_the_affine_ridge_torus.json'
PAR='physical_scales_and_logarithmic_material_disks_at_the_prior_directed_terminal_conformal_witnesses.npz'


class World:
    def __init__(self,p):
        d=json.loads((p/source.OUT).read_text())
        if not d['finished'] or d['selected']!=CHOICE or d['source']!=source.RUN or d['source_sha']!=source.HASH:raise ValueError('different completed affine world')
        self.d=d;t=d['terminal_directional_certificates'][str(CHOICE)]
        self.centers=np.array([t['material_low'],t['material_high'],t['single_material']])
        self.K,self.tk,self.den,self.ep,self.chart,self.cn,self.guards,self.ak,self.A,self.B,self.ft,self.first,self.st,self.second,_=source.load(p)
        with np.load(p/source.PAR,allow_pickle=False) as z:
            if int(z['source'])!=source.RUN or int(z['denominator'])!=source.UNIT:raise ValueError('different full post matrix')
            self.mt=z['nodes'].copy();self.M=z['positive_triangular_controls'][CHOICE].copy()
        self.cap=F(*self.ep['D_rational']);self.r=float(self.cap/10)
        self.ranges=self.bounds()
        self.Hs=self.target(self.centers)
        raw=parent.physics(self.K,self.tk,self.den,self.chart,self.cn,self.centers,0.)
        self.Hs[-1]=raw[-1]@raw[-1].T
    def target(self,q):
        T=parent.physics(self.K,self.tk,self.den,self.chart,self.cn,q,0.)@(self.B.astype(float)/two.prior.prev.UNIT)
        return T@T.swapaxes(1,2)
    def frame(self,q,t):
        a=parent.clock.physical(self.K,self.tk,self.den,q,t,self.chart,self.cn)
        g=two.first_at(t,self.ak,self.A,self.ft,self.first,self.r)
        x,T=two.apply_first(a[:,0],a[:,1:3],g)
        k,h=parent.at(t,self.st);v=((1-h)*self.second[k]+h*self.second[k+1])/two.UNIT
        v[8]=max(v[8],two.gauge(g,v[:3],v[3],v[5:8],self.r))
        if t==1:v[8]=self.second[-1,8]/two.UNIT
        _,T=source.wave_at(x,T,v);k,h=parent.at(t,self.mt)
        L=self.M[k]/source.UNIT;R=self.M[k+1]/source.UNIT
        return T@np.linalg.cholesky((1-h)*(L@L.T)+h*(R@R.T))
    def bounds(self):
        C=self.centers
        marks=np.unique(np.vstack([g['q'] for g in self.guards]),axis=0)
        ds=lambda x,y:sum((d-round(d))**2 for d in (F(float(a))-F(float(b)) for a,b in zip(x,y)))
        out=[]
        for mult in (.78,.47):
            v=[]
            for i,c in enumerate(C):
                stops=[ds(c,p) for p in marks if ds(c,p)>0]+[ds(c,p)/4 for j,p in enumerate(C) if i!=j]
                start=int(4096*min(.215,mult*np.sqrt(float(min(stops)))))
                while start>0 and any(F(start,4096)**2>=z for z in stops):start-=1
                if start<=0:raise ArithmeticError('no protected disk at the actual prior obstruction')
                v.append(start)
            out.append(v)
        return np.asarray(out,dtype=np.int64)
    def endpoint_budget(self):
        radius=max(sum(abs(int(v)) for v in row) for row in self.K[-1].reshape(-1,3))
        radius=F(radius,self.den)
        op=lambda M,d:F(max(sum(abs(int(v)) for v in row) for row in M),d)
        f=[F(int(v),two.UNIT) for v in self.first[-1]];h=[F(int(v),two.UNIT) for v in self.second[-1]]
        radius=f[8]*(radius*op(self.A[-1],parent.DEN)+sum(abs(v) for v in f[5:8])/abs(f[3]))
        radius=h[8]*(radius+sum(abs(v) for v in h[5:8])/abs(h[3]))*op(self.M[-1],source.UNIT)
        old=self.d['endpoints'][CHOICE];m=min(F(n,b) for _,n,b in old['signed'])
        cap=1+min(F(1,16),max(F(0),(m-F(3,10))*self.cap/radius*F(15,16)))
        cap_units=cap.numerator*UNIT//cap.denominator
        return radius,cap_units,old


def log_congruences(G,H):
    # Positive symmetric J satisfying J G J^T=H, written without a matrix logarithm backend.
    s=np.sqrt(np.linalg.det(G)*np.linalg.det(H));den=np.sqrt(np.einsum('bij,bji->b',G,H)+2*s)
    J=(H+s[:,None,None]*np.linalg.inv(G))/den[:,None,None]
    val,V=np.linalg.eigh(J)
    if np.min(val)<=0:raise ArithmeticError('nonpositive congruence')
    return np.log(val),V


def shift(q,centers,radii,logval,vec,amount,style):
    x=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();active=np.zeros(len(q),bool)
    for j,c in enumerate(centers):
        z=(q-c+.5)%1-.5;r=radii[j]/4096;dist=np.linalg.norm(z,axis=1);ix=np.flatnonzero(dist<r)
        if not len(ix):continue
        if np.any(active[ix]):raise ValueError('overlapping real material disks')
        active[ix]=True;v=amount*logval[j]
        L=2*(1+max(abs(v))) if style==1 else max(.67,2*max(0.,v.max()))
        u=np.clip(np.log(r/np.maximum(dist[ix],1.e-100))/L,0,1)
        weight=u**3*(10-15*u+6*u*u);slope=30*u**2*(1-u)**2/L
        A=(vec[j]*v)@vec[j].T
        E=(vec[j][None]*np.exp(weight[:,None]*v)[:,None,:])@vec[j].T
        zz=z[ix];loggrad=-(slope/np.maximum(1.e-150,dist[ix]**2))[:,None]*zz
        newj=(np.eye(2)[None]+loggrad[:,:,None]*(zz@A)[:,None,:])@E
        J[ix]=newj;x[ix]=(c+np.einsum('bi,bij->bj',zz,E))%1
    return x,J,active


def metric(W,T):
    Z=W@T;g=Z@Z.swapaxes(1,2);b=.5*(g[:,0,0]+g[:,1,1]);a=np.hypot(.5*(g[:,0,0]-g[:,1,1]),g[:,0,1]);return b-a,b+a


def phase(t):return np.clip((t-.67)/.22,0,1)**2*(3-2*np.clip((t-.67)/.22,0,1))


def corrected(a,q,T,t,s,rr,amount,style,targets=None):
    if amount==0 or t<=.67:return s*T
    GT=a.frame(a.centers,t) if targets is None else targets
    G=(s*GT)@(s*GT).swapaxes(1,2);v,V=log_congruences(G,a.Hs)
    x,J,ix=shift(q,a.centers,a.ranges[rr],v,V,amount*phase(t),style)
    if not np.any(ix):return s*T
    out=T.copy();out[ix]=J[ix]@a.frame(x[ix],t)
    return s*out


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);a=World(p);qfn=parent.core.parent.points
    radius,endcap,old=a.endpoint_budget()
    angles=2*np.pi*np.arange(28)/28;u=np.stack([np.cos(angles),np.sin(angles)],axis=1)
    q=np.unique(np.vstack([qfn((43,53),.211),qfn((39,41),.711),a.centers,
          *((c+(R/4096)*f*u)%1 for c,R in zip(a.centers,a.ranges[0]) for f in (.18,.39,.62,.82,1.08))]),axis=0)
    W=np.linalg.inv(np.linalg.cholesky(a.target(q)));knots=np.unique(np.r_[0.,.67,.89,a.mt,np.linspace(.7,1.,33),1.])
    # The first exact-center law repairs the prior obstruction independently of its global merit.
    kinds=[(0,0.,0,False),(0,1.,0,False),(0,.5,0,False),(1,1.,0,False),(0,1.,1,False),
           (0,1.,0,True),(0,.5,0,True),(1,1.,0,True),(0,0.,0,True)]
    rows=[]
    for t in knots:
        T=a.frame(q,t);GT=a.frame(a.centers,t);f=[]
        for rr,v,style,free in kinds:
            if not free or t<=.67:f.append(UNIT);continue
            s=1.
            for _ in range(2):
                U=corrected(a,q,T,t,s,rr,v,style,GT);m,M=metric(W,U)
                s=max(1.,min(1.075,s*np.sqrt(2/(m.min()+M.max()))))
                if t==1.:s=min(s,endcap/UNIT)
            f.append(max(UNIT,min(endcap if t==1. else 2*UNIT,int(round(s*UNIT)))))
        rows.append(f)
    laws=np.array(rows,dtype=np.int64).T.copy()
    if np.any(laws[:,0]!=UNIT) or np.any(laws<UNIT) or np.any(laws[:,-1]>endcap):raise ValueError('terminal and full tube scale')
    ep=[]
    for law in laws:
        off=F(int(law[-1])-UNIT,UNIT)*radius;sig=[]
        for sign,x,y in old['signed']:
            value=F(x,y)-off/a.cap;sig.append([sign,value.numerator,value.denominator])
        if not all(10*x>3*y for _,x,y in sig):raise ArithmeticError('lost old signed witnesses')
        ep.append(dict(signed=sig,image=old['image']))
    np.savez_compressed(o/PAR,parent=RUN,sha256=HASH,choice=CHOICE,unit=UNIT,knots=knots,positive_physical_scales=laws,
                        true_material_centers=a.centers,radii4096=a.ranges,material_kinds=np.array(kinds))
    D=dict(finished=False,parent=RUN,source_zip=HASH,choice=CHOICE,static_tensor=a.d['static_reference'],initial_D=a.ep['D_rational'],
           radius=a.d['radius'],terminal_position_budget=[radius.numerator,radius.denominator],endpoints=ep,
           centers=a.centers.tolist(),radii_4096=a.ranges.tolist(),complete_fixed_anchors=True,
           mathematical_terminal_center_windows={'full_amount':[1.,1.],'targets':['fixed section','fixed section','true initial at the same material']})
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    sh=(41,43);qh=qfn(sh,.591);formref=np.asarray(a.d['reference_area_periods'][1:]).reshape(2,2);wh=np.linalg.inv(np.linalg.cholesky(formref))
    qf=np.unique(np.vstack([q,qfn((71,73),.371),qfn((67,61),.819),qfn((47,53),.113),*(np.asarray(g['q']) for g in a.guards)]),axis=0)
    W=np.linalg.inv(np.linalg.cholesky(a.target(qf)))
    ts=np.unique(np.r_[a.tk,knots,a.ft,a.st,(a.tk[:-1]+a.tk[1:])/2,(np.arange(173)+.333)/173,(np.arange(151)+.799)/151])
    low=np.full(len(laws),np.inf);high=-low.copy();where=np.zeros((len(laws),2,3));intrinsic=[[] for _ in laws];centers=[]
    for i,t in enumerate(ts):
        T=a.frame(qf,t);GT=a.frame(a.centers,t);j,b=parent.at(t,knots);samples={}
        if t in knots[::5] or t==1.:Th=a.frame(qh,t)
        else:Th=None
        for k,(rr,v,style,free) in enumerate(kinds):
            s=((1-b)*laws[k,j]+b*laws[k,j+1])/UNIT
            key=(0,0,0,1.) if t<=.67 else (rr,v,style,float(s))
            if key not in samples:
                U=corrected(a,qf,T,t,s,rr,v,style,GT);samples[key]=metric(W,U)
            m,M=samples[key];lo=m.argmin();hi=M.argmax()
            if m[lo]<low[k]:low[k]=m[lo];where[k,0]=[t,*qf[lo]]
            if M[hi]>high[k]:high[k]=M[hi];where[k,1]=[t,*qf[hi]]
            if t==1.:
                Z=corrected(a,a.centers,GT,t,s,rr,v,style,GT);CS=np.linalg.inv(np.linalg.cholesky(a.Hs));me,Me=metric(CS,Z)
                centers.append([k,me.tolist(),Me.tolist()])
                if v==1. and max(np.max(abs(me-1)),np.max(abs(Me-1)))>1e-8:raise ArithmeticError('failed true center congruence')
            if Th is not None:
                # All material maps fix the marking and all spatial scales are constant on a section.
                # The marked period matrix stays equal analytically, so only one Hodge solve is needed.
                if k==0:
                    law=parent.PeriodicForms(Th.reshape(*sh,2,3));E=np.linalg.eigvalsh(wh@law.H@wh.T)
                    summary=[float(t),float(law.area),float(E[0]),float(E[1])]
                intrinsic[k].append([float(t),s*s*summary[1],*summary[2:]])
        if (i+1)%160==0:D.update(priced=i+1,lower=low.tolist(),upper=high.tolist());save()
    peak=np.maximum(1-low,high-1);win=min((j for j in range(1,len(laws)) if peak[j]<peak[0]-1e-8),key=lambda j:peak[j],default=None)
    physical=min((j for j in range(1,len(laws)) if np.any(laws[j]!=UNIT) and kinds[j][1] and peak[j]<min(peak[0],peak[-1])-1e-8),
                 key=lambda j:peak[j],default=None)
    D.update(finished=True,best_joint=physical,best_registration_or_scale=win,grid=[len(ts),len(qf)],lower=low.tolist(),upper=high.tolist(),
             peaks=peak.tolist(),where=where.tolist(),terminal_center_checks=centers,area_and_marked_periods=intrinsic);save()
    print('three repaired real material obstructions and full positive physical scales',win,physical,D['grid'],low,high,centers,flush=True)
    for i in sorted({0,1,*([win] if win is not None else []),*([physical] if physical is not None else [])}):
        print('true three disk and physical price',i,where[i],ep[i],flush=True)


if __name__=='__main__':main()
