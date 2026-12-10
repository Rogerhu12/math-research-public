"""Solve the squared-radius equation on an attained cap and integrate its actual periodic Cartesian position."""
from pathlib import Path
from types import SimpleNamespace
import sys
import json
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.spatial.transform import Rotation
from r940_fit_the_single_squared_radius_of_the_fixed_sphere_with_true_signed_focal_cones_and_the_finite_gauss_polynomial import Metric,Disk,proposal,square_jet,sym
from r940_repair_the_entire_real_macro_cap_by_equator_fixed_gauss_supports_with_both_signed_radius_pencils_and_one_registered_initial_metric import Parent,report,price,R,raw,normalized,oriented
from r940_advance_the_actual_macro_clock_from_a_saved_partial_waist_preparation_with_every_rejected_curvature_foot_in_the_next_cone import Bank,distinct

class World:
    def __init__(self,root,aux):
        self.M=Parent(root,aux);s=report(aux,'equator-fixed-supports-on-the-complete-macro-sphere-and-signed-ray-metric.json')
        if abs(float(s['input_q'])-self.M.start)>1e-13:raise ValueError('wrong signed world')
        if s['steps']:
            last=s['steps'][-1];self.q=float(last['q']);self.c=np.asarray(last['coeff'])
        elif s['initial']['focus']<1 and s['initial']['ordinary']<1.000003 and s['initial']['opposite']>.999997:
            self.q=self.M.start;self.c=np.zeros(self.M.fields.n)
        else:raise ValueError('no independently admitted support branch')
        self.t=self.q-self.M.start;self.disc=Disk(6);self.hot=distinct(self.M.contacts,19)
    def world(self,y,u):
        data=self.M.field(np.asarray(y),np.asarray(u),self.t)
        if not np.any(self.c):return data
        a,x,h=self.M.embedded(np.asarray(y),np.asarray(u),self.t,self.c,data);return a,x,data[2]
    def pack(self,y,u):
        a,x,w=self.world(y,u);j=self.disc(y,u,w)
        return a,x,w,j

class Table:
    def __init__(self,W,n,m,h):
        b=Bank(W.M,n,m,h,W.hot);self.y=b.y;self.u=b.u;self.pole=b.pole
        self.initial,self.X,self.w,self.loads=W.pack(self.y,self.u);self.metric=Metric(self.initial)
        H,v,D,p,f=self.metric.price(self.X,None,None)
        self.scale=1+abs(self.metric.K)*abs(p)+np.linalg.norm(D,axis=(1,2))**2
    def evaluate(self,c):
        _,_,D,p,R0=self.metric.price(self.X,self.loads,c);return abs(R0)/self.scale,R*np.max(abs(np.linalg.eigvalsh(D)),axis=1)/np.sqrt(np.maximum(p,1e-20)),p
    def picks(self,c,n=30):
        a,b,p=self.evaluate(c);return set(np.argsort(a)[-n:])|set(np.argsort(b)[-n:])|set(np.argsort(p)[:5])
    def summary(self,c):
        a,b,p=self.evaluate(c);return [float(a.max()),float(b.max()),float(p.min())]

def flat_spin(w):
    # w is the three independent entries (omega, eta, zeta) of U^T U_y.
    return np.column_stack((w[:,2],-w[:,1],w[:,0]))

