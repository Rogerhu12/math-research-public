#!/usr/bin/env python3
"""Signed changes of three actual inverse materials preserving their entire first trace.

The genuine closed surface, two lower compatibility equations, regular disk
and upper shape harmonics are reconstructed for each proposed fixed material.
Only two returned cubic roots and the single geometric candidate are read.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import lsq_linear
import r938_algebraic_canonical_cones_on_an_actual_cubic_material as ports

RECEIPT='04dc0889067655d7fd3d183d25d0aefb1dd633f15731416a104fdb9261e622a5'
ARCHIVE='ca7ff9a0040d4a88486b7db8e971bb77503fd6d9fa0ad3b822d295a7347b238c'
WAIST=.1175
SUPPORTS=((0,1,0),(0,1,1),(0,.61,0),(.15,.83,0),(.40,1,0),
          (0,.34,0),(.12,.54,0),(.34,.73,0),(.55,.91,0),(.68,1,0))
MODES=((2,),(0,4),(2,6),(0,4,8),(2,6,10))
FREQ=np.array(sum((list(k) for k in MODES),[]))
OFF=np.cumsum([0]+[len(k) for k in MODES])
X=Polynomial([0.,1.]);P0=64*X**3*(1-X)**3
P1=P0*(2*X-1)
BUBBLES=[(p,p.deriv(),p.deriv(2)) for p in (P0,P1)]


class Material:
    def __init__(self,row):
        a,b,c,i,j,k,h,pl=map(float,row)
        self.widths=np.array([.006,i,pl,j,k,h])
        self.lo=np.array([0,0,a,a,b,c]);self.hi=np.array([0,a,a,b,c,1])
        self.ends=np.r_[0.,np.cumsum(self.widths)]
        self.floor=.00601
        self.span=self.ends[-1]-self.floor
        controls=np.unique([self.floor+e*self.span for a,b,_ in SUPPORTS for e in (a,b)])
        self.cuts=[]
        for j,h in enumerate(self.widths):
            inside=controls[(controls>self.ends[j])&(controls<self.ends[j+1])]
            self.cuts.append(np.unique(np.r_[0.,(inside-self.ends[j])/h,1.]))
        self.cache={}
    def shape(self,seg,x):
        width=self.widths[seg];x=np.atleast_1d(x)
        S=x**3*(10-15*x+6*x*x);D=30*x*x*(1-x)**2
        w=self.lo[seg]+(self.hi[seg]-self.lo[seg])*S
        q=w*w-(self.hi[seg]-self.lo[seg])*D/(2*width)
        s=self.ends[seg]+x*width;floor=self.floor;span=self.span
        fps=[];delta=[]
        for a,b,kind in SUPPORTS:
            size=(b-a)*span;z=(s-floor-a*span)/size;ok=(z>0)&(z<1);zp=np.clip(z,0,1)
            _,pd,pdd=BUBBLES[kind];d=ok*pd(zp)/size;dd=ok*pdd(zp)/size**2
            # a_modified=a_original exp(f), a'/a=-2w exactly.
            fps.append(d);delta.append(-w*d+dd/4)
        return q,np.stack(fps,axis=1),np.stack(delta,axis=1)
    def table(self,n,c):
        if n not in self.cache:
            blocks=[]
            for j,h in enumerate(self.widths):
                nodes=np.unique(np.r_[np.linspace(0.,1.,n+1),self.cuts[j]])
                mesh=np.empty(2*len(nodes)-1)
                mesh[::2]=nodes
                mesh[1::2]=.5*(nodes[:-1]+nodes[1:])
                blocks.append((h*np.diff(nodes),*self.shape(j,mesh)))
            self.cache[n]=blocks
        return [(dt,q[:,None]+lin@c.T+.25*(ds@c.T)**2) for dt,q,ds,lin in self.cache[n]]
    def scalar(self,c):
        class One:
            def lens(self,v):return np.zeros(1)
        one=One();one.blocks=[]
        for j,h in enumerate(self.widths):
            for lo,hi in zip(self.cuts[j][:-1],self.cuts[j][1:]):
                local=Polynomial([lo,hi-lo])
                smooth=local**3*(10-15*local+6*local**2)
                slope=30*local**2*(1-local)**2
                change=self.hi[j]-self.lo[j]
                w=self.lo[j]+change*smooth
                q=w*w-change*slope/(2*h)
                s=self.ends[j]+h*local
                fp=Polynomial([0.]);fpp=Polynomial([0.])
                for weight,(a,b,kind) in zip(c,SUPPORTS):
                    size=(b-a)*self.span
                    t=(s-self.floor-a*self.span)/size
                    if not weight or not 0<t(.5)<1:continue
                    _,d,dd=BUBBLES[kind]
                    fp+=weight*d(t)/size
                    fpp+=weight*dd(t)/size**2
                power=(q-w*fp+(fpp+fp*fp)*.25).coef
                check=np.array([.08,.29,.53,.79,.94])
                raw,d,g=self.shape(j,lo+(hi-lo)*check)
                vector=raw+g@c+.25*(d@c)**2
                if np.max(abs(np.polynomial.polynomial.polyval(check,power)-vector)/(1+abs(vector)))>2e-9:
                    raise ValueError('independent restricted potential disagrees with the material recipe')
                def coeff(x,power=power,width=h*(hi-lo)):
                    return width,np.polynomial.polynomial.polyval(x,power)
                one.blocks.append((None,coeff))
        return one


def rk(qtab,Y,rhs,sample=None):
    for widths,Q in qtab:
        for i,dt in enumerate(widths):
            q,r,t=Q[2*i:2*i+3]
            a=rhs(Y,q);b=rhs(Y+.5*dt*a,r);c=rhs(Y+.5*dt*b,r);e=rhs(Y+dt*c,t)
            if sample:sample(Y,q);sample(Y+.5*dt*b,r)
            Y=Y+dt*(a+2*b+2*c+e)/6
        if sample:sample(Y,Q[-1])
    return Y


def angular_tensors():
    out=[]
    for j,g in enumerate(MODES):
        ca=np.zeros((len(g),OFF[j],OFF[j]));cb=ca.copy()
        for i in range(j):
            h=j-1-i
            for x,k in enumerate(MODES[i],OFF[i]):
                for y,l in enumerate(MODES[h],OFF[h]):
                    for z,r in enumerate(g):
                        ca[z,x,y]=.5*((k+l==r)+(abs(k-l)==r))
                        cb[z,x,y]=.5*((abs(k-l)==r)-(k+l==r))
        out.append((ca,cb))
    return out


ANG=angular_tensors()


def evaluate(m,C,n=28,nu=32):
    C=np.atleast_2d(C);nb=len(C);tab=m.table(n,C)
    z=ports.init(nb);Y=rk(tab,z,lambda v,q:ports.homogeneous(v,q,None))
    ys,vs=Y[:2];H=ys*ys-vs*vs;ok=(H>0)&(ys>0)
    safe=np.where(ok,H,1.);chi=np.sqrt(safe);j=np.array(ports.JLIST)
    R=j[:,None]*(Y[::2]+Y[1::2]);R4,R6,R8,R10=R[2:6]
    kap=np.ones(nb);rad=np.hypot(1.,WAIST)*np.ones(nb);miny=np.ones(nb)
    def geometric(z,q):
        y,v,height=z;return np.array([v,q*y,1/np.maximum(1e-14,y*y)])
    def obs(z,q):
        y,v,height=z;den=safe+v*v
        np.minimum(miny,y,out=miny);np.maximum(rad,np.hypot(1/np.maximum(y,1e-12),WAIST+chi*height),out=rad)
        np.maximum(kap,np.maximum(chi*y/np.sqrt(den),chi*abs(q)*y**3/den**1.5),out=kap)
    y,v,height=rk(tab,np.array([np.ones(nb),np.zeros(nb),np.zeros(nb)]),geometric,obs)
    ok&=miny>0;diam=2*np.maximum(rad,abs(WAIST+chi*height+(1-v/y)/chi));kap=np.maximum(kap,chi)
    d=np.arccos(np.clip(v/y,-1,1));u=2*np.pi*np.arange(nu)/nu
    c=np.zeros((len(FREQ),nb));c[0]=1.
    def run(o):
        count=OFF[o];freq=FREQ[:count,None];z=np.zeros((2*count+3,nb));z[0]=1.;z[2:2+count]=c[:count]
        def ode(z,q):
            y,v=z[:2];a=z[2:2+count];b=z[2+count:-1];W=np.zeros_like(a)
            S=(safe+v*v)/safe;T=y*v/(safe+v*v)
            for order in range(1,o):
                lo,hi=OFF[order:order+2];ca,cb=ANG[order]
                aa=a[:lo];bb=b[:lo];ww=W[:lo]
                # Small exact Fourier products, with row blocks stored contiguously.
                ab=(aa[:,None]*aa[None]*q-aa[:,None]*ww[None]).reshape(lo*lo,nb)
                b2=(bb[:,None]*bb[None]).reshape(lo*lo,nb)
                W[lo:hi]=S*(ca.reshape(hi-lo,-1)@ab+cb.reshape(hi-lo,-1)@b2)
            idx=OFF[o-1];spot=(4*a[0]-2*T*b[0])*W[idx] if o in (3,5) else 0*y
            return np.vstack((v,q*y,freq*b-T*W,freq*(q*a-W),spot))
        zz=rk(tab,z,ode);a=zz[2:2+count];b=zz[2+count:-1];tail={}
        for l in MODES[o-1]:
            if l:tail[l]=np.full(nb,np.nan)
        for col in np.flatnonzero(ok):
            sph=ports.lineage.fifth.Sphere(u,d[col])
            for ix,g in enumerate(MODES[:o]):
                sph.step(ix+1)
                for jj,k in enumerate(g,OFF[ix]):
                    if not k:continue
                    if ix+1==o:
                        ap,fp=sph.trace(ix+1,k)
                        tail[k][col]=k*(a[jj,col]+b[jj,col])-k*ap-fp
                    sph.match(ix+1,k,a[jj,col])
        return tail,a[0],zz[-1]
    r2,aa,_=run(2);c[2]=-r2[4]/R4
    r3,aa,i3=run(3);c[4]=-r3[6]/R6
    r4,aa,_=run(4);c[6]=-r4[4]/R4;c[7]=-r4[8]/R8
    r5,aa,i5=run(5);I3=-aa*r3[2];I5=-aa*r5[2]
    return dict(I3=I3,I5=I5,ann3=i3,ann5=i5,R2=R[1],R4=R4,R6=R6,R8=R8,R10=R10,
                c4=c[2],c6=c[4],c44=c[6],c48=c[7],c56=-r5[6]/R6,c510=-r5[10]/R10,
                chi=chi,A2=aa,end_Y=y,end_V=v,end_U=y*height,geometry_ok=ok,diam=diam,curv=kap,thick=diam*kap/10,macro=.718175/diam)


def all_upper(mat,lower,tol,nu=40):
    for k in (4,6,8,10):
        if abs(lower['H'+str(k)])<1e-9:raise ValueError('nonresonant correction column approaches zero for k='+str(k))
    previous=ports.ORDERS
    try:
        ports.ORDERS=MODES
        fields=ports.higher(mat,[0.],lower,tol,nu=nu)
    finally:
        ports.ORDERS=previous
    residual=fields['true_fifth']['Robin']
    fields['fifth_nonresonant_waist']={
        str(k):-residual[str(k)]/lower['H'+str(k)] for k in (6,10)}
    return fields


def scalars(s,i):
    return {k:float(v[i]) for k,v in s.items()}


def merit(z,scale):
    return np.column_stack((z['I3']/scale[0],z['I5']/scale[1],
           1.6*np.maximum(0,z['diam']/2.380-1),1.6*np.maximum(0,z['thick']/.990-1)))


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--inverse-summary',required=True)
    ap.add_argument('--input-states',required=True);ap.add_argument('--output',default='r938_signed_first_preserving_fifth.json')
    ap.add_argument('--state-dir',default='r938_signed_first_preserving_fifth_states');ap.add_argument('--steps',type=int,default=7)
    args=ap.parse_args();start=time.perf_counter_ns();raw=Path(args.inverse_summary).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=RECEIPT:raise ValueError('actual inverse summary differs')
    prev=json.loads(raw);fn=Path(args.input_states)/prev['state']['name']
    if prev['state']['sha256']!=ARCHIVE or hashlib.sha256(fn.read_bytes()).hexdigest()!=ARCHIVE:raise ValueError('actual inverse coefficient file differs')
    tab=np.load(fn,allow_pickle=False);P=tab['parameters'];ids=tab['ids']
    data=[]
    for tr in prev['crossing_trials']:
        if 'same_physical' not in tr:continue
        a,b=[P[np.flatnonzero(ids==i)[0]] for i in tr['endpoints']]
        row=(1-tr['t'])*a+tr['t']*b
        if np.max(abs(row-tr['parameters']))>2e-13:raise ValueError('cubic root interpolation no longer matches its two measured rows')
        data.append((str(tr['endpoints']),row,tr['same_physical']))
    r=next(x for x in prev['fixed_refinements'] if x['index']==2336)
    pp=P[np.flatnonzero(ids==2336)[0]]
    if not np.array_equal(pp,r['parameters']):raise ValueError('actual 2336 material differs')
    data.append(('2336',pp,r['independent_DOP853']))
    dest=Path(args.state_dir);dest.mkdir(parents=True,exist_ok=True);out=dict(
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),input_summary=RECEIPT,source_rows=ARCHIVE,
        historical_material_grid_repeated=0,new_first_root_searches=0,branches=[],
        fifth_scope='The pinned third-order resonant waist coefficient is zero. Outside the first and cubic zero locus the returned order-five residual is an extension for continuation. Compatibility of a closed fifth jet requires the lower equations as well.')
    def save():
        out['requested_cases']=3
        out['identified_cases']=len(data)
        out['started_cases']=len(out['branches'])
        out['baseline_cases']=sum('new_source_upper' in b for b in out['branches'])
        out['fixed_material_cases']=sum(b.get('status')=='complete' for b in out['branches'])
        out['elapsed_ns']=time.perf_counter_ns()-start
        ports.lineage.flat.save(args.output,out)
    if len(data)!=3 or len({v[0] for v in data})!=3:raise ValueError('the three measured distinct starting profiles were not recovered')
    save()
    for name,row,rawbase in data:
        m=Material(row);c=np.zeros(len(SUPPORTS));note=dict(name=name,parameters=row.tolist(),status='running',steps=[],refinements=[])
        out['branches'].append(note);save()
        try:
            initial=evaluate(m,c,72);base=scalars(initial,0)
            physical=ports.direct(m.scalar(c),[0.],3e-11)
            exact_amplitude=float(np.exp(-np.dot(m.widths,m.lo+m.hi)))
            def first_audit(low):
                return dict(closed_endpoint_A=exact_amplitude,numerical_A=low['A2'],
                            error_A=abs(low['A2']-exact_amplitude),Robin2=low['H2'])
            note['baseline_first_endpoint']=first_audit(physical)
            if abs(physical['I3']-rawbase['cube_unit'])>2e-7*(1+abs(rawbase['annulus_I'])+abs(rawbase['disk_I'])):
                raise ValueError('the true unmodified source cubic differs from the actual receipt')
            upper=all_upper(m.scalar(c),physical,1e-10)
            note.update(zero_controls=base,actual_source_independent=physical,previous_cubic=rawbase['cube_unit'],new_source_upper=upper)
            save()
            if abs(base['I5']-upper['I5'])>3e-3*(1+abs(upper['I5'])+abs(upper['true_fifth']['Wronskian_annulus'])):
                raise ValueError('independent baseline fifth does not match the Fourier tensor propagation')
            scale=np.array([max(.0001,abs(base['I3']),.015*abs(base['ann3'])),
                            max(.001,abs(base['I5']),.015*abs(base['ann5']))])
            trust=.15;stepwidth=.00022
            for it in range(args.steps):
                n=32 if it<3 else (48 if it<5 else 72)
                E=stepwidth*np.eye(len(c));atlas=np.vstack((c,c+E,c-E))
                z=evaluate(m,atlas,n);F=merit(z,scale);f=F[0];G=(F[1:1+len(c)]-F[1+len(c):]).T/(2*stepwidth)
                if not np.isfinite(G).all():raise ValueError('signed controls left real shape chart')
                sv=np.linalg.svd(G,compute_uv=False);damp=.002*max(.25,sv[0])
                dc=lsq_linear(np.vstack([G,damp*np.eye(len(c))]),np.r_[-f,np.zeros(len(c))],
                    bounds=(np.maximum(-trust,-1.8-c),np.minimum(trust,1.8-c)),tol=2e-10).x
                rates=2.**-np.arange(7);test=c+rates[:,None]*dc;trial=evaluate(m,test,n)
                score=np.linalg.norm(merit(trial,scale),axis=1);good=np.array(trial['geometry_ok'],bool)
                for k in ('R4','R6','R8','R10'):good&=trial[k]*base[k]>0
                score[~good]=np.inf;win=np.argmin(score)
                rec=dict(n=n,controls=c.tolist(),current=scalars(z,0),sensitivity=G.tolist(),singular_values=sv.tolist(),
                         full_step=dc.tolist(),trial_scores=[float(z) if np.isfinite(z) else None for z in score])
                # det[[Y,U],[V,U']]=1. These three entries fix the complete
                # unit-frequency transfer wherever Y>0. The diagnostic uses
                # the already evaluated atlas and is independent of the step.
                rows=np.stack([(z[key][1:1+len(c)]-z[key][1+len(c):])/(2*stepwidth)
                               for key in ('end_Y','end_V','end_U')])
                transfer=rows/np.maximum(np.linalg.norm(rows,axis=1,keepdims=True),1e-20)
                _,ts,right=np.linalg.svd(transfer,full_matrices=True)
                rank=int(np.sum(ts>1e-10*max(1.,ts[0])))
                free=right[rank:].T
                tangent=G[:2]@free
                rec['fixed_exterior_response']=dict(
                    rows_Y_V_U=rows.tolist(),unit_row_singular_values=ts.tolist(),estimated_rank=rank,
                    normalized_traces_singular_values_in_kernel=np.linalg.svd(tangent,compute_uv=False).tolist(),
                    full_normalized_trace_rows_in_kernel_coordinates=tangent.tolist(),
                    full_kernel_basis=free.tolist())
                note['steps'].append(rec)
                if score[win]<np.linalg.norm(f)*(1-1e-7):
                    c=test[win];rec.update(accepted_scale=float(rates[win]),actual=scalars(trial,win));trust=min(.4,trust*1.25)
                else:trust*=.35;rec['accepted_scale']=0.
                file=dest/('signed_'+str(len(out['branches']))+'.npz')
                np.savez_compressed(file,parameters=row,controls=c,supports=SUPPORTS,sensitivity=G,step=it,merit_scale=scale)
                note['checkpoint']=dict(name=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest());save()
                if trust<.004:break
            note['fixed_controls']=c.tolist()
            for n in (48,96,192):
                note['refinements'].append(dict(n=n,fields=scalars(evaluate(m,c,n,40),0)));save()
            physical=ports.direct(m.scalar(c),[0.],6e-12)
            top=all_upper(m.scalar(c),physical,2e-11,nu=56)
            note.update(final_independent=physical,actual_fixed_upper=top,fixed_first_endpoint=first_audit(physical),
                        sampled_lower_residual_screen=abs(physical['H2'])<1e-7 and abs(physical['I3'])<1e-6*(1+abs(physical['I3_annulus'])+abs(physical['I3_disk'])))
            ordered=note['refinements'][-1]['fields']
            note['fixed_independent_minus_finest']={
                key:float(value-ordered[key]) for key,value in (
                    ('I3',physical['I3']),('I5',top['I5']),('c56',top['fifth_nonresonant_waist']['6']),
                    ('c510',top['fifth_nonresonant_waist']['10']),('diam',physical['Dsample']),
                    ('curv',physical['curvsample']))}
            note['status']='complete'
            save()
        except (ValueError,OverflowError,FloatingPointError,ZeroDivisionError,np.linalg.LinAlgError) as ex:
            note.update(status='partial',stop=str(ex));save()
    completed=out['fixed_material_cases']
    out['status']='complete' if completed==len(data)==3 else 'partial'
    save()
    print(json.dumps({k:out[k] for k in ('status','requested_cases','started_cases','baseline_cases','fixed_material_cases','elapsed_ns')}),flush=True)


if __name__=='__main__':main()
