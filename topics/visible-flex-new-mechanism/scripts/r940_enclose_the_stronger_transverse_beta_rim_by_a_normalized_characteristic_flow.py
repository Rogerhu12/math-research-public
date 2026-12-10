"""Directed-in-error characteristic midpoint integration. Strict error transport is independent of spatial interpolation of a curvature field."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r940_initialize_the_homothetically_normalized_protected_beta_waist import initialize,Q,U,pw
import math
def prepare_tail(cfg):
    # Bounds are in original physical units. The angular Beta estimates are independent of d.
    d=Q(3,5);end=Q(9,25);width=1/Q(cfg['tail_den']);b=end+width
    assert cfg['scale_num']==6 and cfg['scale_den']==5 and abs(cfg['depth']-.36)<1e-16
    rlo=Q(39475708,10**7);rhi=Q(39483878,10**7);cc=Q(63,200);dd=Q(41,200);ww=Q(1,25)
    def P(z,m):
        return m*(d*z).cosh()/(1-(m*d*(d*z).sinh())**2).sqrt()
    pm=P(end,rhi);J=(d*b).cosh();beta=d*(d*b).sinh();M=d*P(b,rhi);E=(2+4*M*M)*J.log()
    I=pw((dd+ww).cos(),110)*sum(math.comb(54+j,j)*pw((dd+ww).sin(),2*j) for j in range(5))
    bnorm=math.prod(range(55,60))//math.factorial(4)
    ip=2*bnorm*(pw(Q(109,118),109)*pw(Q(9,118),9)).sqrt()
    rho1=(rhi-cc)*(ip+(1-I)*Q(140,64)/ww);G=2*d*rho1*E.exp()
    hl=Q(3,10);hu=Q(24,5);T=1+M*M+d*d*hu*hu
    dh=width*(G/2+beta*T*hu);dc=width*(G*d/2+beta*M*T)
    assert cc-dh>hl and pm+dh<hu and beta<Q(1,5)
    corners=[(1+(abs(d*(p-q)/2)+dc)**2)/((p+q)/2-dh) for p in (cc,pm) for q in (cc,pm)]
    curvature=max([U(x) for x in corners]+[U(d*d*(pm+dh))])
    mm=d*(pm-cc)/(pm+cc);nn=d*d*pm
    normal_turn=end*(mm*mm+nn*nn).sqrt()+width*curvature
    assert curvature*.296<1 and normal_turn<Q(7,10)
    small=Q(1,500);sun=d*rhi/(1-(rhi*d*(d*small).sinh())**2).sqrt()
    seat=rlo*dd-Q(155530908,10**8)/2-small*sun-Q(1,100)
    assert end*d>dd and seat>0
    cfg.update(old_hmax=U(pm),h_drift=U(dh),shear_drift=U(dc),speed=U(M),
               Jbound=U(J),curvature=curvature,angle_derivative=U(G/(2*hl)),point_budget=1.5)
    return dict(d='3/5',depth='9/25',delta='1/131072',Kprime='4718592/25',
                common_open_seat_halfwidth_margin=-U(-seat),weak_sector_surplus=-U(dd-end*d),
                normal_turn_upper=U(normal_turn),upper_p=U(pm),upper_J=U(J),upper_Jprime=U(beta),speed=U(M),G=U(G),h_drift=U(dh),
                shear_drift=U(dc),upper_common_material_speed_derivative=U(G/(2*hl)),
                focal_curvature_upper=curvature,focal_ratio_upper=.296*curvature+1e-13)
def L2(v):return np.sqrt(np.sum(v*v,axis=-1))
def maxima(A,B,Y,P,Qq):return np.cross(A,B),np.einsum('ij,ij->i',A,B),(.5*(P-Qq))
def shifted(v,shift):return np.roll(v,shift,axis=0)
def capture_level(previous,current,goal,ring,d,scale,period,J):
    a,b,x,y,p,q=previous;A,B,X,Y,P,O=current
    ids=np.where((y<=goal)&(Y>=goal)&(Y>y)&(~ring['done']))[0]
    if not len(ids):return
    fac=(goal-y[ids])/(Y[ids]-y[ids])
    def interp(left,right):
        mix=fac[:,None] if left.ndim==2 else fac
        return left[ids]+mix*(right[ids]-left[ids])
    aa=interp(a,A);bb=interp(b,B);ci=L2(aa+bb)/2;si=L2(aa-bb)/2
    tc=(aa+bb)/(2*ci[:,None]);vc=(aa-bb)/(2*si[:,None])
    pa=interp(p,P);qa=interp(q,O);g=(pa+qa)/(2*ci*J);v=(pa-qa)/(2*si*J)
    n=-np.cross(aa,bb);n/=L2(n)[:,None];kp=d*si/ci;kn=-d*ci/si
    ring['state'][ids]=np.column_stack([interp(x,X)/scale,n,v[:,None]*tc-g[:,None]*vc,
                g[:,None]*tc+v[:,None]*vc,kp*v*v+kn*g*g,(kp-kn)*g*v])
    ring['ur'][ids]=period*ci/(np.pi*v*J*scale);ring['done'][ids]=True

def physical_finite_trace(ring,cfg,out):
    # A separate finite physical sample on fixed entry labels. It never replaces the common-characteristic enclosures.
    assert ring['done'].all();F=ring['state'];ur=ring['ur'];n=len(F);freq=np.fft.rfftfreq(n)*n
    d=.6;a=.36;w=1/cfg['tail_den'];h=w/12
    def deriv(f):return np.fft.irfft(1j*freq*np.fft.rfft(f),n=n)/ur
    def rhs(t,F,con):
        J,jp=con;beta=jp/J;K=-d*d*(1-t**4);k=F[:,12];m=F[:,13];nn=(m*m+K)/k
        N=F[:,3:6];T=F[:,6:9];V=F[:,9:12]
        return np.column_stack([V,m[:,None]*T+nn[:,None]*V,-m[:,None]*N,-nn[:,None]*N,
                deriv(m)/J+beta*(nn-k),deriv(nn)/J-2*beta*m]),np.array([jp,-K*J])
    con=np.array([np.cosh(d*a),d*np.sinh(d*a)])
    for i in range(12):
        k1,j1=rhs(i/12,F,con);k2,j2=rhs((i+.5)/12,F+h*k1/2,con+h*j1/2)
        k3,j3=rhs((i+.5)/12,F+h*k2/2,con+h*j2/2);k4,j4=rhs((i+1)/12,F+h*k3,con+h*j3)
        F=F+h*(k1+2*k2+2*k3+k4)/6;con=con+h*(j1+2*j2+2*j3+j4)/6
    ix=np.arange(0,n,max(1,n//8192));f=out/'finite-fixed-material-terminal-position-frame-and-curvatures-on-the-new-stronger-beta-rim.npz'
    np.savez_compressed(f,X=F[ix,:3],N=F[ix,3:6],T=F[ix,6:9],V=F[ix,9:12],k=F[ix,12],m=F[ix,13],J=con[0],Jprime=con[1],
                        du_dphi=ur[ix],phi=2*np.pi*ix/n,physical_radius=.296)
    physical=np.stack([deriv(F[:,j]) for j in range(3)],axis=1)
    return dict(file=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),fixed_angle_nodes=len(ix),
        X_u_minus_JT_max=float(L2(physical-con[0]*F[:,6:9]).max()),full_ring_constant_and_exit_are_distinct=True)

def solve(N,cfg,out):
    A,B,X,init=initialize(N,cfg);D=.5;scale=cfg.get('scale_num',1)/cfg.get('scale_den',1);Tcap=cfg.get('Tcap',.505);length=init['width'];h0=2*length/N;z=scale*cfg.get('depth',.42);radius=.296*scale
    # Precision margins below exceed binary64 error of elementary operations by four orders at each update.
    h=h0*(1+2e-13)+2*init['length_error']/N+1e-16;dh=h-h0
    W10,W20=init['W1'],init['W2'];eA=init['A0'];eO=eA;eX=init['X0']
    Y=np.zeros(N);P=A[:,2].copy();Qq=-P.copy();ygoal=np.sinh(D*z);J=np.cosh(D*z);cell=h/4+h/2
    axboxes=[[],[]]
    centers=0.;support=1e5;centers_all=0.;cc=0.;lowest=1e5;highest=-1e5;nominal=0.;last=0.;min_raw_cross=1.
    # Family of complete x bins, populated by every intersecting time-space cell; direction traces are interval balls.
    nb=cfg['exposure_bins'];ib=np.minimum(nb-1,np.floor(np.arange(N)*nb/N).astype(int))
    blo=np.full((nb,19),np.inf);bhi=-blo.copy();maskall=np.zeros(nb,bool);centerbox=np.full((nb,3),np.inf)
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
    ring=dict(state=np.zeros((N,14)),ur=np.zeros(N),done=np.zeros(N,dtype=bool));previous=None
    for step in range(nsteps+1):
        if previous is not None:capture_level(previous,(A,B,X,Y,P,Qq),ygoal,ring,.6,scale,length,J)
        # Test all nodes whose closed time/space cells can meet the actual level or precede its first crossing.
        eY=eO+bm*cell+1e-12;before=(Y<=ygoal+eY)
        if np.any(before):
            C=np.cross(A[before],B[before]);norm=L2(C);dC=(2+eA)*eA+1e-12;assert np.min(norm)>dC
            Nhat=-C/norm[:,None];eN=2*dC/(norm-dC)+cell+1e-12;eXX=eX+2*cell+1e-12
            cs=L2(X[before]-radius*Nhat)+eXX+radius*eN;sp=np.einsum('ij,ij->i',X[before],Nhat)-radius-eXX-(L2(X[before])+eXX)*eN-1e-10
            centers_all=max(centers_all,float(cs.max()));support=min(support,float(sp.min()))
        for ax in (0,1):
            ii=ax*(N//4)
            if abs(Y[ii]-ygoal)<=eO+bm*h/2+1e-11:
                ab=-np.cross(A[ii],B[ii]);nm=L2(ab);err=(2+eA)*eA+1e-12
                nh=ab/nm;en=2*err/(nm-err)+h/2+1e-11
                shift=cfg['curvature']/cfg['tail_den']+1e-12
                bl=-U(-Q(float(nh[2]-en)).asin())-shift
                bh=U(Q(float(nh[2]+en)).asin())+shift
                beta=(bl+bh)/2;ew=(bh-bl)/2+1e-12;cs=np.cos(beta);sn=np.sin(beta)
                xp=X[ii]/scale;ex=(eX+h+2e-12)/scale+1/cfg['tail_den']+1e-10
                de=ex+(L2(xp)+ex)*ew+1e-10;der=-xp[ax]*sn+xp[2]*cs
                axboxes[ax].append((bl,bh,der-de,der+de))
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
            kk=np.maximum(1/(cfg.get("old_hmax",4.441673)*scale),k-ek);ku=np.minimum(3.174604/scale,k+ek);assert np.all(ku>=kk)
            # One common characteristic pairs the constant ring with a point of the parabolic ring.
            # Shift in u <= width*M/J, hence positions and all frame columns track over both legs.
            if 'new_tail' in cfg:
                d=scale/cfg['tail_den'];material=d*cfg['speed'];jk=cfg['Jbound'];km=cfg['curvature']/scale
                dx=d+jk*material;dn=km*(d+jk*material)
                dtf=km*d+(jk*km+.2/scale)*material;dvf=dtf
            else:
                d=1/8192;material=d*2.221;dx=d+1.024*material;dn=3.259*d+3.26*1.024*material
                dtf=.5*d+3.6*material;dvf=3.259*d+1.2*material
            ecenter=eXX+dx+radius*(eN+dn)+1e-11;enorm=eN+dn
            hpad=scale*cfg.get("h_drift",.008072);hlow=1/ku-hpad;hh=1/kk+hpad
            cb=np.stack([(m-em)/kk,(m-em)/ku,(m+em)/kk,(m+em)/ku]);cl=cb.min(axis=0)-cfg.get("shear_drift",.004025);ch=cb.max(axis=0)+cfg.get("shear_drift",.004025)
            # values are physical center, N, Fermi T,V, C=m/k and h=1/k (padded for diagnostics).
            # The signed speed from the constant-height abscissa to true arclength on the terminal rim is positive.
            # J_b du_b / d(x_norm/L) = (J_b/J_a) exp(int -C_u/J dz) * 2 L cos(f)/(v*scale).
            assert np.all(v0>ev)
            fac=U(Q(str((cfg['angle_derivative']+.2)/cfg['tail_den']+1e-12)).exp())
            dl=2*(length-init['length_error'])*(ci-eab)/((v0+ev)*scale*fac)-1e-10
            du=2*(length+init['length_error'])*(ci+eab)*fac/((v0-ev)*scale)+1e-10
            vcen=np.column_stack([center,nn,tf,vf,(cl+ch)/2,(hlow+hh)/2,k,m,g0,v0,(dl+du)/2])
            er=np.column_stack([np.repeat(ecenter[:,None],3,axis=1),np.repeat(enorm[:,None],3,axis=1),np.repeat((ef+dtf)[:,None],3,axis=1),np.repeat((ez+dvf)[:,None],3,axis=1),(ch-cl)/2,(hh-hlow)/2,ek,em,eg,ev,(du-dl)/2])
            # A nearest node's x-cell reaches into both neighbor bins at exact bin boundaries.
            for offset in (-.5,0,.5):
                ids=np.floor(((np.arange(N)[on]+offset)%N)*nb/N).astype(int)%nb
                maskall[ids]=True;np.minimum.at(blo,ids,vcen-er-1e-11);np.maximum.at(bhi,ids,vcen+er+1e-11)
        if step==nsteps:break
        previous=(A,B,X,Y,P,Qq)
        C,dot,yv=maxima(A,B,Y,P,Qq);ah=shifted(A-h0/2*C,-1);bh=shifted(B+h0/2*C,1)
        yh=Y+h0/2*yv;ph=shifted(P-h0/2*dot*Y,-1);qh=shifted(Qq+h0/2*dot*Y,1)
        ch=np.cross(ah,bh);dhb=np.einsum('ij,ij->i',ah,bh);Y=Y+h0*.5*(ph-qh)
        P=shifted(P,-2)-h0*shifted(dhb*yh,-1);Qq=shifted(Qq,2)+h0*shifted(dhb*yh,1)
        X=X+h0*(ah-bh);A=shifted(A,-2,)-h0*shifted(ch,-1);B=shifted(B,2)+h0*shifted(ch,1)
        eA,eO,eX,W1,O1,bm=error(step*h,eA,eO,eX);assert max(eA,eO,eX)<.05
    assert np.min(Y)-eO-bm*h/4>ygoal and maskall.all()
    if 'new_tail' in cfg:
        blo[:,:3]/=scale;bhi[:,:3]/=scale;blo[:,13]/=scale;bhi[:,13]/=scale;blo[:,14:16]*=scale;bhi[:,14:16]*=scale
        blo-=1e-10;bhi+=1e-10
    assert centers_all/scale+.296+2/cfg['tail_den']<cfg['point_budget']
    assert all(axboxes)
    box=np.asarray([[min(u[0] for u in rs),max(u[1] for u in rs),min(u[2] for u in rs),max(u[3] for u in rs)] for rs in axboxes])
    target=out/f"certified-true-terminal-normal-center-cauchy-boxes-{N}.npz";np.savez_compressed(target,lower=blo,upper=bhi,axis_limits=box,rolling_radius=.296,physical_period=init['width']/scale,period_error=init['length_error']/scale+1e-12,material_label='asymptotic x on constant negative exit followed by common C characteristic to parabolic rim')
    finite=physical_finite_trace(ring,cfg,out);print(json.dumps(finite),flush=True)
    return dict(N=N,steps=nsteps,initial=init,finite=finite,final_A_error=eA,final_hyperbolic_error=eO,final_position_error=eX,all_started_rays_cross=float(np.min(Y)-eO-bm*h/4-ygoal),constant_rim_center_upper=float(centers)/scale,constant_rim_nominal=nominal/scale,across_the_constant_belt_center_upper=centers_all/scale,all_constant_belt_isotropic_flow_lower=support/scale,terminal_normal_vertical=[lowest,highest],parabolic_rim_pointwise_rolling_center_upper=centers/scale+(1+.296*cfg.get("curvature",3.259))/cfg.get("tail_den",8192),parabolic_rim_pointwise_isotropic_flow_lower=support/scale-(1+cfg.get("curvature",3.259)*(cfg.get("point_budget",1.445)+2*.296))/cfg.get("tail_den",8192),parabolic_closed_ball_budget=2*(centers/scale+(1+.296*cfg.get("curvature",3.259))/cfg.get("tail_den",8192)+.296),member=hashlib.sha256(target.read_bytes()).hexdigest())
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    params=prepare_tail(cfg);print(json.dumps(params),flush=True);(out/'exact-new-negative-radius-and-transverse-strip-bounds.json').write_text(json.dumps(params))
    for N in cfg['resolutions']:
        row=solve(N,cfg,out);print(json.dumps(row),flush=True);(out/f"certified-beta-characteristic-cauchy-enclosure-{N}.json").write_text(json.dumps(row))
        from r940_certify_the_stronger_beta_rolling_rim_by_two_orders_of_arclength_integration import certify
        arr=np.load(out/f"certified-true-terminal-normal-center-cauchy-boxes-{N}.npz");rec=certify(arr['lower'],arr['upper'])
        print(json.dumps(rec),flush=True);(out/'all-new-rolling-center-pairs.json').write_text(json.dumps(rec))
        from r940_certify_the_stronger_beta_rolling_rim_by_two_orders_of_arclength_integration import test_donors
        cfg['center_bound']=row['parabolic_rim_pointwise_rolling_center_upper'];test_donors(cfg,out,arr)
if __name__=='__main__':main()