def frame_field(W,nr,nu,cc):
    nodes=np.linspace(0.,.965,nr+1);h=nodes[1];us=np.arange(nu)*2*np.pi/nu
    y,u=np.meshgrid((nodes[1:]+nodes[:-1])/2,us,indexing='ij')
    A,X,w,J=W.pack(y.ravel(),u.ravel());A=raw(w,A);X=raw(w,X);J=raw(w,J);metric=Metric(A)
    T=A[:,2];length=np.linalg.norm(T,axis=1);T=T/length[:,None];V0=A[:,1];N=np.cross(T,V0);N/=np.linalg.norm(N,axis=1)[:,None]
    N*=np.where((N*A[:,0]).sum(axis=1)>0,1.,-1.)[:,None];V=np.cross(N,T)
    a=(A[:,1]*T).sum(axis=1);b=(A[:,1]*V).sum(axis=1);omega=(A[:,4]*V).sum(axis=1)/length
    if np.min(abs(b))<1e-9:raise ValueError('singular radial coframe')
    A0,F0,w0,J0=W.pack(np.zeros(nu),us)
    A0=raw(w0,A0);F0=raw(w0,F0);J0=raw(w0,J0);metric0=Metric(A0);inv0=np.linalg.inv(metric0.L)
    def boundary_frame(X,h=None):
        N,_,_=oriented(X);length=np.linalg.norm(X[:,2],axis=1);T=X[:,2]/length[:,None];V=np.cross(N,T)
        a=(X[:,1]*T).sum(axis=1);b=(X[:,1]*V).sum(axis=1);omega=(X[:,5]*V).sum(axis=1)/length
        if h is None:h=sym((X[:,3:]*N[:,None]).sum(axis=2))
        eta=h[:,1,1]/length;zeta=(h[:,0,1]-a*eta)/b
        return np.stack((T,V,N),axis=-1),flat_spin(np.c_[omega,eta,zeta]),length,a,b
    initial,spinx,_,_,_=boundary_frame(F0);out=[];diagnostics=[]
    inv=np.linalg.inv(metric.L)
    nrctrl=W.disc.rad.c.shape[0]
    moment_ids=[nrctrl*j+k for j in (0,1,2,3,5,6) for k in (2,5,8)]
    tests=J[:,:,moment_ids]
    if np.max(abs(tests.reshape(nr,nu,6,-1)[-1]))>2e-12:raise ValueError('a compact test reaches the open polar cut')
    vv,vd,vh=metric.intrinsic(tests)
    area=h*(2*np.pi/nu)*length*abs(b)
    for c in cc:
        hh,v,D,p,res=metric.price(X,J,c)
        if min(p)<=0:out.append(None);diagnostics.append(dict(min_p2=float(min(p))));continue
        II=(inv@D@inv.transpose(0,2,1))/np.sqrt(p)[:,None,None];eta=II[:,0,1]/length;zeta=(II[:,0,0]-a*eta)/b
        w3=flat_spin(np.column_stack((omega,eta,zeta))).reshape(nr,nu,3)
        h0,v0,D0,ps0,_=metric0.price(F0,J0,c);jet0=square_jet(F0)+J0@c
        _,sping,l0,a0,b0=boundary_frame(A0,(inv0@D0@inv0.transpose(0,2,1))/np.sqrt(ps0)[:,None,None])
        boundary_vec=np.einsum('nij,nj->ni',initial,spinx-sping)
        q0=jet0[:,2]/l0;Z0=np.c_[q0,(jet0[:,1]-a0*q0)/b0,np.sqrt(ps0)]
        origin_error=float(np.linalg.norm(np.einsum('nij,nj->ni',initial,Z0)-F0[:,0],axis=1).max())
        data=square_jet(X)+J@c;vu=data[:,2]/length
        Z=np.c_[vu,(data[:,1]-a*vu)/b,np.sqrt(p)].reshape(nr,nu,3)
        density=(b*length*res/(p*np.sqrt(p))).reshape(nr,nu)
        avec=boundary_vec.copy();signed_gram=0.;angle_error=0.;position_error=0.;freq=np.fft.fftfreq(nu,d=1/nu)
        U=initial.copy();pos=F0[:,0].copy();rows=[pos.copy()]
        for i in range(nr):
            half=Rotation.from_rotvec(.5*h*w3[i]).as_matrix();mid=U@half
            ah=a.reshape(nr,nu)[i,:,None];bh=b.reshape(nr,nu)[i,:,None];lh=length.reshape(nr,nu)[i,:,None]
            direction=ah*mid[:,:,0]+bh*mid[:,:,1];Fmid=np.einsum('nij,nj->ni',mid,Z[i])
            rate=density[i,:,None]*Fmid
            du=np.cross(avec+.5*h*rate,Fmid);avec+=h*rate
            one=du/lh;rows_g=np.stack((mid[:,:,0]+one,mid[:,:,1]-ah*one/bh),axis=1)
            signed_gram=max(signed_gram,float(abs(np.linalg.eigvalsh(rows_g@rows_g.transpose(0,2,1))-1).max()))
            fourier=np.fft.ifft(np.fft.fft(Fmid,axis=0)*(1j*freq[:,None]),axis=0).real
            angle_error=max(angle_error,float(np.linalg.norm(fourier-lh*mid[:,:,0]-du,axis=1).max()))
            position_error=max(position_error,float(np.linalg.norm(Fmid-(pos+.5*h*direction),axis=1).max()))
            pos+=h*direction
            U=mid@half;rows.append(pos.copy())
        out.append(np.stack(rows))
        speed=np.linalg.norm(A[:,1],axis=1).reshape(nr,nu)
        omega_abs=(length*abs(b)*abs(res)/p*np.sqrt(2*hh/p)).reshape(nr,nu)
        component=np.sqrt(1+(a/b)**2).reshape(nr,nu)/length.reshape(nr,nu)
        first=np.zeros(nu);second=np.zeros(nu);relative=0.
        for j in range(nr):
            second+=speed[j]*h*(first+.5*h*omega_abs[j])
            first+=h*omega_abs[j];aa=second*component[j];relative=max(relative,float(max(2*aa+aa*aa)))
        grad2=(v*v).sum(axis=1)
        contracted=np.einsum('na,nabk,nb->nk',v,vh,v)
        lap=vh[:,0,0]+vh[:,1,1]
        weak=vv*(1-2*metric.K*hh+1.5*metric.K*grad2)[:,None]+np.einsum('nak,na->nk',vd,v)+.5*(contracted-lap*grad2[:,None])
        strong_moments=area@(vv*res[:,None]);weak_moments=area@weak
        diagnostics.append(dict(compact_test_columns=moment_ids,strong_moments=strong_moments.tolist(),
                   first_jet_weak_moments=weak_moments.tolist(),
                   strong_weak_midpoint_gap=float(abs(strong_moments-weak_moments).max()),raw_scalar_residual=float(max(abs(res))),minimum_support=float(np.sqrt(min(p))),
                   midpoint_first=float(first.max()),midpoint_second=float(second.max()),
                   midpoint_relative_interior_term=float(relative),initial_position_change=origin_error,
                   initial_angular_frame_error=float(np.linalg.norm(boundary_vec,axis=1).max()),
                   midpoint_signed_cartesian_gram=signed_gram,angular_fourier_crosscheck=angle_error,
                   integrated_vs_algebraic_position=position_error))
    return nodes,us,out,diagnostics

