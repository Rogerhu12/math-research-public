"""Bound the y-rotation directly in unit asymptotic variables before crossing the parabolic strip."""
from pathlib import Path
import hashlib,json,math,sys

import numpy as np
from r940_initialize_the_homothetically_normalized_protected_beta_waist import initialize,Q,U
from r940_enclose_the_stronger_transverse_beta_rim_by_a_normalized_characteristic_flow import prepare_tail,L2

def finite_terminal(lo,hi,omega_lower,width,params,Cplus):
    d=.6;z=.36
    A=np.cosh(d*z);Ap=d*np.sinh(d*z);B=np.cosh(d*(z+width));Bp=d*np.sinh(d*(z+width))
    Cw=Cplus/A
    # For either chosen width use W <= the original width. Common-characteristic
    # drift bounds are linear in W and increase with the right endpoint.
    cpad=params['shear_drift']*width*131072
    hpad=params['h_drift']*width*131072
    k=(hi[:,14]).clip(min=.01);hlo=np.maximum(.3,1/k-hpad)
    cabs=np.maximum(abs(lo[:,12]),abs(hi[:,12]))
    T=np.maximum(abs(lo[:,7]),abs(hi[:,7]));Ny=np.maximum(abs(lo[:,4]),abs(hi[:,4]))
    # Old terminal-frame bins also contain the constant circle itself; allow the saved width's full transport on any raw projection.
    speed=params['speed'];K=params['focal_curvature_upper'];normal=K*width*(1+B*speed)
    frame=K*width+(B*K+.2)*width*speed
    T=np.minimum(1,T+frame+5e-8);Ny=np.minimum(1,Ny+normal+5e-8)
    factorup=B/A*(1+hpad/hlo);factorlo=np.maximum(0,1-hpad/hlo)
    factor_error=np.maximum(factorup-1,1-factorlo)
    projected=Cplus/hlo*(frame+cpad*T+cabs*frame)
    slope_error=Cw*(Ap*factor_error+(Bp-Ap))*Ny+Cw*Bp*normal
    low=np.where(omega_lower<0,factorup,factorlo)*omega_lower-projected-slope_error-5e-7
    return low,projected,slope_error

