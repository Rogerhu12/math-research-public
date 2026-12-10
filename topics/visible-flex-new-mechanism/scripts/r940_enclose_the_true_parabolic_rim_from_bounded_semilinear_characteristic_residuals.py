"""Directed-in-error characteristic midpoint integration. Strict error transport is independent of spatial interpolation of a curvature field."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r940_initialize_the_genuine_beta_cauchy_vectors_in_their_certified_asymptotic_coordinate import initialize,Q,U
def L2(v):return np.sqrt(np.sum(v*v,axis=-1))
def maxima(A,B,Y,P,Qq):return np.cross(A,B),np.einsum('ij,ij->i',A,B),(.5*(P-Qq))
def shifted(v,shift):return np.roll(v,shift,axis=0)
def solve(N,cfg,out):
    A,B,X,init=initialize(N,cfg);D=.5;Tcap=.505;length=init['width'];h0=2*length/N;z=.42;radius=.296
    # Precision margins below exceed binary64 error of elementary operations by four orders at each update.
    h=h0*(1+2e-13)+2*init['length_error']/N+1e-16;dh=h-h0
    W10,W20=init['W1'],init['W2'];eA=init['A0'];eO=eA;eX=init['X0']
    Y=np.zeros(N);P=A[:,2].copy();Qq=-P.copy();ygoal=np.sinh(D*z);J=np.cosh(D*z);cell=h/4+h/2
    centers=0.;support=1e5;centers_all=0.;cc=0.;lowest=1e5;highest=-1e5;nominal=0.;last=0.;min_raw_cross=1.
    # Family of complete x bins, populated by every intersecting time-space cell; direction traces are interval balls.
    nb=cfg['exposure_bins'];ib=np.minimum(nb-1,np.floor(np.arange(N)*nb/N).astype(int))
    blo=np.full((nb,18),np.inf);bhi=-blo.copy();maskall=np.zeros(nb,bool);centerbox=np.full((nb,3),np.inf)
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
    nsteps=int(np.ceil(Tcap/h0));W1=W10;O1=W10;bm=1.
    for step in range(nsteps+1):
        # Test all nodes whose closed time/space cells can meet the actual level or precede its first crossing.
        eY=eO+bm*cell+1e-12;before=(Y<=ygoal+eY)
        if np.any(before):
            C=np.cross(A[before],B[before]);norm=L2(C);dC=(2+eA)*eA+1e-12;assert np.min(norm)>dC
            Nhat=-C/norm[:,None];eN=2*dC/(norm-dC)+cell+1e-12;eXX=eX+2*cell+1e-12
            cs=L2(X[before]-radius*Nhat)+eXX+radius*eN;sp=np.einsum('ij,ij->i',X[before],Nhat)-radius-eXX-(L2(X[before])+eXX)*eN-1e-10
            centers_all=max(centers_all,float(cs.max()));support=min(support,float(sp.min()))
        on=abs(Y-ygoal)<=eY
        if np.any(on):
            aa=A[on];bb=B[on];xx=X[on];C=np.cross(aa,bb);nm=L2(C);nn=-C/nm[:,None]
            eN=2*((2+eA)*eA+1e-12)/(nm-((2+eA)*eA+1e-12))+cell+1e-12;eXX=eX+2*cell+1e-12
            center=xx-radius*nn;centers=max(centers,float(np.max(L2(center)+eXX+radius*eN)));nominal=max(nominal,float(L2(center).max()))
            lowest=min(lowest,float((nn[:,2]-eN).min()));highest=max(highest,float((nn[:,2]+eN).max()))
            eab=eA+W1*cell+h/2+1e-11;eoq=eO+O1*cell+bm*h/2+1e-11
            ci=L2(aa+bb)/2;si=L2(aa-bb)/2;tc=(aa+bb)/(2*ci[:,None]);vc=(aa-bb)/(2*si[:,None])
            ec=2*eab/(ci-eab);es=2*eab/(si-eab)
            g=(P[on]+Qq[on])/(2*ci*J);v=(P[on]-Qq[on])/(2*si*J)
            eg=(eoq/J+abs(g)*eab)/(ci-eab);ev=(eoq/J+abs(v)*eab)/(si-eab)
            g0=g;v0=v
            tf=v[:,None]*tc-g[:,None]*vc;vf=g[:,None]*tc+v[:,None]*vc
            ef=eg+ev+(abs(v)+ev)*ec+(abs(g)+eg)*es+1e-11
            ez=eg+ev+(abs(g)+eg)*ec+(abs(v)+ev)*es+1e-11
            kp=D*si/ci;kn=-D*ci/si;ep=D*eab*(1+si/ci)/(ci-eab);en=D*eab*(1+ci/si)/(si-eab)
            k=kp*v**2+kn*g**2;m=(kp-kn)*g*v
            ek=ep*(abs(v)+ev)**2+en*(abs(g)+eg)**2+abs(kp)*ev*(2*abs(v)+ev)+abs(kn)*eg*(2*abs(g)+eg)
            em=(ep+en)*(abs(v)+ev)*(abs(g)+eg)+(kp-kn)*(abs(g)*ev+abs(v)*eg+eg*ev)
            kk=np.maximum(1/4.441673,k-ek);ku=np.minimum(3.174604,k+ek);assert np.all(ku>=kk)
            # One common characteristic pairs the constant ring with a point of the parabolic ring.
            # Shift in u <= width*M/J, hence positions and all frame columns track over both legs.
            d=1/8192;material=d*2.221;dx=d+1.024*material;dn=3.259*d+3.26*1.024*material
            dtf=.5*d+3.6*material;dvf=3.259*d+1.2*material
            ecenter=eXX+dx+radius*(eN+dn)+1e-11;enorm=eN+dn
            hlow=1/ku-.008072;hh=1/kk+.008072
            cb=np.stack([(m-em)/kk,(m-em)/ku,(m+em)/kk,(m+em)/ku]);cl=cb.min(axis=0)-.004025;ch=cb.max(axis=0)+.004025
            # values are physical center, N, Fermi T,V, C=m/k and h=1/k (padded for diagnostics).
            vcen=np.column_stack([center,nn,tf,vf,(cl+ch)/2,(hlow+hh)/2,k,m,g0,v0])
            er=np.column_stack([np.repeat(ecenter[:,None],3,axis=1),np.repeat(enorm[:,None],3,axis=1),np.repeat((ef+dtf)[:,None],3,axis=1),np.repeat((ez+dvf)[:,None],3,axis=1),(ch-cl)/2,(hh-hlow)/2,ek,em,eg,ev])
            # A nearest node's x-cell reaches into both neighbor bins at exact bin boundaries.
            for offset in (-.5,0,.5):
                ids=np.floor(((np.arange(N)[on]+offset)%N)*nb/N).astype(int)%nb
                maskall[ids]=True;np.minimum.at(blo,ids,vcen-er-1e-11);np.maximum.at(bhi,ids,vcen+er+1e-11)
        if step==nsteps:break
        C,dot,yv=maxima(A,B,Y,P,Qq);ah=shifted(A-h0/2*C,-1);bh=shifted(B+h0/2*C,1)
        yh=Y+h0/2*yv;ph=shifted(P-h0/2*dot*Y,-1);qh=shifted(Qq+h0/2*dot*Y,1)
        ch=np.cross(ah,bh);dhb=np.einsum('ij,ij->i',ah,bh);Y+=h0*.5*(ph-qh)
        P=shifted(P,-2)-h0*shifted(dhb*yh,-1);Qq=shifted(Qq,2)+h0*shifted(dhb*yh,1)
        X+=h0*(ah-bh);A=shifted(A,-2,)-h0*shifted(ch,-1);B=shifted(B,2)+h0*shifted(ch,1)
        eA,eO,eX,W1,O1,bm=error(step*h,eA,eO,eX);assert max(eA,eO,eX)<.05
    assert np.min(Y)-eO-bm*h/4>ygoal and maskall.all()
    target=out/f"certified-true-terminal-normal-center-cauchy-boxes-{N}.npz";np.savez_compressed(target,lower=blo,upper=bhi,rolling_radius=radius,material_label='asymptotic x at z=.42 followed by common C characteristic to the transverse rim')
    return dict(N=N,steps=nsteps,initial=init,final_A_error=eA,final_hyperbolic_error=eO,final_position_error=eX,all_started_rays_cross=float(np.min(Y)-eO-bm*h/4-ygoal),constant_rim_center_upper=float(centers),constant_rim_nominal=nominal,across_the_constant_belt_center_upper=centers_all,all_constant_belt_isotropic_flow_lower=support,terminal_normal_vertical=[lowest,highest],parabolic_rim_pointwise_rolling_center_upper=centers+(1+.296*3.259)/8192,parabolic_rim_pointwise_isotropic_flow_lower=support-(1+3.259*(1.445+2*.296))/8192,parabolic_closed_ball_budget=2*(centers+(1+.296*3.259)/8192+.296),member=hashlib.sha256(target.read_bytes()).hexdigest())
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    for N in cfg['resolutions']:
        row=solve(N,cfg,out);print(json.dumps(row),flush=True);(out/f"certified-beta-characteristic-cauchy-enclosure-{N}.json").write_text(json.dumps(row))
if __name__=='__main__':main()