def cutoff(y,a,b):
    x=np.clip((y-a)/(b-a),0.,1.);f=x**3*(10+x*(-15+6*x))
    d=30*x*x*(1-x)**2/(b-a);dd=60*x*(1-x)*(1-2*x)/(b-a)**2
    return f,d,dd

class Position:
    def __init__(self,nodes,data):
        self.n=data.shape[1];self.k=np.fft.fftfreq(self.n,d=1/self.n);coef=np.fft.fft(data,axis=1)/self.n
        self.nodes=nodes;self.coef=coef;self.f=make_interp_spline(nodes,coef,k=5)
    def six(self,y,u,w):
        y=np.asarray(y);x=np.clip(y,self.nodes[0],self.nodes[-1]);A,B,C=cutoff(y,0.,.024);a,b,c=cutoff(y,.80,.965)
        weight=A*(1-a);dweight=B*(1-a)-A*b;ddweight=C*(1-a)-2*B*b-A*c
        Z=np.exp(1j*u[:,None]*self.k);parts=[]
        for d in range(3):
            coeff=self.f(x,nu=d)
            parts.append(np.stack([np.einsum('nka,nk->na',coeff,Z*(1j*self.k)**j).real for j in range(3-d)],1))
        u0,u1,u2=parts;p,du,duu=u0[:,0],u0[:,1],u0[:,2];dy,dyu=u1[:,0],u1[:,1];dyy=u2[:,0]
        w0=weight[:,None];w1=dweight[:,None];w2=ddweight[:,None]
        return normalized(w,np.stack((w0*p,w0*dy+w1*p,w0*du,w0*dyy+2*w1*dy+w2*p,w0*dyu+w1*du,w0*duu),axis=1))