def solve(cfg,out,oldbox):
    N=cfg['resolutions'][0];p=dict(cfg);params=prepare_tail(p)
    # prepare_tail exposes transport constants needed also at smaller widths.
    params.update({i:p[i] for i in ('speed','shear_drift','h_drift')})
    A,B,X0,init=initialize(N,p);length=init['width'];h0=2*length/N
    h=h0*(1+2e-13)+2*init['length_error']/N+1e-16;dh=h-h0
    W10,W20=init['W1'],init['W2'];eA=init['A0'];eO=eA;eX=init['X0']
    Y=np.zeros(N);P=A[:,2].copy();Qq=-P.copy()
    Tcap=p['Tcap'];ygoal=np.sinh(.6*.36);jp=.6*ygoal
    safeC=oldbox['upper'][:,18].mean()/(2*np.pi*np.cosh(.6*.36))+1e-7
    lowC=oldbox['lower'][:,18].mean()/(2*np.pi*np.cosh(.6*(.36+1/131072)))-1e-7
    nb=p['exposure_bins'];assert N%nb==0 and N%4==0
    outlo=np.full(nb,np.inf);outhi=-outlo.copy();nodefloor=np.inf;loose_comp=np.zeros(3)
    def error(t,eA,eO,eX):
        # Every true derivative bound is uniform on [0,t+h]. P=Y_U/d,Q=Y_V/d.
        T=t+h;true_t=Q(str(T+1e-12));E=U(true_t.exp());ym=U(true_t.sinh());bm=U(true_t.cosh())
        W1=W10*E;W2=E*(W20+2*W10*W10*(E-1));L1=2*W1+1;L2A=4*W2+4*W1+2*L1
        F1A=2*L1;F2A=2*L1*L1+2*L2A
        O1=E*(W10+2*W10*(bm-1));O2=E*(W20+T*((2*W2+2*W1**2)*ym+4*W1*O1))
        L1O=2*O1+bm;F1O=L1O+2*L1*ym;L2O=4*O2+2*(O1+2*W1*ym)+F1O
        F2O=L2O+(2*L2A+2*L1**2)*ym+4*L1*L1O
        def Fa(e):return (2+e)*e
        def Fo(e,f):return (1+e)**2*f+(2+e)*e*ym
        ea=eA+h*Fa(eA)/2+h*h*F1A/8+1e-13+2*dh
        eo=eO+h*Fo(eA,eO)/2+h*h*F1O/8+1e-13+2*dh
        E1=eA+h*Fa(ea)+h**3*F2A/24+1e-13+2*dh
        O=eO+h*Fo(ea,eo)+h**3*F2O/24+1e-13+2*dh
        XX=eX+2*h*ea+h**3*2*L2A/24+1e-13+3*dh
        return E1*(1+1e-13),O*(1+1e-13),XX*(1+1e-13),W1,O1,bm

    # Uniform pure x and t second derivative budgets used for tensor-linear
    # interpolation on the rectangular characteristic-coordinate array.
    T=Q(str(Tcap+2*h+1e-11));E=U(T.exp());ym=U(T.sinh());bm=U(T.cosh())
    W1=W10*E;W2=E*(W20+2*W10**2*(E-1))
    O1=E*(W10+2*W10*(bm-1));O2=E*(W20+float(T.upper())*((2*W2+2*W1**2)*ym+4*W1*O1))
    At=2*W1+1;Att=4*W2+4*W1+2*At
    Pt=2*O1+bm;Ptt=4*O2+2*(O1+2*W1*ym)+Pt+2*At*ym
    second=lambda w,ww,o,oo:1.2*(oo+bm*ww+2*o*w)+jp*(2*ww+2*w*w)
    interp=(second(W1,W2,O1,O2)*(h/2)**2+second(At,Att,Pt,Ptt)*h*h)/8+1e-8
    nsteps=int(np.ceil(Tcap/h0))
    for i in range(nsteps+1):
        # Every vertex of any rectangular cell hitting the true level lies in this band.
        mask=abs(Y-ygoal)<=eO+4*bm*h+2e-11
        ids=np.flatnonzero(mask)
        if len(ids):
            a,b=A[ids],B[ids];pq,qq=P[ids],Qq[ids]
            c=np.cross(a,b);mag=L2(c)
            num=-.6*(pq*b[:,1]+qq*a[:,1])+jp*c[:,1]
            en=.6*((abs(pq)+abs(qq))*eA+eO*(abs(a[:,1])+abs(b[:,1])+2*eA))+jp*(2+eA)*eA+1e-10
            en+=interp
            denominator=mag-(2+eA)*eA-2*(W1*h/2+At*h)-2e-9
            assert denominator.min()>.1
            ll=np.where(num-en>=0,lowC*(num-en),safeC*(num-en)/denominator)-1e-8
            hh=np.where(num+en<=0,lowC*(num+en),safeC*(num+en)/denominator)+1e-8
            # Half-phase symmetry has nodes exactly at both mirror labels. Never
            # import a negative-y cell across them into the half-domain theorem.
            real=ids<=N//2
            aid=ids[real];lv=ll[real];hv=hh[real]
            if len(aid):
                nodefloor=min(nodefloor,float(lv.min()));loose_comp=np.maximum(loose_comp,[float(en[real].max()),interp,float((mag-denominator)[real].max())])
                for shift in (-1,0,1):
                    f=np.clip((aid+shift)*nb//N,0,nb//2-1)
                    np.minimum.at(outlo,f,lv);np.maximum.at(outhi,f,hv)
        if i==nsteps:break
        c=np.cross(A,B);ab=np.einsum('ij,ij->i',A,B)
        ah=np.roll(A-.5*h0*c,-1,axis=0);bh=np.roll(B+.5*h0*c,1,axis=0)
        yh=Y+.25*h0*(P-Qq);ph=np.roll(P-.5*h0*ab*Y,-1);qh=np.roll(Qq+.5*h0*ab*Y,1)
        ch=np.cross(ah,bh);dhb=np.einsum('ij,ij->i',ah,bh)
        Y=Y+h0*.5*(ph-qh);P=np.roll(P,-2)-h0*np.roll(dhb*yh,-1);Qq=np.roll(Qq,2)+h0*np.roll(dhb*yh,1)
        A=np.roll(A,-2,axis=0)-h0*np.roll(ch,-1,axis=0);B=np.roll(B,2,axis=0)+h0*np.roll(ch,1,axis=0)
        eA,eO,eX,*_=error(i*h,eA,eO,eX)
    assert np.min(Y)-eO-bm*h/4>ygoal and np.isfinite(outlo[:nb//2]).all()
    lo=oldbox['lower'][:nb//2];hi=oldbox['upper'][:nb//2]
    rows=[]
    for width in p['widths']:
        l,b,c=finite_terminal(lo,hi,outlo[:nb//2],1/width,params,safeC*np.cosh(.6*(.36+1/131072))+1e-7)
        j=int(np.argmin(l));rows.append(dict(denominator=width,true_half_min_lower=float(l[j]),critical_bin=j,constant_lower_at_bin=float(outlo[j]),
              terminal_frame_shape_cost=float(b[j]),terminal_slope_cost=float(c[j])))
    f=out/'correlated-stronger-beta-material-half-mouth-rotation-and-strip-bounds.npz'
    np.savez_compressed(f,constant_lower=outlo[:nb//2],constant_upper=outhi[:nb//2],physical_width_denominator=p['widths'])
    print(json.dumps(dict(N=N,cell_second_error=interp,errors=loose_comp.tolist(),constant_lower=float(outlo[:nb//2].min()),terminal=rows,
        member=hashlib.sha256(f.read_bytes()).hexdigest())),flush=True)

if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['box_file']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['box_sha'];solve(cfg,out,np.load(f))
