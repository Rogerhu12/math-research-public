#!/usr/bin/env python3
"""Recover physical first/cubic branches using three canonical conical lengths.

The source is the measured d=.44 long-cone branch of the global fifth receipt.
All fixed curved blocks keep their own canonical potential. Two new straight
segments meet the old peak and valley and the true outgoing cone can shorten.
The far sphere, its physical radius and its polar angle are reconstructed fresh.
The initial and final checks reuse the full Cartesian-polynomial polar jet solver.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy.integrate import solve_ivp
from scipy.optimize import root
import r938_global_fifth_continuation_between_three_actual_cubic_materials as lineage

GLOB='0c8d31402089d39816ee2c2e789b2c9fbdfd89f926758b2884c1504009d76f31'
BASE='0.44 longer cone'
ORDERS=((2,),(0,4),(2,6),(0,4,8),(2,))
JLIST=(1,2,4,6,8,10,4)
WAIST=.1175
TAU=2*np.pi


def vec(x):
    return float(np.asarray(x).reshape(-1)[0])


class Material:
    def __init__(self,selected):
        self.selected=selected
        row=np.array(selected['parameters'])[None];beta=np.array([selected['beta']])
        self.blocks=[]
        p0=1.
        with lineage.physical_material(selected['cone'],selected['recovery']):
            source=list(lineage.fifth.pair.intervals('two',None,row,beta))
        for i,(width,angle) in enumerate(source):
            width=vec(width)
            if width<0: raise ValueError('negative original material interval')
            if width>0:
                def physical(x,y,angle=angle,width=width):
                    b=vec(angle(x)[0])
                    return np.array([-width*np.cos(b),width*np.sin(b)/y[0]**2])
                iv=solve_ivp(physical,(0,1),(p0,0.),rtol=3e-13,atol=2e-15,
                             method='DOP853',max_step=.08,dense_output=True)
                if not iv.success:raise ValueError(iv.message)
                p0=iv.y[0,-1]
                def coeff(x,iv=iv,angle=angle,width=width):
                    b,n=angle(x);b=vec(b);n=vec(n);p=vec(iv.sol(x)[0]);sy=np.sin(b)
                    return width*sy/p**2,p**3*n/sy**3
                if i==7:
                    self.cone=float(iv.y[1,-1])
                    if abs(coeff(.4)[1])>1e-10:raise ValueError('wrong physical far cone index')
                    self.blocks.append((2,None))
                else:self.blocks.append((None,coeff))
            if i in (3,4):
                if abs(vec(angle(1)[1]))>2e-10:raise ValueError('new cut is not C2 conical')
                self.blocks.append((i-3,None))
        if abs(p0-np.sin(row[0,0]))>3e-11 or not hasattr(self,'cone'):
            raise ValueError('original source moment or canonical cone differs')
        self.dimensions=np.array([.28,.28,self.cone+.25])
        self.cache={}

    def lens(self,L):
        L=np.asarray(L).copy();L[...,2]+=self.cone
        return L

    def tape(self,n):
        if n not in self.cache:
            self.cache[n]=[(port,None if port is not None else
                np.array([coeff(i/(2*n)) for i in range(2*n+1)])) for port,coeff in self.blocks]
        return self.cache[n]


def rk_batch(mat,L,n,clock,mode,Y,H=None,sample=None):
    for idx,tab in mat.tape(n):
        if idx is not None:
            sz=L[:,idx]
            if mode=='hom':
                Y[::2]+=np.asarray(JLIST)[:,None]*Y[1::2]*sz
                continue
            seq=np.array([[1.,0.]]*(2*n+1));dt=sz/n
        else:seq=tab;dt=1/n
        def rhs(v,P):
            g,q=P
            return g*clock(v,q,H)
        for j in range(n):
            p0,pm,pe=seq[2*j:2*j+3]
            a=rhs(Y,p0);b=rhs(Y+dt*a/2,pm);c=rhs(Y+dt*b/2,pm);e=rhs(Y+dt*c,pe)
            if sample is not None:sample(Y,p0[1]);sample(Y+dt*b/2,pm[1])
            Y=Y+dt*(a+2*b+2*c+e)/6
        if sample is not None:sample(Y,seq[-1,1])
    return Y


def homogeneous(z,q,H):
    w=np.empty_like(z);k=np.array(JLIST)[:,None]
    w[::2]=k*z[1::2];w[1::2]=k*q*z[::2]
    return w


def init(n):
    z=np.zeros((2*len(JLIST),n));z[::2]=1
    z[-2]=0.;z[-1]=1.
    return z


def clear_rhs(z,q,H):
    y,v,a,b,h,g,P,G,ip,ih,Z=z
    S=H+v*v;T=y*v
    delta=q*a*a-b*b
    mean=(y*y*b*b+v*v*a*a-4*y*v*a*b)/12
    W0=.5*S*(b*b+q*a*a);W4=.5*S*delta
    weight=4*a*S-2*b*T
    # P,G are D0 times the zero-waist particular pair. The two integrals
    # are D0^2 I_part and D0 I_hom respectively, with no division at D0=0.
    err=b*G+2*q*a*(mean+P/2)-a*(W0+W4/2)
    return np.array((v,q*y,2*b,2*q*a,4*g,4*q*h,4*G-.5*T*delta,
                     4*q*P-2*S*delta,weight*err,weight*(b*g+q*a*h),1/y**2))


def disk_cleared(y,v,a,H4,Bcleared):
    # Bcleared = D0 H4 times the regular second A4.
    u=(y+v)/2;w=(y-v)/2
    I=0*a
    for i,g in enumerate((6*u*u,8*u*w,2*w*w)):
        I+=g*((2*Bcleared-2*a*a*u*w*H4)/(i+3)-4*a*a*w*w*H4/(3*(i+4)))
    return a*a*I/2


def batch(mat,delta,n,geometry=False):
    L=mat.lens(np.atleast_2d(delta));Y=rk_batch(mat,L,n,homogeneous,'hom',init(len(L)))
    y,v=Y[:2];D=y*y-v*v;root=np.sqrt(np.maximum(1e-300,D))
    H4A=4*(Y[4]+Y[5]);H4B=4*(Y[12]+Y[13]);req=-root*H4B/(4*H4A)
    z=np.zeros((11,len(L)));z[[0,2,4]]=1
    geo=dict(min_y=np.full(len(L),np.inf),rad=np.hypot(1.,WAIST)+0*D,curv=1+0*D,rad_pair=np.hypot(1,req))
    def obs(z,q):
        y,v=z[:2];H=D+v*v
        geo['min_y']=np.minimum(geo['min_y'],y)
        with np.errstate(invalid='ignore',divide='ignore',over='ignore'):
            geo['rad']=np.maximum(geo['rad'],np.hypot(1/y,WAIST+root*z[-1]))
            geo['rad_pair']=np.maximum(geo['rad_pair'],np.hypot(1/y,req+root*z[-1]))
            geo['curv']=np.maximum(geo['curv'],np.maximum(root*y/np.sqrt(H),root*abs(q)*y**3/H**1.5))
    z=rk_batch(mat,L,n,clear_rhs,'force',z,D,obs if geometry else None)
    y,v,a,b,h,g,P,G,ip,ih,Z=z
    H4=4*(h+g);F4=4*(P+G);Bcleared=H4*P-F4*h
    net=ip*H4-F4*ih+disk_cleared(y,v,a,H4,Bcleared)
    out=dict(H2=2*(a+b),H4=H4,H6=6*(Y[6]+Y[7]),H8=8*(Y[8]+Y[9]),H10=10*(Y[10]+Y[11]),
             H4B=4*(Y[12]+Y[13]),N3=net,D0=D,A2=a,first_tail_V=v,first_tail_Y=y)
    if geometry:
        with np.errstate(invalid='ignore',divide='ignore'):
            pole=WAIST+root*Z+(1-v/y)/root
            rad=2*np.maximum(geo['rad'],abs(pole));curv=np.maximum(geo['curv'],root)
            pairD=2*np.maximum(geo['rad_pair'],abs(pole+req-WAIST))
            out.update(torsional4_required_physical_halfwidth=req,torsional4_sampled_D_for_positive_width=pairD,
                torsional4_sampled_curvature_D_over_10=curv*pairD/10,chi=root,waist4=-F4/(D*H4),true_I3=net/(D*D*H4),Dsample=rad,
                curvsample=curv,kappa_D_over_10=curv*rad/10,min_Y=geo['min_y'],
                old_oval_marked_lower_if_reached=.718175/rad,
                positive_tail=(D>0)&(y>0)&(geo['min_y']>0))
    return out


def single(vals):
    return {k:float(v[0]) for k,v in vals.items()}


def true_step(mat,L,fun,initial,tol,keep=False):
    z=np.array(initial,dtype=float);pieces=[]
    for k,c in mat.blocks:
        if k is None:
            def rhs(t,v,c=c):
                speed,q=c(t)
                return speed*fun(v,q)
        else:
            if L[k]==0:continue
            def rhs(t,v,k=k):return L[k]*fun(v,0.)
        sol=solve_ivp(rhs,(0.,1.),z,method='DOP853',rtol=tol,atol=tol*.003,
                      max_step=.125,dense_output=keep)
        if not sol.success: raise ValueError(sol.message)
        z=sol.y[:,-1]
        if keep:pieces.append((k,c,sol))
    return z,pieces


def direct(mat,delta,tol,geometry=True):
    L=mat.lens(np.asarray(delta))
    if np.min(L)<-1e-13:raise ValueError('left ordered physical cone lengths')
    lx=lambda y,q:homogeneous(y[:,None],q,None)[:,0]
    Y,_=true_step(mat,L,lx,init(1)[:,0],tol)
    y,v=Y[:2];H=y*y-v*v
    if y<=0 or H<=0:raise ValueError('lost true round tail')
    z=np.zeros(11);z[[0,2,4]]=1
    phi=lambda z,q:clear_rhs(z[:,None],q,np.array([H]))[:,0]
    zz,path=true_step(mat,L,phi,z,tol,True)
    y,v,a,b,h,g,P,G,ip,ih,Z=zz;H4=4*(h+g);F4=4*(P+G)
    N=ip*H4-F4*ih+disk_cleared(y,v,a,H4,H4*P-F4*h)
    if min(abs(H4),abs(y))<1e-9:raise ValueError('lost regular correction chart')
    c=-F4/(H*H4);B=(P+h*c*H)/H
    disk=disk_cleared(y,v,a,H4,H*H4*B)/(H**2*H4)
    d=np.arccos(np.clip(v/y,-1.,1.))
    old_disk=vec(lineage.new.spherical_integrals(np.array([a]),np.array([B]),np.array([d])))
    req=-np.sqrt(H)*(Y[12]+Y[13])/H4
    cap_rad=np.hypot(1.,WAIST);pair_rad=np.hypot(1.,req);kmax=1.;miny=1.
    for k,coeff,sol in path:
        for t in (np.linspace(0,1,121) if geometry else (0.,1.)):
            Q=sol.sol(t);Y0,V=Q[:2];sig=H+V*V
            q=0. if k is not None else coeff(t)[1]
            cap_rad=max(cap_rad,np.hypot(1/Y0,WAIST+np.sqrt(H)*Q[-1]));miny=min(miny,Y0)
            pair_rad=max(pair_rad,np.hypot(1/Y0,req+np.sqrt(H)*Q[-1]))
            kmax=max(kmax,np.sqrt(H)*Y0/np.sqrt(sig),np.sqrt(H)*abs(q)*Y0**3/sig**1.5)
    if miny<=0:raise ValueError('physical Y crossed zero')
    kap=max(kmax,np.sqrt(H));pole=WAIST+np.sqrt(H)*Z+(1-v/y)/np.sqrt(H)
    diam=2*max(cap_rad,abs(pole))
    pairD=2*max(pair_rad,abs(pole+req-WAIST))
    return dict(H2=2*(a+b),H4=H4,H4B=4*(Y[12]+Y[13]),torsional4_required_physical_halfwidth=req,
                torsional4_sampled_D_for_positive_width=pairD,torsional4_sampled_curvature_D_over_10=kap*pairD/10,
                H6=6*(Y[6]+Y[7]),H8=8*(Y[8]+Y[9]),
                H10=10*(Y[10]+Y[11]),N3=N,D0=H,chi=np.sqrt(H),
                I3=N/(H*H*H4),I3_annulus=ip/H**2+c*ih/H,I3_disk=disk,
                true_sphere_independent_integral=old_disk,sphere_integral_difference=disk-old_disk,
                A2=a,waist4=c,regular_disk_angle=d,Dsample=diam,curvsample=kap,
                kappa_D_over_10=kap*diam/10,old_oval_marked_lower_if_reached=.718175/diam)

def higher(mat,delta,low,tol,nu=40):
    H=low['D0'];dt=low['regular_disk_angle'];L=mat.lens(np.array(delta))
    angle=TAU*np.arange(nu)/nu;k=np.arange(11);C=np.cos(k[:,None]*angle);S=np.sin(k[:,None]*angle)
    c={1:{2:1.},2:{4:low['waist4']},3:{},4:{},5:{}}
    def advance(n):
        keys=[(i+1,j) for i,g in enumerate(ORDERS[:n]) for j in g]
        freq=np.array([j for i,j in keys]);N=len(keys)
        z=np.zeros(2+2*N+1);z[0]=1;z[2:2+N]=[c[i].get(j,0.) for i,j in keys]
        maps=[np.array([l for l,(i,j) in enumerate(keys) if i==o]) for o in range(1,n+1)]
        def rhs(z,q):
            y,v=z[:2];a=z[2:2+N];b=z[2+N:2+2*N];s=(H+v*v)/H;t=y*v/H;CC=t/s
            aa=[None];bb=[None];ww=[None];wf=np.zeros(N);spot=0.
            for idx in maps:
                mode=freq[idx];aa.append(a[idx]@C[mode]);bb.append(b[idx]@S[mode])
                order=len(aa)-1;forcing=np.zeros(nu)
                for i in range(1,order):
                    j=order-i
                    forcing+=bb[i]*bb[j]+q*aa[i]*aa[j]-aa[i]*ww[j]
                forcing*=s;ww.append(forcing)
                fj=(C[mode]@forcing/nu)*np.where(mode>0,2,1);wf[idx]=fj
                if order==n and 2 in mode:
                    spot=(4*a[0]-2*CC*b[0])*fj[np.flatnonzero(mode==2)[0]]
            return np.r_[v,q*y,freq*b-CC*wf,freq*(q*a-wf),spot]
        zz,_=true_step(mat,L,rhs,z,tol)
        sph=lineage.fifth.Sphere(angle,dt)
        aa=zz[2:2+N];bb=zz[2+N:2+2*N];data={};means={};terminal={}
        for i,idx in enumerate(maps,1):
            sph.step(i)
            for l in idx:
                j=freq[l]
                if j==0:continue
                ad,fd=sph.trace(i,j)
                if i==n:data[str(j)]=float(j*(aa[l]+bb[l])-fd-j*ad)
                sph.match(i,j,float(aa[l]))
            polar_l,_,_=sph.state(dt,i)
            if 0 in freq[idx]:
                means[str(i)]=float(aa[idx[freq[idx]==0]][0]-np.sin(dt)**2*np.mean(polar_l))
            terminal[str(i)]={str(freq[l]):[float(aa[l]),float(bb[l])] for l in idx}
        a1,b1=terminal['1']['2'];R=data.get('2');ann=zz[-1]
        out=dict(order=n,Robin=data,mean_seam=means,terminal=terminal,Wronskian_annulus=float(ann))
        if R is not None:
            m=maps[-1][freq[maps[-1]]==2][0];ra=2*(aa[m]+bb[m])
            rd=ra-R
            out.update(I=float(ann+a1*rd),minus_A_times_R=float(-a1*R),
                       Wronskian_difference=float(ann+a1*rd+a1*R))
        return out
    t=advance(3);c[3][6]=-t['Robin']['6']/low['H6']
    q=advance(4)
    for j in (4,8):c[4][j]=-q['Robin'][str(j)]/low['H'+str(j)]
    f=advance(5)
    return dict(true_third=t,true_fourth_particular=q,true_fifth=f,waist=c,
                I5=f['I'],R5=f['Robin']['2'])


def coefficients(A):
    # Chebyshev extrema in increasing order; solve each independent axis.
    n=A.shape[0];x=np.cos(np.pi*np.arange(n)/(n-1))
    T=ch.chebvander(x,n-1);z=A.copy()
    for axis in range(3):
        v=np.moveaxis(z,axis,0);v=np.linalg.solve(T,v.reshape(n,-1)).reshape(v.shape)
        z=np.moveaxis(v,0,axis)
    return z


def eval3(c,x,y,z):
    return ch.chebval3d(*np.broadcast_arrays(x,y,z),c)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--global-summary',required=True);ap.add_argument('--output',default='r938_canonical_port_branches.json')
    ap.add_argument('--state-dir',default='r938_canonical_port_states');ap.add_argument('--max-higher',type=int,default=9)
    args=ap.parse_args();start=time.perf_counter_ns();dest=Path(args.state_dir);dest.mkdir(parents=True,exist_ok=True)
    raw=Path(args.global_summary).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=GLOB:raise ValueError('different measured global fifth receipt')
    prev=json.loads(raw)
    p=next(q for q in prev['paths'] if q['name']==BASE)
    eligible=[t['state'] for t in p['steps'] if 'state' in t and 'geometry' in t['state']
              and t['state'].get('numerical_local_geometry_passing')]
    sel=min(eligible,key=lambda w:abs(w['I5']))
    mat=Material(sel);oldcone=mat.cone
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        input_sha256=GLOB,selected={k:sel[k] for k in ('parameters','beta','cone','recovery','I5')},
        original_canonical_cone=oldcone,fixed_curve_blocks=True,
        repeated_old_paths=0,polynomial_degrees=[10,10,10],all_lower=[],higher=[])
    def save():
        out['elapsed_ns']=time.perf_counter_ns()-start;lineage.flat.save(args.output,out)
    save()
    zero=np.zeros(3);cal=direct(mat,zero,8e-12);out['zero_port_source_check']=cal;save()
    orig=sel['real_spherical_lower']
    if abs(cal['D0']-1)>2e-7 or abs(cal['A2']-orig['A2'])>2e-5*(1+abs(orig['A2'])) or abs(cal['waist4']-orig['c4'])>3e-5*(1+abs(orig['c4'])):
        raise ValueError('canonical source does not recover actual selected first/second fields')
    # Independently validate the new canonical order-five transform on the archived
    # original material before using it for a different sign. This evaluates none
    # of the old material-parameter paths again.
    check=higher(mat,zero,cal,2e-10)
    out['independent_zero_port_fifth_check']=dict(I5=check['I5'],prior=sel['I5'],
        relative=abs(check['I5']-sel['I5'])/(1+abs(sel['I5'])),
        R32=check['true_third']['Robin']['2'],source_sphere_difference=cal['sphere_integral_difference'])
    save()
    if out['independent_zero_port_fifth_check']['relative']>8e-5:
        raise ValueError('canonical fifth operator fails the independent archived material')
    # Positive total lengths are mapped linearly from [-1,1]^3. Preserve
    # the measured far cone as the interior origin of signed increments.
    def coord(x):return (.5+.5*np.asarray(x))*mat.dimensions-np.array([0.,0.,oldcone])
    nodes=np.cos(np.pi*np.arange(11)/10);P=np.stack(np.meshgrid(nodes,nodes,nodes,indexing='ij'),-1).reshape(-1,3)
    R=batch(mat,coord(P),64);ncoef=coefficients(R['N3'].reshape(11,11,11))
    # A 2^3 tensor suffices for the homogeneous multiaffine polynomial.
    E=np.stack(np.meshgrid(*([[-1.,1.]]*3),indexing='ij'),-1).reshape(-1,3)
    er=batch(mat,coord(E),64)
    def multi(q):
        b=q.reshape(2,2,2)[::-1,::-1,::-1]
        return coefficients(b)
    hcoef=multi(er['H2']);h4coef=multi(er['H4']);h4bcoef=multi(er['H4B'])
    fn=dest/'fixed_block_trace_polynomials.npz'
    np.savez_compressed(fn,N3=ncoef,H2=hcoef,H4=h4coef,H4B=h4bcoef,angles=sel['parameters'],beta=sel['beta'],
        old_cone_arclength=sel['cone'],old_canonical_cone=oldcone,recovery=sel['recovery'],
        dimensions=mat.dimensions,nodes=nodes)
    out['coefficients']=dict(name=fn.name,sha256=hashlib.sha256(fn.read_bytes()).hexdigest())
    pts=2*np.random.default_rng(938092).random((13,3))-1
    vv=batch(mat,coord(pts),64);fine=batch(mat,coord(pts),144)
    out['polynomial_validation']={}
    for k,Cf in [('H2',hcoef),('H4',h4coef),('H4B',h4bcoef),('N3',ncoef)]:
        pred=eval3(Cf,*pts.T)
        out['polynomial_validation'][k]=dict(holdout_same_blocks=float(np.max(abs(pred-vv[k])/(1+abs(vv[k])))),
            fixed_input_finer_discretization=float(np.max(abs(pred-fine[k])/(1+abs(fine[k])))))
    save()
    def zscore(x,y):
        h0=eval3(hcoef,x,y,0.);h1=eval3(hcoef,x,y,1.)-h0
        return -h0/h1
    rows=[];unresolved=[]
    for x in -np.cos(np.pi*np.arange(49)/48):
        bounds=[-1.,1.]
        # Add every pole and both unit-cube exits of the Mobius first trace.
        for tag in ('den',-1.,1.):
            def fy(y):
                if tag=='den':return eval3(hcoef,x,y,1.)-eval3(hcoef,x,y,0.)
                return eval3(hcoef,x,y,tag)
            lo,hi=fy(-1.),fy(1.)
            if np.sign(lo)!=np.sign(hi) and hi!=lo:bounds.append(float(-(lo+hi)/(hi-lo)))
        den0=eval3(hcoef,x,-1.,1.)-eval3(hcoef,x,-1.,0.)
        den1=eval3(hcoef,x,1.,1.)-eval3(hcoef,x,1.,0.)
        siz=max(1.,np.max(abs(hcoef)))
        if max(abs(den0),abs(den1))<5e-13*siz:
            unresolved.append(dict(x=x,reason='elimination denominator vanishes over entire slice'))
        elif den0!=den1:
            y0=-(den0+den1)/(den1-den0)
            if abs(y0)<=1+1e-9 and abs(eval3(hcoef,x,y0,0.))<1e-9*siz:
                vals=eval3(ncoef,x,y0,nodes);scale=float(np.max(abs(vals)))
                if scale==0:unresolved.append(dict(x=x,y=y0,reason='whole vertical first/cubic component'))
                else:
                    for val in ch.chebroots(ch.chebfit(nodes,vals/scale,10)):
                        if abs(val.imag)<2e-5 and abs(val.real)<=1:
                            pt=coord([x,y0,val.real])
                            if max(abs(pt))>1e-6:rows.append(pt)
        bounds=sorted(set(bounds))
        for l,r in zip(bounds[:-1],bounds[1:]):
            if r-l<1e-10 or not abs(zscore(x,(r+l)/2))<1:continue
            # On this interval q=D(y) has one sign. D^10 times the restricted
            # numerator has degree <=20, even at an endpoint where D vanishes.
            ny=np.cos(np.pi*np.arange(21)/20);ys=(l+r)/2+(r-l)/2*ny
            Ds=eval3(hcoef,x,ys,1.)-eval3(hcoef,x,ys,0.)
            if np.min(abs(Ds))<1e-10*max(1,np.max(abs(Ds))):
                unresolved.append(dict(x=x,bounds=[l,r],reason='singular homogeneous branch end'));continue
            zs=zscore(x,ys);measure=eval3(ncoef,x,ys,zs)*(Ds/np.max(abs(Ds)))**10
            scale=np.max(abs(measure))
            if scale==0:
                unresolved.append(dict(x=x,bounds=[l,r],reason='identically vanishing sampled restricted polynomial'));continue
            fit=ch.chebfit(ny,measure/scale,20)
            # Extraneous nearly complex roots and isolated tangent roots are
            # retained for direct first/cubic correction rather than scored as solutions.
            for val in ch.chebroots(fit):
                if abs(val.imag)>2e-5 or abs(val.real)>1+1e-6:continue
                y=(l+r)/2+(r-l)/2*np.clip(val.real,-1,1);z=zscore(x,y)
                if abs(z)>1+1e-5:continue
                q=coord([x,y,z])
                if np.max(abs(q))<1e-6 or any(np.max(abs(q-a))<4e-5 for a in rows):continue
                rows.append(q)
    out['unresolved_degenerate_slices']=unresolved
    out['trial_count']=len(rows)
    rv=batch(mat,np.array(rows),144,True) if rows else {}
    for j,L in enumerate(rows):
        r={k:float(v[j]) for k,v in rv.items()}
        out['all_lower'].append(dict(deltas=L.tolist(),coarse=r))
    pos=[e for e in out['all_lower'] if e['coarse']['positive_tail'] and e['coarse']['torsional4_required_physical_halfwidth']>0]
    out['positive_torsional4_width_rows']=len(pos)
    out['positive_width_sampled_curvature_passing']=sum(e['coarse']['torsional4_sampled_curvature_D_over_10']<1 for e in pos)
    save()
    def quality(e):
        w=e['coarse']
        return (not bool(w['positive_tail']),w['kappa_D_over_10']>=1 or w['old_oval_marked_lower_if_reached']<=.3,
            abs(w['kappa_D_over_10']-.87))
    chosen=[]
    for entry in sorted(out['all_lower'],key=quality):
        if len(chosen)>=args.max_higher:break
        q=np.asarray(entry['deltas'])
        if any(max(abs(a-q)/mat.dimensions)<.03 for a in chosen):continue
        chosen.append(q)
        note=dict(predicted_deltas=q.tolist());out['higher'].append(note);save()
        try:
            scale3=max(1.,abs(orig['annulus_I'])+abs(orig['disk_I']))
            def F(v):
                pt=np.r_[q[0],v];z=batch(mat,pt[None],320)
                return np.array([z['H2'][0],z['N3'][0]/(z['D0'][0]**2*z['H4'][0]*scale3)])
            got=root(F,q[1:],tol=1e-10)
            new=np.r_[q[0],got.x]
            if np.min(mat.lens(new))<0 or max(abs(new-q)/mat.dimensions)>.12:raise ValueError('first/cubic correction left port neighborhood')
            def precise(v):
                s=direct(mat,np.r_[q[0],v],3e-11,False)
                return np.array([s['H2'],s['I3']/scale3])
            val=root(precise,new[1:],tol=1e-10);new=np.r_[q[0],val.x]
            low=direct(mat,new,4e-12);note.update(deltas=new.tolist(),true_lower=low)
            if abs(low['H2'])/(1+abs(low['A2']))>2e-7 or abs(low['I3'])/(1+abs(low['I3_disk'])+abs(low['I3_annulus']))>2e-7:
                raise ValueError('independent actual first/cubic match failed')
            if min(abs(low['H4']),abs(low['H6']),abs(low['H8']))<1e-7:
                raise ValueError('higher resonance in the retained physical chart')
            note['upper_jets']=higher(mat,new,low,2e-10)
        except (ValueError,FloatingPointError,OverflowError,np.linalg.LinAlgError) as e:
            note['reason']=str(e)
        save()
    out['status']='completed actual canonical port first/cubic branches and higher checks';save()
    print(json.dumps(dict(rows=len(rows),higher=len(chosen),elapsed=out['elapsed_ns'])),flush=True)


if __name__=='__main__':main()