def phys(A,X,R0,pole,balls=False):
    s,e,f=price(np.stack((A,X)),R0,balls)
    n=np.cross(X[:,1],X[:,2]);n/=np.linalg.norm(n,axis=1)[:,None]
    q=dict(g=float(max(s['peak'],pole)),focus=float(max(s['focal'])),support=float(min(s['support'])),mirror=float(min(X[:,0,2]-R0*abs(n[:,2]))))
    if balls:q.update(ordinary=float(max(v[0] for v in s['held_ordinary_and_opposite'])),opposite=float(min(v[1] for v in s['held_ordinary_and_opposite'])))
    return q,int(f[-1].argmax())

def track(W,P,a,y,u):
    best=0.
    for st in (.009,.003,.0009,.00022):
        yy=np.unique(np.clip(np.r_[y+st*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0.,1-4e-7));uu=u+st*4*np.arange(-1,2)
        yb,ub=np.meshgrid(yy,uu);ys=yb.ravel();us=ub.ravel();A,X,w=W.world(ys,us);X=X+a*P.six(ys,us,w)
        f=price(np.stack((A,X)),R)[-1][-1];j=int(f.argmax())
        if f[j]>best:best,y,u=float(f[j]),float(ys[j]),float(us[j])
    return [best,y,u]

def cancel_whole_scalar_moment(W,c,held):
    # Subtract the initial exact identity. The fixed material area and complete cylinder cancel identically.
    q,w=np.polynomial.legendre.leggauss(32);v=(1+q)/2;nt=69
    y,u=np.meshgrid(1-v*v,2*np.pi*(np.arange(nt)+.298)/nt,indexing='ij')
    A,X,wr,loads=W.pack(y.ravel(),u.ravel());M=Metric(A)
    area=np.repeat(2*v*w*2*np.pi/nt,nt)*wr[0]*wr[1]*np.linalg.norm(np.cross(A[:,1],A[:,2]),axis=1)
    H0,v0,_,_,_=M.price(A,None,None);H,dh,D,p,rr=M.price(X,loads,c)
    h,d,S=M.intrinsic(loads);mu=area*M.K
    debt=float(mu@(-2*(H-H0)+1.5*((dh*dh).sum(axis=1)-(v0*v0).sum(axis=1))))
    linear=mu@(-2*h+3*np.einsum('na,nak->nk',dh,d));quad=1.5*mu@(d*d).sum(axis=1)
    scale=np.max(np.linalg.norm(S,axis=(1,2)),axis=0)+np.max(np.linalg.norm(d,axis=1),axis=0)
    options=[]
    for j,(a,b) in enumerate(zip(quad,linear)):
        if abs(a)<1e-15:
            roots=[] if abs(b)<1e-15 else [-debt/b]
        else:
            disc=b*b-4*a*debt
            if disc<0:continue
            qq=-.5*(b+np.copysign(np.sqrt(disc),b));roots=[qq/a]
            if qq:roots.append(debt/qq)
        for z in roots:
            if np.isfinite(z):options.append((abs(z)*scale[j],int(j),float(z)))
    cand=[];meta=[]
    for _,j,z in sorted(options)[:6]:
        cc=c.copy();cc[j]+=z;summary=held.summary(cc)
        meta.append(dict(column=j,coefficient=z,weak_moment=debt+linear[j]*z+quad[j]*z*z,independent=summary))
        if summary[2]>R*R and summary[1]<1.03:cand.append(cc)
    return cand,dict(initial_subtracted_weak_moment=debt,strong_quadrature=float(area@rr),alternatives=meta)

def marked_cap_paths(W):
    from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import rim
    marks=np.exp(.5j*np.pi*np.arange(4));old,final,*_=rim(W.M.S.p,np.angle(marks)%(2*np.pi),1.)
    pairs=[(i,j) for i in range(4) for j in range(i)]
    def length(z0,z1,z2,n):
        nodes,weights=np.polynomial.legendre.leggauss(n)
        # Split at the midpoint. No sampled node lies at the polar singularity of a diameter.
        t=np.r_[(nodes+1)*.25,(nodes+3)*.25];weight=np.tile(.25*weights,2)
        z=(1-t)**2*z0+2*t*(1-t)*z1+t*t*z2
        dz=2*(1-t)*(z1-z0)+2*t*(z2-z1)
        if min(abs(z))<2e-7:raise ValueError('split this material test curve at its polar crossing')
        y=1-abs(z)**2;u=np.angle(z)%(2*np.pi);b=W.M.pack(y,u);A=raw(b.wfull,b.left)
        dy=-2*(z.conjugate()*dz).real;du=(z.conjugate()*dz).imag/abs(z)**2
        return float(weight@np.linalg.norm(A[:,1]*dy[:,None]+A[:,2]*du[:,None],axis=1))
    path=[]
    for i,j in pairs:
        z0,z2=marks[i],marks[j];m=(z0+z2)/2;normal=1j*(z2-z0)/abs(z2-z0)
        ctrls=[m]+[m+t*normal for t in (-.78,-.43,-.18,.18,.43,.78) if abs(m+t*normal)<=1.]
        trial=[length(z0,v,z2,16) for v in ctrls];ix=int(np.argmin(trial));v=ctrls[ix]
        values=[length(z0,v,z2,n) for n in (32,64)]
        end=float(np.linalg.norm(final[i,0]-final[j,0]))
        chains=[];R0=.205084
        for count in (13,25,49,97):
            t=np.linspace(0.,1.,count+1);zz=(1-t)**2*z0+2*t*(1-t)*v+t*t*z2
            if min(abs(zz))<1e-8:continue
            b=W.M.pack(np.clip(1-abs(zz)**2,0.,1.),np.angle(zz)%(2*np.pi));x=b.left[:,0]
            d=np.linalg.norm(np.diff(x,axis=0),axis=1)
            if max(d)>=2*R0:continue
            bound=float(np.sum(2*R0*np.arcsin(d/(2*R0))))
            chains.append(dict(intervals=count,max_chord=float(max(d)),reach_conditional_distance=bound))
        path.append(dict(marks=[i,j],terminal_chord=end,control=[float(v.real),float(v.imag)],
                         closed_init_path_quadratures=[trial[ix]]+values,conditional_chord_chains=chains,
                         relative_chord_to_path=(end/values[-1])**2-1))
    return path

def whole_graph_tests(W,cc,n,k):
    ab,weights=np.polynomial.legendre.leggauss(n);r=(ab+1)/2
    y,u=np.meshgrid(1-r*r,2*np.pi*(np.arange(k)+.313)/k,indexing='ij')
    A,X,w,J=W.pack(y.ravel(),u.ravel());M=Metric(A)
    area=np.repeat(2*r*weights*(2*np.pi/k),k)*w[0]*w[1]*np.linalg.norm(np.cross(A[:,1],A[:,2]),axis=1)
    delta=square_jet(X)-square_jet(A);K=M.K;answer=[]
    # Both mirror caps are included. The unchanged cylinder has K=Q=0.
    for c in cc:
        h,v,D=M.intrinsic((delta+J@c)[:,:,None]);v=v[:,:,0];U=(v*v).sum(axis=1)
        Q=np.linalg.det(D[:,:,:,0])+K*U;rows=[]
        for a in (.1,1.,10.,100.,1000.):
            fac=(1+a*U)**-1.5;val=float(area@(K*fac));full=float(area@((K+a*Q)*fac))
            estimate=abs(4*np.pi-val)/(a*float(area@fac))
            rows.append(dict(a=a,weighted_curvature=val,graph_total=full,scalar_lower_quadrature_only=estimate))
        answer.append(dict(gauss_total=float(area@K),cases=rows,actual_Q_peak=float(max(abs(Q)))))
    return answer

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=World(root,aux);W=Table(M,18,29,.267);H=Table(M,30,47,.623)
    c=np.zeros(M.disc.n);seq=[c.copy()];hist=[];sets=[x.picks(c,18) for x in (W,H)];trust=.0013
    sample=np.unique(np.linspace(0,len(H.y)-1,135,dtype=int));selftest=Metric(H.initial[sample])
    tests=[selftest.translation_test(H.initial[sample])]
    for k in range(3):
        A=H.initial[sample].copy();A[:,0,k]+=.21;tests.append(selftest.translation_test(A))
    load=H.loads[sample];Xtest=H.X[sample];dch=np.random.default_rng(931).normal(size=len(c))*.00021
    hh,v,D,p,f=selftest.price(Xtest,load,c);L,A,S=selftest.intrinsic(load);E=S@dch;dv=A@dch
    da=L@dch;line=D[:,1,1]*E[:,0,0]+D[:,0,0]*E[:,1,1]-2*D[:,0,1]*E[:,0,1]-2*selftest.K*(da-(v*dv).sum(axis=1))
    q=np.linalg.det(E)+selftest.K*(dv*dv).sum(axis=1)
    g=selftest.price(Xtest,load,dch)[-1];tests.append(float(np.max(abs(f+line+q-g)/(1+abs(f)+abs(g)))))
    if max(tests)>5e-8:raise ArithmeticError(('intrinsic scalar initial world self and translation audit',tests))
    def score(z):
        rules=[B.summary(z) for B in (W,H)]
        return max(a[0]+4*max(0.,a[1]-.998)+4*max(0.,R*R-a[2]) for a in rules)
    print('COMPLETE SCALAR GAUSS ON ACTUAL CAP AND ITS EXACT TRANSLATION GAUGES',M.q,tests,W.summary(c),H.summary(c),flush=True)
    for i in range(12):
        step=proposal((W,H),sets,c,R,trust,.00012)
        if step is None:trust*=.55;continue
        good=None;rate=score(c)
        for l in range(7):
            z=c+2.**-l*step;val=score(z)
            for B,S in zip((W,H),sets):S.update(B.picks(z,4))
            if val<rate-2e-9 and (good is None or val<good[0]):good=val,z,l
        if good:
            _,c,l=good;seq.append(c.copy());trust=min(.008,trust*1.25)
            np.savez_compressed(out/'actual-scalar-cap-fields.npz',coeff=np.stack(seq),q=M.q,initial_source='114')
            hist.append([i,l,W.summary(c),H.summary(c)]);print('FINITE GAUSS STEP ON ONE REAL MATERIAL SPHERE',hist[-1],flush=True)
        else:trust*=.55
        if trust<8e-6:break
    B=Table(M,47,73,.439)
    ranked=sorted(range(len(seq)),key=lambda i:B.summary(seq[i])[0]);extra,moment=cancel_whole_scalar_moment(M,seq[ranked[0]],B)
    moment['parent_index']=int(ranked[0]);seq.extend(extra)
    np.savez_compressed(out/'actual-scalar-cap-fields.npz',coeff=np.stack(seq),q=M.q,initial_source='114')
    order=sorted(range(1,len(seq)),key=lambda i:B.summary(seq[i])[0])[:2];ids=[0]+order
    n,u,rows,bridge=frame_field(M,100,59,[seq[i] for i in ids]);save=dict(q=M.q,tests=tests,midpoint_bridge_interior_only=bridge,scalar=hist,integral_scalar_candidates=moment,held=[[i,B.summary(seq[i])] for i in ids],world=[])
    file=out/'squared-radius-fixed-metric-and-whole-cartesian-frame-reconstruction.json';file.write_text(json.dumps(save))
    saved_paths=list(aux.rglob('a-prior-intrinsic-test-of-all-four-fifth-sphere-terminal-marks.json'))
    if len(saved_paths)!=1:raise ValueError('the actual initial marked-distance receipt must be inherited')
    save['four_terminal_chords_vs_initial_paths']=json.loads(saved_paths[0].read_text())['paths']
    print('TRUE TERMINAL CHORDS VS INITIAL MARKED CAP PATHS',save['four_terminal_chords_vs_initial_paths'],flush=True)
    file.write_text(json.dumps(save))
    save['graph_curvature_quadratures']=[whole_graph_tests(M,[seq[i] for i in ids],n0,k0) for n0,k0 in ((30,63),(41,89))]
    file.write_text(json.dumps(save));print('ACTUAL TWO CAP GRAPH GAUSS BONNET QUADRATURES',save['graph_curvature_quadratures'],flush=True)
    if rows[0] is None:return
    A=B.initial;X=B.X;orig=phys(A,X,R,B.pole,True)[0]
    y0,u0=np.meshgrid(n,u,indexing='ij');_,Yref,_=M.world(y0.ravel(),u0.ravel());Yref=Yref[:,0].reshape(rows[0].shape)
    for j,i in enumerate(ids):
        if rows[j] is None:continue
        for kind,delta in [('direct',rows[j]-Yref)]+([('increment',rows[j]-rows[0])] if j else []):
            P=Position(n,delta);D=P.six(B.y,B.u,B.w)
            for amp in (1.,.5,.25,.125,.0625,.03125):
                st,foot=phys(A,X+amp*D,R,B.pole,True);st.update(kind=kind,i=i,amplitude=amp)
                st['tracked']=track(M,P,amp,float(B.y[foot]),float(B.u[foot]));st['focus']=max(st['focus'],st['tracked'][0])
                st['ready']=bool(st['g']<orig['g']-3e-8 and st['focus']<1 and st['mirror']>=0 and st['ordinary']<1.000003 and st['opposite']>.999997 and st['support']>R)
                save['world'].append(st);file.write_text(json.dumps(save));print('PHYSICAL RECONSTRUCTED CLOSED CAP',st,flush=True)
                if st['ready']:
                    path=[]
                    for a in np.linspace(0.,amp,9):
                        b,jj=phys(A,X+a*D,R,B.pole,True);hit=track(M,P,a,float(B.y[jj]),float(B.u[jj]));b['focus']=max(b['focus'],hit[0]);path.append(b)
                        if b['focus']>=1 or b['ordinary']>=1.000003 or b['opposite']<=.999997 or b['support']<=R or b['mirror']<0:break
                    st['path']=path;file.write_text(json.dumps(save))
                    if len(path)==9 and path[-1]['focus']<1 and path[-1]['ordinary']<1.000003 and path[-1]['opposite']>.999997 and path[-1]['support']>R and path[-1]['mirror']>=0:
                        old=save.get('selected')
                        if old is None or st['g']<old['g']:
                            save['selected']=dict(i=i,kind=kind,amplitude=amp,g=st['g']);np.savez_compressed(out/'selected-genuine-cartesian-scalar-frame-cap.npz',nodes=n,coefficients=P.coef,amplitude=amp,q=M.q,scalar=seq[i],kind=kind)
                    file.write_text(json.dumps(save))
if __name__=='__main__':
    a,b,c=map(Path,sys.argv[1:4])
    if len(sys.argv)>4 and sys.argv[4]=='--initial-paths-only':
        c.mkdir(exist_ok=True);M=Parent(a,b);ans=marked_cap_paths(SimpleNamespace(M=M))
        (c/'a-prior-intrinsic-test-of-all-four-fifth-sphere-terminal-marks.json').write_text(json.dumps(dict(D0_lower=2.05084207789,conditional_reach=.205084,paths=ans)))
        for row in ans:print('TRUE FIXED INITIAL PATH TO TERMINAL WAIST',row,flush=True)
    else:main(a,b,c)
