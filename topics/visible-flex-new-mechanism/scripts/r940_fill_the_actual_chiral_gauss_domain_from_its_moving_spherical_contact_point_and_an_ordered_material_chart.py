"""Develop a parabolic support from its exact moving contact point and price one ordered material chart."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import trapezoid,cumulative_trapezoid
from scipy.interpolate import PchipInterpolator,make_interp_spline
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from r940_join_one_continuous_spatial_curve_to_the_entire_positive_support_cap_and_price_its_material_metric import (
    PI,TAU,Support,cutoff,cutoff1,sphere,smooth,dot,dx,mul,sq,jd,one,inv,angular,unit,lift,collar,relative)

def cutoff(t,width):
    z=np.clip(t/width,0.,1.);x=1-z
    return (1-z**5*(126-420*z+540*z*z-315*z**3+70*z**4),
            -630*z**4*x**4/width,-2520*z**3*x**3*(1-2*z)/width**2)

class ContactSupport(Support):
    def __init__(self,pa,old,cfg):
        self.u=pa["u"];u=np.r_[self.u,self.u[0]+TAU]
        def periodic_ninth(X):return make_interp_spline(u,np.concatenate((X,X[:1])),k=9,bc_type="periodic")
        self.X=periodic_ninth(pa["terminal_six"][:,0]);self.raw=periodic_ninth(-pa["terminal_frame"][:,2])
        self.Kprime=cfg["Kprime"];self.r0=float(old["r0"]);self.temp=float(old["temperature"]);self.width=float(old["width"])
        self.owner_angles=np.arange(cfg["owners"])*TAU/cfg["owners"]
        x,tt,n,*_=self.curve(self.u);self.Y=self.center_positions(self.owner_angles)
        self.ph0=np.unwrap(np.arctan2(n[0,:,1],n[0,:,0]));self.inv0=lift(self.ph0,(self.u-self.ph0)[:,None])
        self.delta=cfg["delta"]
        self.switch=cfg["switch_latitudes"]
        self.audit={}
    def center_positions(self,u):
        x=self.X(u);tt=self.X(u,1);tt/=np.linalg.norm(tt,axis=1)[:,None]
        nr=self.raw(u);n=nr-dot(tt,nr)[:,None]*tt;n/=np.linalg.norm(n,axis=1)[:,None]
        return x-self.r0*n
    def centers(self,u):
        x=np.stack([self.X(u,j)/(2 if j==2 else 1) for j in range(3)])
        t=unit(np.stack([self.X(u,j+1)/(2 if j==2 else 1) for j in range(3)]))
        n=np.stack([self.raw(u,j)/(2 if j==2 else 1) for j in range(3)])
        n=unit(n-mul(jd(t,n),t))
        Y=x-self.r0*n
        return Y[0],Y[1],2*Y[2]
    def boundary(self,ph,from_u=None):
        u=ph+self.inv0(ph)[:,0] if from_u is None else from_u
        if from_u is None:
            for _ in range(3):
                c=self.curve(u);n=c[2][0]
                a=np.arctan2(n[:,1],n[:,0])-ph
                u-=np.arctan2(np.sin(a),np.cos(a))/c[4][0,:,0]
        x,T,n,V,vu,ev,k,q,C=self.curve(u);nv=n[0];z=n[:,:,2:3];co=sq(one(z)-mul(z,z))
        bp=mul(mul(dx(z),inv(co)),inv(vu))
        return dict(azimuth_for_clock=ph,b=np.arcsin(nv[:,2]),bp=bp[0,:,0],bpp=mul(dx(bp),inv(vu))[0,:,0],C=angular(C[:3],vu[:3])[:,:,0],
            X=x[0],T=T[0],V=V[0],N=nv,k=k[0,:,0],q=q[0,:,0],Xphi=angular(x[:3],vu[:3]),
            Vphi=angular(V[:3],vu[:3])[1],parameter=u,azspeed=vu[0,:,0],angular_root_error=float(abs(np.angle(np.exp(1j*(np.arctan2(nv[:,1],nv[:,0])-ph)))).max()))
    def world(self,phi,y,bdy=None,regular=False):
        b=bdy if bdy is not None else self.boundary(phi)
        v=b["b"]+y;co=np.cos(v);si=np.sin(v);n,ev,ep=sphere(phi,v)
        if regular and np.all(y==0.) and np.max(v)<self.switch[0]:
            Y,Yp,Ypp=self.centers(b["parameter"]);den=-dot(Ypp,n);de=dot(Yp,ev);df=dot(Yp,ep)
            return Y+self.r0*n,n,np.stack((self.r0+de*de/den,de*df/den,self.r0+df*df/den),axis=1),ev,ep
        positions=[];radii=[];lower,upper=self.switch
        for i in range(0,len(v),160):
            j=slice(i,i+160);nv=n[j];ee=ev[j];ff=ep[j];vv=v[j]
            h,X,R=smooth(self.Y,nv,ee,ff,self.temp,self.r0)
            mask=vv<upper
            if mask.any():
                N,E,F=nv[mask],ee[mask],ff[mask]
                scores=N@self.Y.T;owners=np.argmax(scores,axis=1);u=self.owner_angles[owners].copy();mesh=TAU/len(self.owner_angles)
                # Bracket the sampled largest maximum between both neighbours. The unconstrained Newton step can walk to a minimum.
                low=u-mesh;high=u+mesh
                for it in range(32):
                    m1=(2*low+high)/3;m2=(2*high+low)/3
                    f1=dot(self.center_positions(m1),N);f2=dot(self.center_positions(m2),N)
                    go=f1<f2;low=np.where(go,m1,low);high=np.where(go,high,m2)
                u=(low+high)/2
                for it in range(2):
                    Y,Yp,Ypp=self.centers(u);den=-dot(Ypp,N)
                    du=dot(Yp,N)/np.maximum(den,1e-10)
                    u+=np.clip(du,-mesh/6,mesh/6)
                Y,Yp,Ypp=self.centers(u);den=-dot(Ypp,N);de=dot(Yp,E);df=dot(Yp,F)
                if np.min(den)<=0:raise ValueError(f"stationary point loses strict maximum {den.min()}")
                re=np.stack((self.r0+de*de/den,de*df/den,self.r0+df*df/den),axis=1)
                xe=Y+self.r0*N;he=dot(xe,N);diff=xe-X[mask];dh=he-h[mask]
                active=vv[mask]>=lower
                chi,c1,c2=cutoff(vv[mask]-lower,upper-lower)
                X[mask]+=chi[:,None]*diff+(c1*dh)[:,None]*E
                R[mask]+=chi[:,None]*(re-R[mask])
                R[mask,0]+=2*c1*dot(diff,E)+c2*dh
                R[mask,1]+=c1*dot(diff,F)
                R[mask,2]-=np.tan(vv[mask])*c1*dh
                self.audit["stationary_residual"]=max(self.audit.get("stationary_residual",0.),float(abs(dot(Yp,N)).max()))
                self.audit["min_den"]=min(self.audit.get("min_den",1e10),float(den.min()))
                self.audit["grid_competitor_gap"]=min(self.audit.get("grid_competitor_gap",1e10),float(np.min(dot(Y,N)-scores.max(axis=1))))
                # Detect competing local maxima over the entire closed parameter circle, outside the adjacent mesh-cell stencil.
                peaks=(scores>=np.roll(scores,1,axis=1))&(scores>=np.roll(scores,-1,axis=1))
                di=np.abs(np.arange(len(self.owner_angles))[None,:]-owners[:,None]);di=np.minimum(di,len(self.owner_angles)-di)
                rival=np.where(peaks&(di>=5),scores,-1e9).max(axis=1)
                self.audit["separated_rival"]=min(self.audit.get("separated_rival",1e10),float(np.min(dot(Y,N)-rival)))
            positions.append(X);radii.append(R)
        X=np.concatenate(positions);R=np.concatenate(radii);delta=self.delta
        if not regular:
            C,Cp,Cpp=b["C"];bp=b["bp"];bpp=b["bpp"]
            eta=1.5*np.sqrt(delta)*(np.sqrt(y*(y+delta))-delta*np.arcsinh(np.sqrt(y/delta)))
            eta1=1.5*np.sqrt(y/(1+y/delta));eta2=np.zeros_like(y);ix=y>0
            eta2[ix]=.75/(np.sqrt(y[ix])*(1+y[ix]/delta)**1.5)
            w,c1,c2=cutoff(y,self.width)
            e=w*eta;ed=c1*eta+w*eta1;edd=c2*eta+2*c1*eta1+w*eta2
            h=e*C;hv=ed*C;hp=e*Cp-bp*hv
            X+=h[:,None]*n+hv[:,None]*ev+(hp/co)[:,None]*ep
            R[:,0]+=h+edd*C
            R[:,1]+=(ed*Cp-bp*edd*C+np.tan(v)*hp)/co
            R[:,2]+=h+(e*Cpp-2*bp*ed*Cp+bp**2*edd*C-bpp*hv)/co**2-np.tan(v)*hv
        return X,n,R,ev,ep

def clock_at(sup,b):
    ph=b["azimuth_for_clock"];v=b["b"];bp=b["bp"];bpp=b["bpp"];cv=np.cos(v);sv=np.sin(v)
    n,ev,ep=sphere(ph,v);C,Cp=b["C"][:2];X,_,R,_,_=sup.world(ph,np.zeros_like(ph),b,regular=True)
    W=1.5*C[:,None]*(ev-(bp/cv)[:,None]*ep)
    evp=-bp[:,None]*n-sv[:,None]*ep;epp=np.stack((-np.cos(ph),-np.sin(ph),0*ph),axis=1)
    Wp=1.5*Cp[:,None]*(ev-(bp/cv)[:,None]*ep)+1.5*C[:,None]*(evp-(bpp/cv+bp**2*sv/cv**2)[:,None]*ep-(bp/cv)[:,None]*epp)
    T,V=b["T"],b["V"];Xu=b["Xphi"][1];Xuu=b["Xphi"][2];Xww=2*(R[:,0,None]*ev+R[:,1,None]*ep)
    A=1/dot(W,V);p=-A*dot(W,T)/dot(Xu,T);Ap=-A**2*(dot(Wp,V)+dot(W,b["Vphi"]))
    dd=Xuu*p[:,None]**2+2*Wp*(p*A)[:,None]+Xww*A[:,None]**2
    ww=-A*dot(dd,V);pp=-(dot(dd,T)+ww*dot(W,T))/dot(Xu,T)
    return p,pp,A,Ap,ww-2*Ap*p
def geometry(sup,u,nr):
    b=sup.boundary(u);ll=PI/2-b["b"]
    summary=[1e10,0.,1e10];where=None;times=[];mat=[]
    for s in np.unique(np.r_[np.geomspace(1e-17,.012,28),np.linspace(.003,1.-1e-7,nr)]):
        X,N,R,_,_=sup.world(u,ll*s,b)
        times.append(s);mat.append(R)
        eig=np.linalg.eigvalsh(np.stack((R[:,[0,1]],R[:,[1,2]]),axis=1))[:,0]
        if eig.min()<summary[0]:
            j=np.argmin(eig);where=[float(u[j]),float(s)]
        summary=[min(summary[0],float(eig.min())),max(summary[1],float(2*np.linalg.norm(X,axis=1).max())),
                 min(summary[2],float(np.min(np.sum(N*(X-.284*N)*[1,1,.01],axis=1))))]
    # Price the exact radial-metric necessary condition on the produced support via independent finite differences.
    rs=np.array(mat);t=np.array(times);tt=t[:,None];a,g,d=rs.transpose(2,0,1)
    D=a*d-g*g
    invariant={"all_positive_samples":bool(summary[0]>0)}
    if summary[0]>0:
        K=1/D;Kv=np.gradient(K,t,axis=0,edge_order=2)/ll
        Kph=(np.roll(K,-1,axis=1)-np.roll(K,1,axis=1))/(2*TAU/len(u))
        co=np.cos(b["b"]+tt*ll)
        L=(Kph-(1-tt)*b["bp"]*Kv)/co
        A=((d*Kv-g*L)**2+(a*L-g*Kv)**2)/D**2
        good=(t>.015)&(t<.96)
        sg=np.diff(K[good],axis=0)
        invariant["reversed_increment_fraction"]=float(np.mean(sg<=0))
        invariant["curvature_range"]=list(map(float,[K[good].min(),K[good].max()]))
        # Follow a single first-crossing sheet at each common regular trial value and report its mesh continuity.
        levels=np.quantile(K[good],[.08,.25,.5,.75,.92]);bands=[]
        for level in levels:
            ix=((K[:-1]<=level)&(K[1:]>level)&(t[:-1,None]>.0001)&(t[1:,None]<.985))
            if not ix.any(axis=0).all():continue
            j=ix.argmax(axis=0);i=np.arange(len(u));f=(level-K[j,i])/(K[j+1,i]-K[j,i])
            depth=(1-f)*t[j]+f*t[j+1]
            vals=(1-f)*A[j,i]+f*A[j+1,i]
            bands.append(dict(K=float(level),radial_jump=float(abs(np.roll(depth,1)-depth).max()),
                physical_gradient_squared_range=list(map(float,[vals.min(),vals.max()]))))
        invariant["first_crossing_sheets"]=bands
    return dict(min_radius=summary[0],D=summary[1],support=summary[2],radius_location=where,contacts=sup.audit.copy(),intrinsic_curvature=invariant)

def material(sup,u,nr,cfg):
    length=cfg["length"];e0=cfg["low_scale"];sectors=cfg["switch_clock"]
    # The periodic tables parameterize one positive-speed chart. The boundary two-jet discloses the interpolation error.
    nodes=np.arange(cfg["clock_nodes"])*TAU/cfg["clock_nodes"]
    phN,bd,d,e,edge_audit=sup.chart(nodes);pN,AN=d.T;ppN,ddN=e.T
    pw=lift(nodes,np.stack((pN,ppN),axis=1));Aphi=lift(phN,AN)
    bg=lift(phN,ddN-2*Aphi(phN,1)*pN)
    _,b0,d0,e_actual,a0=sup.chart(u);ph=np.unwrap(np.arctan2(b0["N"][:,1],b0["N"][:,0]));ph+=TAU*np.rint(np.mean(u-ph)/TAU)
    phu0=b0["azspeed"];p,pp=d0[:,0],e_actual[:,0];hh=1e-6
    _,_,dP,eP,_=sup.chart(u+hh);_,_,dM,eM,_=sup.chart(u-hh)
    pu,ppu=(dP[:,0]-dM[:,0])/(2*hh),(eP[:,0]-eM[:,0])/(2*hh)
    minv=bd["azspeed"].min();g1=max(1.,np.max(np.abs(pw(nodes,1)[:,0])));g2=max(1.,np.max(np.abs(pw(nodes,1)[:,1])))
    l1=min(.08,.11*min(1.,minv)/g1);l2=min(.022,np.sqrt(.12*min(1.,minv)/g2))
    ss=np.unique(np.r_[0.,np.geomspace(1e-9,.12,38),length*np.linspace(0.,1.,nr+1)[:-1],length*(1.-1e-6)])
    means=[];speeds=[];grams=[];positions=[];dets=[];rads=[];pts=[];supp=[]
    for ell in ss:
        x=ell/length;r=1-x;sw,ds=cutoff1(x/.82);ds/=length*.82
        fc,fc1,_=cutoff(ell,.62*length)
        e1=np.exp(-(ell/l1)**2);e2=np.exp(-(ell/l2)**2)
        h1=ell*e1;h2=.5*ell**2*e2
        h1p=e1*(1-2*(ell/l1)**2);h2p=e2*ell*(1-(ell/l2)**2)
        ang=(1-sw)*ph+sw*u+fc*(p*h1+pp*h2)
        ang_l=ds*(u-ph)+fc1*(p*h1+pp*h2)+fc*(p*h1p+pp*h2p)
        ang_u=(1-sw)*phu0+sw+fc*(pu*h1+ppu*h2)
        b=sup.boundary(ang);_,_,A,Af,B=clock_at(sup,b)
        if x<sectors:
            Bf=(clock_at(sup,sup.boundary(ang+hh))[-1]-clock_at(sup,sup.boundary(ang-hh))[-1])/(2*hh)
        else:Bf=np.zeros_like(B)
        s=ell/(1+ell/e0);sp=(1+ell/e0)**-2
        c=B/(2*A)+1/e0;cf=Bf/(2*A)-B*Af/(2*A**2);z=c*s/.12;tanh=np.tanh(z);sech=1-tanh**2
        ez=np.exp(.12*tanh);low=A*s*ez
        low_l=A*ez*(1+c*s*sech)*sp;low_f=ez*s*(Af+A*sech*cf*s)
        Wtop=np.sqrt(PI/2-b["b"]-1.39*r);top_l=1.39/(2*length*Wtop);top_f=-b["bp"]/(2*Wtop)
        mix,md=cutoff1(x/sectors);md/=length*sectors
        W=(1-mix)*low+mix*Wtop;wl=(1-mix)*low_l+mix*top_l+md*(Wtop-low);wf=(1-mix)*low_f+mix*top_f
        if ell==0:
            X,N,F,G=b0["X"],b0["N"],b0["V"],b0["Xphi"][1]*phu0[:,None];det=1.;radius=1/(b0["k"]*(1+b0["q"]**2))
        else:
            X,N,R,ev,ep=sup.world(ang,W*W,b);cv=np.cos(b["b"]+W*W)
            phi_co=b["bp"]+2*W*wf
            def develop(dl,da):
                v=2*W*wl*dl+phi_co*da;a=cv*da
                return (R[:,0]*v+R[:,1]*a)[:,None]*ev+(R[:,1]*v+R[:,2]*a)[:,None]*ep
            F=develop(1.,ang_l);G=develop(0.,ang_u);det=float((cv*2*W*wl*ang_u/r).min())
            radius=np.linalg.eigvalsh(np.stack((R[:,[0,1]],R[:,[1,2]]),axis=1))[:,0]
        M=np.stack((np.stack((dot(F,F),dot(F,G)/r),axis=1),np.stack((dot(F,G)/r,dot(G,G)/r**2),axis=1)),axis=1)
        eps,H=relative(M);speeds.append(np.linalg.norm(F,axis=1));means.append(H);grams.append(eps);dets.append(det);positions.append(X)
        rads.append(radius.min());pts.append(2*np.linalg.norm(X,axis=1).max());supp.append(np.sum(N*(X-.284*N)*[1,1,.01],axis=1).min())
    mer=trapezoid(np.array(speeds),x=ss,axis=0)
    return dict(gram_max=float(max(grams)),gram_depth=float(ss[np.argmax(grams)]),meridians=[float(mer.min()),float(mer.max())],
        chart_jac_min=float(min(dets)),min_radius=float(min(rads)),D=float(max(pts)),support=float(min(supp)),seam=a0,
        clock_interp_errors=[float(abs(p-pw(u)[:,0]).max()),float(abs(pp-pw(u)[:,1]).max()),float(abs(Aphi(ph)-d0[:,1]).max()),
        float(abs(bg(ph)+2*Aphi(ph,1)*p-e_actual[:,1]).max())],angular_scales=[float(l1),float(l2)]),dict(
        material_angles=u,material_depth=ss,radial_speeds=np.array(speeds),ring_means=np.array(means),meridian_lengths=mer,surface_grid=np.array(positions))

def arclength_price(mem,sup,cfg):
    # Use interior arc length to change material coordinates; the map fixes open sets at both ends.
    u=mem["material_angles"];st=mem["material_depth"];xx=mem["surface_grid"];spe=mem["radial_speeds"]
    end=st[-1];s0=st/end;chi=cutoff1((s0-.00002)/.04)[0]*cutoff1((1-s0-.0001)/.08)[0]
    numer=trapezoid(chi,x=st);den=trapezoid(chi[:,None]*spe,x=st,axis=0)
    sig=(1-chi[:,None])+chi[:,None]*spe*numer/den[None,:]
    new=np.vstack((0*sig[:1],cumulative_trapezoid(sig,x=st,axis=0)));new[-1]=end
    pos=np.empty_like(xx);vell=np.empty_like(xx)
    for j in range(len(u)):
        it=PchipInterpolator(new[:,j],xx[:,j],axis=0);pos[:,j]=it(st);vell[:,j]=it(st,1)
    du=(np.roll(pos,-1,axis=1)-np.roll(pos,1,axis=1))/(2*TAU/len(u))
    eps=[];last=0.;ring=[]
    for i in range(1,len(st)-2):
        F= vell[i];G=du[i]/(1-st[i]/cfg["length"])
        M=np.stack((np.stack((dot(F,F),dot(F,G)),axis=1),np.stack((dot(F,G),dot(G,G)),axis=1)),axis=1)
        e,H=relative(M);eps.append(e);ring.append(H)
    return dict(arc_map_min=float(np.min(sig)),arc_ratio_worst=float(max(eps)),changed_clock_angle_step=TAU/len(u))
def harmonic_price(mem):
    # Build one actual polyhedral disk with the same boundary label. One pole vertex closes the inner fan.
    u=mem["material_angles"];st=mem["material_depth"];raw=mem["surface_grid"]
    keep=np.flatnonzero(np.r_[True,np.diff(st)>.0003]);faces=[];n=len(u)
    pos=raw[keep];pos=pos[st[keep]<st[-1]-.0002]
    verts=np.vstack((pos.reshape(-1,3),raw[-1].mean(axis=0)));nb=len(pos)
    j=np.arange(n);jp=(j+1)%n
    for k in range(nb-1):
        a=k*n+j;b=k*n+jp;c=(k+1)*n+j;d=(k+1)*n+jp
        faces.extend((np.stack((a,b,c),axis=1),np.stack((b,d,c),axis=1)))
    faces.append(np.stack(((nb-1)*n+j,(nb-1)*n+jp,np.full(n,nb*n)),axis=1))
    f=np.concatenate(faces);t=verts[f];d=t[:,1:]-t[:,:1];G=d@d.transpose(0,2,1)
    det= np.linalg.norm(np.cross(d[:,0],d[:,1]),axis=1);area=.5*det
    adj=np.stack((np.stack((G[:,1,1],-G[:,0,1]),axis=1),np.stack((-G[:,0,1],G[:,0,0]),axis=1)),axis=1)
    E=np.array([[-1,-1],[1,0],[0,1]]);K=(E[None]@adj@E.T[None])/(2*np.maximum(det,1e-35)[:,None,None])
    rows=np.broadcast_to(f[:,:,None],K.shape);cols=np.broadcast_to(f[:,None,:],K.shape)
    op=coo_matrix((K.ravel(),(rows.ravel(),cols.ravel())),shape=(len(verts),len(verts))).tocsr()
    V=np.zeros((len(verts),2));V[:n]=np.stack((np.cos(u),np.sin(u)),axis=1)
    V[n:]=spsolve(op[n:,n:],-op[n:,:n]@V[:n]);tri=V[f];D=tri[:,1:]-tri[:,:1];jac=np.linalg.det(D)
    # Area-weighted radial least-squares SPD prices are finite-element diagnostics at actual triangle centers.
    groups=np.linspace(0,1,26);z=tri.mean(axis=1);rad=np.linalg.norm(z,axis=1);radial=z/np.maximum(rad[:,None],1e-15);tang=np.stack((-radial[:,1],radial[:,0]),axis=1)
    basis=np.stack((radial,tang),axis=1);keep=abs(jac)>1e-14;basis=basis[keep];D=D[keep];Gi=G[keep];rad=rad[keep];wt=abs(jac[keep])
    H=basis@np.linalg.inv(D)@Gi@np.linalg.inv(D).transpose(0,2,1)@basis.transpose(0,2,1)
    errs=[];fr=[]
    for lo,hi in zip(groups,groups[1:]):
        ix=(rad>=lo)&(rad<hi)
        if not ix.any():continue
        h=np.average(H[ix],axis=0,weights=wt[ix]);W=np.linalg.inv(np.linalg.cholesky(h));ev=np.linalg.eigvalsh(W@H[ix]@W.T)
        errs.append(np.max(abs(ev-1)));fr.append((lo,float(errs[-1])))
    return dict(mesh_vertices=len(verts),triangles=len(f),negative_jac=int(np.sum(jac<=0)),dropped=int(np.sum(~keep)),
        physical_min_double_area=float(det.min()),target_min_double_area=float(jac.min()),
        boundary_harmonic_energy=float(np.sum(V*(op@V))/2),ring_fit_relative=float(max(errs)),worst_radial_bin=list(max(fr,key=lambda it:it[1])))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    files=[next(inp.rglob(n)) for n in ("actual-chiral-parabolic-port-for-the-positive-disk.npz",
        "actual-complete-spherical-support-cap-and-parabolic-boundary.npz","angular-primitive-single-position-chiral-shoulder.npz")]
    ids=[hashlib.sha256(f.read_bytes()).hexdigest() for f in files];assert ids[0].startswith("924e27") and ids[2].startswith("604788")
    pa,old,core=map(np.load,files);S=ContactSupport(pa,old,cfg);rows=[]
    prev=next(inp.rglob("completed-positive-normal-domain.json"),None)
    previous=json.loads(prev.read_text()) if prev is not None else {}
    for nd,n,off in cfg["grids"]:
        u=(np.arange(n)+off)*TAU/n
        if previous.get("members")==ids and previous.get("grid")==[nd,n] and cfg.get("resume_normal_run")==48447205585:
            geo=previous["domain"];print("Recovered the completed normal-domain grid from 48447205585",flush=True)
        else:geo=geometry(S,u,nd)
        print(json.dumps(dict(normal_domain=geo,grid=[nd,n])),flush=True)
        (out/"completed-positive-normal-domain.json").write_text(json.dumps(dict(members=ids,grid=[nd,n],domain=geo)))
        c=[collar(S,core,u,k) for k in cfg["hard_rows"]]
        (out/"completed-physical-connectors.json").write_text(json.dumps(dict(grid=[nd,n],connectors=c)))
        world,mem=material(S,u,nd,cfg);row=dict(grid=[nd,n,off],normal=geo,collars=c,material=world);rows.append(row)
        for method,solve in [("arc_redistribution",lambda:arclength_price(mem,S,cfg)),("harmonic_disk",lambda:harmonic_price(mem))]:
            try:row[method]=solve()
            except (ValueError,np.linalg.LinAlgError) as exc:row[method]={"error":str(exc)}
        print(json.dumps(row),flush=True)
        (out/"ordered-material-support-and-geometric-results.json").write_text(json.dumps(dict(members=ids,rows=rows),indent=2))
        np.savez_compressed(out/"single-contact-envelope-and-ordered-positive-cap-material.npz",**mem,original=ids[0],hard=ids[2],config=json.dumps(cfg))
if __name__=="__main__":main()
