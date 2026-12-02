"""Evaluate a smooth three-parameter radial bending against the two angular metric components of the real shoulder."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BPoly,CubicHermiteSpline
from scipy.optimize import root

from affine_macro_cartan import field_data
from affine_macro_model import modification
from annulus_lobatto import fl


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def outer(u,v):return u[...,None]*v
def length(v):return np.sqrt((v*v).sum(axis=-1))
def normalize(v):return v/length(v)[...,None]
def inner(u,v):return (u*v).sum(axis=-1)
def nodal_rule(N):
    u,w=leggauss(N);u=(1+u)/2;w=w/2
    # Integrate the local interpolating polynomial from each span's start to each quadrature node.
    P=np.polynomial.legendre.legvander(2*u-1,N-1);M=np.empty_like(P)
    for j in range(N):
        c=np.zeros(N);c[j]=1
        poly=np.polynomial.Legendre(c).integ();M[:,j]=(poly(2*u-1)-poly(-1))/2
    return u,w,M@np.linalg.inv(P)


def end_data(field,geometry,theta,Qn,mean_z,rs):
    f,_,_,r,jets,means,hsha=field_data(field,geometry)
    R=float(f['R']);first=np.flatnonzero(r>=1e-5)[0];r=r[first:]
    gj=[np.asarray(v[first:],dtype=float) for v in jets]
    h=BPoly.from_derivatives(r,np.stack(gj,axis=1))
    m=CubicHermiteSpline(r,means[0][first:],means[1][first:])
    y,wg,I=nodal_rule(Qn);dt=np.diff(r);rr=r[:-1,None]+dt[:,None]*y
    k=2*np.arange(1,len(f['Hphysical'])+1);C=np.cos(np.outer(k,theta));S=-k[:,None]*np.sin(np.outer(k,theta))
    def deriv(rad):
        zz=rad.reshape(-1);x=zz/R;x2=x*x
        w=float(fl.K)*zz*(1-2*x2/3+x2*x2/5);wp=float(fl.K)*(1-x2)**2
        dw,dp=modification(zz,w,wp,f['coefficients']);w=(w+dw)[:,None];wp=(wp+dp)[:,None]
        p=w+m(zz)[:,None]+h(zz,1)@C;pr=wp+m(zz,1)[:,None]+h(zz,2)@C
        q=h(zz)@S;E=1+w*w;D=1-p*p/E-(q/zz[:,None])**2
        a=np.sqrt(E-p*p);ar=(w*wp-p*pr)/a
        om=(q/zz[:,None])*(p*w*wp-E*pr)/(a*a*np.sqrt(E*D))
        return a,ar,p,pr,om
    aa,_,_,_,om=deriv(rr)
    om=om.reshape(*rr.shape,-1);aa=aa.reshape(*rr.shape,-1)
    dphi=dt[:,None]*np.einsum('ioj,o->ij',om,wg)
    prev=np.vstack((np.zeros((1,len(theta))),np.cumsum(dphi,axis=0)[:-1]))
    mid=theta+prev[:,None,:]+dt[:,None,None]*np.einsum('pq,iqj->ipj',I,om)
    hx=r[0]*np.cos(theta)+np.einsum('i,ipj,p->j',dt,aa*np.cos(mid),wg)
    hy=r[0]*np.sin(theta)+np.einsum('i,ipj,p->j',dt,aa*np.sin(mid),wg)
    ae,ar,p,pr,oe=[v[0] for v in deriv(r[-1:])];pos=theta+dphi.sum(axis=0);co,si=np.cos(pos),np.sin(pos)
    endpoint=np.column_stack((hx,hy,mean_z-gj[0][-1]@C))
    tangent=rs*np.column_stack((ae*co,ae*si,-p));acc=rs**2*np.column_stack((ar*co-ae*oe*si,ar*si+ae*oe*co,-pr))
    return endpoint,tangent,acc,hsha


def shapes(t):
    h=t*t*(3-2*t);l=t*t*(t-1);a=t*t*(1-t)**2;b=a*(2*t-1)
    return h,l,a,b


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ('field','geometry','tensor','cap','registration','out'):ap.add_argument('--'+n,type=Path,required=True)
    ap.add_argument('--angles',type=int,default=128);ap.add_argument('--order',type=int,default=6);ap.add_argument('--spans',type=int,default=240)
    ap.add_argument('--frozen-parameters',type=Path);ap.add_argument('--parameter-polynomial',type=Path);ap.add_argument('--angle-shift',type=float,default=0.)
    ap.add_argument('--fixed-target',type=Path,required=True);ap.add_argument('--physical',type=Path,required=True)
    args=ap.parse_args();nt=args.angles;regs=read(args.registration)
    assert regs['field']==sha(args.field) and regs['cap']==sha(args.cap) and regs['tensor']==sha(args.tensor)
    with np.load(args.tensor) as z:
        knots=z['knots'][-args.spans-1:];sj=z['jets'][:,:,-args.spans-1:]
        rm=z['radius_jets'][1,0,-1];odd=z['odd'];even=z['even'];assert z['radius_jets'][2,0,-1]==0
        assert knots[0]>z['lift_width']
        from true_profile import TrueTurns,v as mp_exact
        phys=read(args.physical);assert phys['fixed_target_independent_of_auxiliary_mesh']
        fixed=read(args.fixed_target);model=TrueTurns(fixed,z);warp=z['chart_warp'].item();end=z['physical_end'].item()
        hp=np.array([float(model.coordinate(mp_exact(float(s)))[1].mid) for s in knots])
        radius=np.array([float(model.jets(mp_exact(float(s)))[0].mid) for s in knots])
    step=1e-18;theta=(np.arange(nt)+args.angle_shift)*2*np.pi/nt+1j*step;az=np.column_stack((-np.sin(theta),np.cos(theta),theta*0))
    vert=np.array([0.,0.,1.]);m=len(odd)
    H=np.column_stack((np.cos(np.outer(theta,odd)),np.sin(np.outer(theta,odd)),np.ones(nt),np.cos(np.outer(theta,even))))
    C=np.einsum('ak,dks->asd',H[:,:m],sj[:,:m]);S=np.einsum('ak,dks->asd',H[:,m:2*m],sj[:,m:2*m])
    Z=np.einsum('ak,dks->asd',H[:,2*m:],sj[:,2*m:])
    org=np.stack((C,S,Z),axis=-1);endo,vend,aend,hs=end_data(args.field,args.geometry,theta,args.order,sj[0,2*m,-1],rm)
    assert hs==regs['physical_height_jets']
    qn,wg,_=nodal_rule(args.order);dt=np.diff(knots);width=knots[-1]-knots[0]
    pt=knots[:-1,None]+dt[:,None]*qn;wgt=np.outer(dt,wg).ravel();t=(pt.ravel()-knots[0])/width
    h,l,A,B=shapes(t);deform=[];vartheta=[];vedge=[];vs_s=[];vs_t=[];answers=[];p_theta=[];jaccond=[];errs=[]
    frozen=None;position_padding=[];position_padding_theta=[]
    assert not (args.parameter_polynomial and args.frozen_parameters)
    if args.parameter_polynomial:
        spec=read(args.parameter_polynomial)
        assert spec['cap']==regs['cap'] and spec['field']==regs['field'] and spec['tensor']==regs['tensor'] and spec['spans']==args.spans
        frozen=np.zeros((nt,3),dtype=complex)
        for k,c,d,v in spec['coefficients_hex']:
            assert k>=0 and k%2==0
            frozen[:,:2]+=np.cos(k*theta)[:,None]*np.array([float.fromhex(c),float.fromhex(d)])
            frozen[:,2]+=np.sin(k*theta)*float.fromhex(v)
    elif args.frozen_parameters:
        parent=read(args.frozen_parameters.with_suffix('.json'));assert sha(args.frozen_parameters)==parent['arrays']
        assert parent['cap']==regs['cap'] and parent['tensor']==regs['tensor'] and parent['spans']==args.spans
        with np.load(args.frozen_parameters) as z:params=z['parameters'];tg=z['theta'];assert tg[0]==0.
        N=len(tg);coef=np.fft.rfft(params,axis=0)/N
        p=coef[0].real.copy();frozen=np.broadcast_to(p,(nt,3)).astype(complex).copy()
        frozen[:,2]=0
        for k in range(2,len(coef),2):
            a=(1 if 2*k==N else 2)*coef[k]
            frozen[:,:2]+=np.cos(k*theta)[:,None]*a[:2].real
            frozen[:,2]-=np.sin(k*theta)*a[2].imag
    for j in range(nt):
        cs=BPoly.from_derivatives(knots,org[j]);vs=cs(pt.ravel(),1)
        T,D=org[j,-1,1:];V,Ac=vend[j],aend[j];u=normalize(T);v=normalize(V)
        du=(D-u*inner(u,D))/length(T);dv=(Ac-v*inner(v,Ac))/length(V)
        den=1+inner(u,v);cross=np.cross(u,v);qe=cross/den
        qp=(np.cross(du,v)+np.cross(u,dv)-qe*(inner(du,v)+inner(u,dv)))/den
        lam=length(V)/length(T);ld=lam*(inner(V,Ac)/inner(V,V)-inner(T,D)/inner(T,T))
        def get(params,t,vs):
            h,l,A,B=shapes(t);scale=(lam-1)*h+width*ld*l
            q=outer(h,qe)+outer(width*l,qp)-outer(params[0]*A+params[1]*B,az[j])+outer(params[2]*A,vert)
            f=np.cross(q,vs)
            dv=outer(2*(1+scale)/(1+inner(q,q)),f+np.cross(q,f))+outer(scale,vs)
            return dv
        def eq(params):return wgt@get(params,t,vs)-(endo[j]-org[j,-1,0])
        if j==0:x0=[.0013,.0115,0.]
        else:x0=answers[-1]
        if frozen is None:ansv=root(lambda params:eq(params).real,x0,tol=1e-10).x
        else:ansv=frozen[j].real
        er=eq(ansv)
        error=length(er.real);errs.append(float(error))
        if frozen is None:assert error<2e-11
        J=np.column_stack([(eq(ansv+1j*step*e).imag-er.imag)/step for e in np.eye(3)])
        ant=np.linalg.solve(J,-er.imag/step) if frozen is None else frozen[j].imag/step;p_theta.append(ant)
        jaccond.append(np.linalg.svd(J,compute_uv=False));answers.append(ansv)
        d=get(ansv+1j*step*ant,t,vs).reshape(len(dt),len(qn),3)
        shifts=np.vstack((np.zeros((1,3)),np.cumsum(dt[:,None]*np.einsum('ijk,j->ik',d,wg),axis=0)))
        pad=(endo[j]-org[j,-1,0])-shifts[-1] if frozen is not None else np.zeros(3)
        position_padding.append(pad.real);position_padding_theta.append(pad.imag/step)
        ts=(knots-knots[0])/width; b0=ts**3*(10-15*ts+6*ts**2);db=30*ts**2*(1-ts)**2/width;ddb=60*ts*(1-ts)*(1-2*ts)/width**2
        shifts+=outer(b0,pad);deform.append(shifts.real);vartheta.append(shifts.imag/step)
        ts=(knots-knots[0])/width;raw=get(ansv,ts,org[j,:,1,:])
        vedge.append(raw.real+outer(db,pad.real))
        vs_t.append(get(ansv+1j*step*ant,ts,org[j,:,1,:]).imag/step+outer(db,pad.imag/step))
        vsp=get(ansv,ts+1j*step/width,org[j,:,1,:]+1j*step*org[j,:,2,:].real)
        vs_s.append((vsp.imag-raw.imag)/step+outer(ddb,pad.real))
    X=np.asarray(deform);ds=np.asarray(vedge)
    bt=org[:,:,0].imag/step;dtheta=np.asarray(vartheta);bs=org[:,:,1].real;newt=bt+dtheta;news=bs+ds
    E=inner(bs,bs);F=inner(bs,bt);G=inner(bt,bt);es=inner(news,news)-E;fs=inner(news,newt)-F;gs=inner(newt,newt)-G
    old_perimeter=np.sqrt(G).mean(axis=0);new_perimeter=length(newt).mean(axis=0)
    circle_metric_change=(new_perimeter/old_perimeter)**2-1
    err_g=abs(gs)/G;err_f=abs(fs)/np.sqrt(E*G)
    where=lambda z:[int(v) for v in np.unravel_index(np.argmax(z),z.shape)]
    freq=np.fft.fftfreq(nt,1/nt)
    dt2=np.fft.ifft(np.fft.fft(dtheta,axis=0)*(1j*freq)[:,None,None],axis=0).real
    coeff=-np.r_[odd**2,odd**2,0,even**2]
    source_tt=np.stack([np.einsum('ak,ks->as',H[:,la:lb].real*coeff[None,la:lb],sj[0,la:lb,:]) for la,lb in ((0,m),(m,2*m),(2*m,sj.shape[1]))],axis=-1)
    u=np.clip(4*knots/end-3,0,1)
    ee=warp*(1-u**3*(10-15*u+6*u**2));ep=-warp*30*u**2*(1-u)**2*4/end
    us=-.5*np.outer(np.sin(2*theta.real),ep);ut=1-np.outer(np.cos(2*theta.real),ee)
    target=np.stack((hp**2+radius**2*us**2,radius**2*us*ut,radius**2*ut**2),axis=-1)
    arrays=args.out.with_suffix('.npz')
    np.savez_compressed(arrays,theta=theta.real,knots=knots,displacement=X,ds=ds,dtheta=dtheta,parameters=answers,
        parameters_theta=p_theta,jacobian_singular=jaccond,source_position=org[:,:,0].real,source_s=bs,source_theta=bt,
        target_Gram=target,target_definition=sha(args.fixed_target),target_transfer=sha(args.physical),source_ss=org[:,:,2].real,source_st=org[:,:,1].imag/step,source_tt=source_tt,dss=vs_s,dst=vs_t,dtt=dt2,cap=regs['cap'],field=regs['field'],tensor=regs['tensor'])
    out=dict(field=regs['field'],metric=regs['metric'],registration=sha(args.registration),cap=regs['cap'],tensor=regs['tensor'],
             source=sha(Path(__file__)),arrays=sha(arrays),frozen_parameter_source=sha(args.parameter_polynomial or args.frozen_parameters) if args.parameter_polynomial or args.frozen_parameters else None,angular_shift=args.angle_shift,position_padding_max=float(max(map(length,position_padding))),position_padding_theta_max=float(max(map(length,position_padding_theta))),angular_rays=nt,radial_quadrature_order=args.order,spans=args.spans,fixed_target=sha(args.fixed_target),physical_transfer=sha(args.physical),
             endpoint_pos_max=max(errs),minimum_shooting_singular=float(np.min(jaccond)),max_parameter_abs=np.max(abs(np.array(answers)),axis=0).tolist(),
             original_rim_to_new_max=float(np.max(length(X[:,-1]))),relative_radial_Gram_change=float(np.max(abs(es)/E)),
             relative_mixed_Gram_change=float(err_f.max()),mixed_at=where(err_f),relative_angular_Gram_change=float(err_g.max()),
             angular_at=where(err_g),perimeter_metric_change_abs=float(max(abs(circle_metric_change))),worst_perimeter_span=int(np.argmax(abs(circle_metric_change))),derivative_method='analytic complex extension of physical jets, integral and parameter Jacobian; implicit differentiation p_theta=-J^-1 F_theta',selected_source='true annular height and physical radial derivatives, direct smooth Cartan radial integration above the micro radius with identity start; independently evaluated same-g shoulder tensor',
             scope='Floating diagnostic of a three-parameter continuous-angle ansatz. Native micro contributions and quadrature/truncation require interval audit. Large transverse defects identify the remaining equations.')
    args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    print(json.dumps(out))
if __name__=='__main__':main()
