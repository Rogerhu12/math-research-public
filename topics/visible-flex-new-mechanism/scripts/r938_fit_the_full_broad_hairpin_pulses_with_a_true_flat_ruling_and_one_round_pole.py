"""Single fixed receiver, three moving true cylinders, and a single round disk per end."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.integrate import quad
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline, make_interp_spline
from scipy.special import roots_legendre
import r938_the_fixed_broad_hairpin_receiver_and_its_exact_flat_ruling as mat

R=mat.R; LEFT=mat.LEFT; RIGHT=mat.RIGHT; END=mat.END


def gauss(cuts,order):
    z,w=roots_legendre(order)
    a=np.asarray(cuts[:-1]);b=np.asarray(cuts[1:])
    return ((a[:,None]+b[:,None]+(b-a)[:,None]*z)/2).ravel(),((b-a)[:,None]*w/2).ravel()


def distinct(values):
    q=np.unique(np.asarray(values,dtype=float));t=q[np.r_[True,np.diff(q)>1e-12]]
    t[-1]=q[-1]
    return t


def cut_grid(rad,h):
    cuts=distinct(np.r_[rad.cut,END-.54,END-.02])
    out=[cuts[0]]
    for a,b in zip(cuts[:-1],cuts[1:]):
        out.extend(np.linspace(a,b,max(1,int(np.ceil((b-a)/h)))+1)[1:])
    return np.array(out)


def angle_grid(waist,n):
    x=np.r_[np.linspace(0,mat.D/2,n//2+1),mat.A+np.arange(-8,9)/2000,
            np.linspace(1.005,1.01,9)]
    return distinct(np.clip(np.r_[np.linspace(0,np.pi/2,n//2+1),
                           waist.sol.sol(np.sort(x))[0],np.pi/2],0,np.pi/2))


def pluspart(x):
    return np.where(x.real>0,x,0*x)


class Sheet:
    def __init__(self,rad,waist,modes):
        self.rad=rad;self.waist=waist;self.m=modes
        self.nc=2*rad.n*(modes+1)
        self.pm=R-.58*.18

    def coeff(self,x):
        n=self.rad.n;m=self.m
        co=np.zeros((4*n+1,m+1),dtype=x.dtype)
        co[0,0]=1
        free=x.reshape(2*n,m+1)
        co[1:2*n+1,1:]=free[:,1:]
        co[2*n+1:,0]=free[:,0]
        return co

    def fields(self,x,rad,tab):
        p,v,vp,B,Bs,P=rad
        coeff=self.coeff(x)
        c=self.rad.Pleft[:-1] @ coeff
        if abs(c[0])>1e-14:raise ValueError('The exact left waist moment is not zero')
        rate,flatL=mat.flat_rate(c,self.pm,tab)
        BB=(B[:,:-1]@coeff,Bs[:,:-1]@coeff,P[:,:-1]@coeff)
        def value(i,j):
            return BB[i]@tab[j]+(B,Bs,P)[i][:,-1:]*rate[j][None,:]
        A,Au,As,Po,Pu,Puu=value(0,0),value(0,1),value(1,0),value(2,0),value(2,1),value(2,2)
        den=1+Au;y=v[:,None]+Pu
        if not np.iscomplexobj(x) and (not np.all(np.isfinite(y)) or not np.all(np.isfinite(flatL)) or not np.all(np.isfinite(den)) or np.min(den)<=.012 or np.max(abs(y))>=.998 or
                                        np.min(flatL)<=.015):
            raise ValueError('Nonregular inverse angle or flat ruling')
        r=np.sqrt(1-y*y);phi=v[:,None]*A-Po;co=np.cos(phi);sn=np.sin(phi);w=Puu/r
        L=r*co+w*sn;M=-r*sn+w*co
        tor=p[:,None]*L*As-p[:,None]*den**2*vp[:,None]*sn/r+M
        return dict(p=p,v=v,vp=vp,A=A,den=den,As=As,y=y,r=r,sin=sn,cos=co,w=w,
                    T=tor,Pu=Pu,flat=flatL)


def vectors(d,a):
    ca=np.cos(a)[None,:];sa=np.sin(a)[None,:];y=d['y'];r=d['r']
    co=d['cos'];sn=d['sin']
    N=np.stack((r*ca,r*sa,y),axis=-1)
    e=np.stack((-co*sa-sn*y*ca,co*ca-sn*y*sa,sn*r),axis=-1)
    f=np.stack((sn*sa-co*y*ca,-sn*ca-co*y*sa,co*r),axis=-1)
    F=f+(d['p'][:,None]*d['As'])[...,None]*e
    return N,e,F


def shape(d):
    # Normal differential per physical unit tangent and fixed original meridian.
    j=d['den'];p=d['p'][:,None];r=d['r'];As=d['As'];w=d['w']
    xu=r/(j*p);yu=w/(j*p)
    xt=-As*r/j;yt=d['vp'][:,None]*j/r-As*w/j
    a=xt**2+yt**2;b=xt*xu+yt*yu;c=xu*xu+yu*yu
    return np.sqrt(.5*(a+c+np.sqrt((a-c)**2+4*b*b+1e-24))+1e-24)


class Work:
    def __init__(self,sheet,cfg):
        self.sheet=sheet;self.cfg=cfg
        rc=cut_grid(sheet.rad,cfg['rad_step']);self.s,self.wt=gauss(rc,cfg['quad'])
        self.rr=sheet.rad.fields(self.s)
        ac=angle_grid(sheet.waist,cfg['angles'])
        # Include mirror axes and all sharp curve transitions, with positive quadrature weights on interiors.
        aa,ww=gauss(ac,cfg['angle_quad'])
        self.a=np.r_[0.,aa,np.pi/2];self.wa=np.r_[0.,ww,0.]
        self.tab,self.xy=mat.angular(self.a,sheet.waist,sheet.m)
        self.flatends=sheet.rad.fields(np.array([LEFT,RIGHT]))
        self.W=np.sqrt(self.wt[:,None]*(self.wa[None,:]+.002/len(ww)))
        self.density=self.wt[:,None]*self.wa[None,:]

    def evaluate(self,x,read=False):
        # Along each longitude the entire flat-section angle Jacobian is affine in s.
        # Its exact radial minimum is the minimum of these two genuine end stations.
        flatends=self.sheet.fields(x,self.flatends,self.tab) if not np.iscomplexobj(x) else None
        d=self.sheet.fields(x,self.rr,self.tab);N,e,F=vectors(d,self.a)
        tor=d['T'];kap=shape(d);p=d['p'][:,None]
        # Upper receiver starts at .18. The round pole is attached by one height; horizontal center is fixed by mirrors.
        base=np.column_stack((self.xy,np.full(len(self.a),.18)))
        pos=base+np.einsum('i,ijk->jk',self.wt,F)
        height=np.sum(self.wa*pos[:,2])/(np.pi/2)
        target=np.column_stack((R*np.cos(self.a),R*np.sin(self.a),np.full(len(self.a),height,dtype=height.dtype)))
        gap=pos-target
        charge=np.einsum('i,ijk->jk',self.wt,tor[...,None]*N)
        # The constant baseline integral pi R**2 includes the upper pole, in its exact spherical registration.
        actual_area=np.pi*R**2+4*np.sum(self.density*p*d['Pu']*(d['den']-1))
        flat=(self.s>=LEFT)&(self.s<=RIGHT)
        if read:
            i,j=np.unravel_index(np.argmax(abs(tor)),tor.shape)
            return dict(torsion_max=float(abs(tor[i,j])),torsion_rms=float(np.sqrt(np.sum(self.density*tor**2)/self.density.sum())),
                 worst_torsion=[float(self.s[i]),float(self.a[j])],flat_torsion=float(np.max(abs(tor[flat]))),
                 flat_min_angle_jac_complete_radius_sampled_angle=float(flatends['den'].min()),min_angle_jac=float(d['den'].min()),
                 max_abs_Y=float(np.max(abs(d['y']))),smallest_flat_L=float(d['flat'].min()),
                 marked_rim_max=float(np.max(np.linalg.norm(gap,axis=1))),
                 terminal_vector_primitive_max=float(np.max(np.linalg.norm(charge,axis=1))),height=float(height),
                 disk_pole_z=float(height+pole_rise()),projected_area=float(actual_area),true_waist_area=self.sheet.waist.area,
                 area_error=float(actual_area-self.sheet.waist.area),normal_differential_max=float(kap.max()),
                 marked_rim_max_components=np.max(abs(gap),axis=0).tolist(),
                 normal_differential_scope='reference normal, principal curvature only at exact closure')
        aw=np.sqrt(self.wa+.005/len(self.a))
        area=actual_area-self.sheet.waist.area
        return np.concatenate(((self.W*tor).ravel(),(2.5*aw[:,None]*gap).ravel(),
                (1.3*aw[:,None]*charge).ravel(),np.atleast_1d(2*area),
                (.18*self.W*pluspart(kap-4)).ravel(),
                (.08*self.W*pluspart(.11-d['den'])).ravel(),
                (.08*self.W*pluspart(d['y']**2-.91**2)).ravel()))

    def jac(self,x):
        cols=[]
        for i in range(len(x)):
            z=x.astype(complex);z[i]+=1j*1e-20
            cols.append(self.evaluate(z).imag/1e-20)
        return np.array(cols).T


def optimise(work,x,iters,save):
    history=[];r=work.evaluate(x);initial=work.evaluate(x,True)
    for it in range(iters):
        j=work.jac(x);jn=np.maximum(1.,np.linalg.norm(j,axis=0))
        z=j/jn;H=z.T@z;rhs= -z.T@r
        if it==0:
            v=np.sin(np.arange(len(x))+1);v/=np.linalg.norm(v);h=2e-8
            try:err=np.linalg.norm((work.evaluate(x+h*v)-work.evaluate(x-h*v))/(2*h)-j@v)/(1+np.linalg.norm(j@v))
            except ValueError:err=None
        else:err=None
        best=(float(r@r),None,None,None);tested=0;rejected=0
        for lam in (.001,.025,.4,4.):
            dx=np.linalg.solve(H+lam*np.eye(len(x)),rhs)/jn
            for h in (1.,.5,.25,.125,.0625,.015625,.00390625):
                y=x+h*dx
                try:rr=work.evaluate(y)
                except (ValueError,FloatingPointError):rejected+=1;continue
                tested+=1;cost=float(rr@rr)
                if np.isfinite(cost) and cost<best[0]:best=(cost,y,rr,[lam,h])
        history.append(dict(iteration=it,cost_before=float(r@r),cost_after=best[0],step=best[3],active_attempts=tested,
                            chart_rejected=rejected,central_direction_relative_error=err))
        if best[1] is None:break
        _,x,r,_=best;save(x,history)
    return x,dict(initial=initial,final=work.evaluate(x,True),steps=history)


def fixed_spec(vals):
    z=np.fft.rfft(vals,axis=1)/vals.shape[1]
    z[:,1:]*=2
    if vals.shape[1]%2==0:z[:,-1]*=.5
    return z


def raw_cloud(sheet,x,cuts,n,order):
    # Integrate one true periodic definition at constant normal longitude. A nonzero
    # torsion leads to a genuine position defect; the output never substitutes p*e for X_u.
    a0=np.linspace(0,np.pi/2,n//2+1)
    ax,_=sheet.waist.material(a0)
    a=distinct(np.clip(np.r_[a0,ax,angle_grid(sheet.waist,max(24,n//3))],0,np.pi/2))
    aa,xy=mat.angular(a,sheet.waist,sheet.m)
    st,wt=gauss(cuts,order);rr=sheet.rad.fields(st)
    d=sheet.fields(x,rr,aa);_,_,F=vectors(d,a)
    increments=np.einsum('ij,ijkl->ikl',wt.reshape(-1,order),F.reshape(len(cuts)-1,order,len(a),3))
    base=np.column_stack((xy,np.full(len(a),.18)))
    pos=base[None]+np.concatenate((np.zeros_like(base)[None],np.cumsum(increments,axis=0)))
    orig=a[None]+sheet.fields(x,sheet.rad.fields(cuts),aa)['A']
    if not np.all(np.isfinite(pos)) or not np.all(np.diff(orig,axis=1)>0):raise ValueError('Full output normal chart folds')
    height=float(np.trapezoid(pos[-1,:,2],a)*2/np.pi)
    target=np.column_stack((R*np.cos(a),R*np.sin(a),np.full(len(a),height)))
    gap=pos[-1]-target
    weight=mat.step((cuts-(END-.54))/.54)
    pos=pos-weight[:,None,None]*gap[None]
    q=np.arange(n)*2*np.pi/n
    j=np.floor(q/(np.pi/2)).astype(int)
    qr=np.where(j%2==0,q-j*np.pi/2,np.pi/2-(q-j*np.pi/2))
    raw=np.stack([CubicSpline(angle,field)(np.clip(qr,angle[0],angle[-1])) for angle,field in zip(orig,pos,strict=True)])
    raw[:,:,0]*=np.where(np.isin(j%4,[0,3]),1,-1)
    raw[:,:,1]*=np.where(j%4<2,1,-1)
    return raw,q,height,gap,a


class Closed:
    def __init__(self,sheet,x,cfg):
        self.sheet=sheet
        self.s=cut_grid(sheet.rad,cfg['cart_rad_step'])
        raw,u,self.height,self.gap,self.gap_angles=raw_cloud(sheet,x,self.s,cfg['cart_angles'],cfg['cart_quad'])
        self.u=u;self.raw=raw
        self.Z=sraw=fixed_spec(raw-self.base(self.s,u)[0])
        k=np.arange(sraw.shape[1]);odd=k%2==1
        sraw[:,:,0]=sraw[:,:,0].real*odd[None,:]
        sraw[:,:,1]=1j*sraw[:,:,1].imag*odd[None,:]
        sraw[:,:,2]=sraw[:,:,2].real*(~odd)[None,:]
        sraw[0]=0.;sraw[-1]=0.
        zero=np.zeros_like(sraw[0])
        self.sp=make_interp_spline(self.s,sraw,k=5,axis=0,
                         bc_type=([(1,zero),(2,zero)],[(1,zero),(2,zero)]))

    def base(self,s,u):
        wa=self.sheet.waist
        a,xy,k=wa.material(u);c=np.cos(u);sn=np.sin(u)
        z=np.zeros_like(u)
        cyl=np.column_stack((xy,z));cyu=R*np.stack((-np.sin(a),np.cos(a),z),axis=-1)
        cyuu=-R**2*k[:,None]*np.stack((np.cos(a),np.sin(a),z),axis=-1)
        disk=R*np.stack((c,sn,z),axis=-1);du=R*np.stack((-sn,c,z),axis=-1)
        re=[disk-cyl,du-cyu,-disk-cyuu]
        re[0][:,2]=self.height-END-.18
        w=mat.step(s/END);ws=mat.step(s/END,1)/END;wss=mat.step(s/END,2)/END**2
        times=lambda a,v:a[:,None,None]*v[None]
        X=cyl[None]+times(w,re[0]);X[:,:,2]+=.18+s[:,None]
        Xt=times(ws,re[0]);Xt[:,:,2]+=1
        Xu=cyu[None]+times(w,re[1])
        return [X,Xt,Xu,times(wss,re[0]),times(ws,re[1]),cyuu[None]+times(w,re[2])]

    def jets(self,s,u):
        base=self.base(s,u);k=np.arange(len(self.u)//2+1)
        exp=np.exp(1j*k[:,None]*u)
        for j,(t,d) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            base[j]+=np.einsum('nka,ku->nua',self.sp(s,nu=t),exp*((1j*k)**d)[:,None]).real
        return base


def dot(a,b):return np.sum(a*b,axis=-1)


def axis_cap(t):
    t=np.atleast_1d(np.asarray(t,float))
    z0=.02;L=.04
    def one(s):
        zeta=L*quad(lambda y:float(mat.step(y)),0,s/L,epsabs=2e-14)[0]
        speed=mat.step(np.asarray(s/L));acc=mat.step(np.asarray(s/L),1)/L
        p=R*np.cos(zeta/R);v=np.sin(zeta/R)*speed
        vp=np.cos(zeta/R)*speed**2/R+np.sin(zeta/R)*acc
        return p,v,vp
    def rise(s):
        if s==0:return 0.
        return quad(lambda y:float(np.sqrt(1-one(y)[1]**2)),0,s,epsabs=3e-13)[0]
    start_z=rise(L);rows=[]
    for s in t:
        if s<=L:
            p,v,vp=one(s);w=np.sqrt(1-v*v)
            rows.append((p,rise(s),-v,w,-vp,-v*vp/w))
        else:
            ang=min(np.pi/2,(s-L+z0)/R)
            rows.append((R*np.cos(ang),start_z+R*(np.sin(ang)-np.sin(z0/R)),
                -np.sin(ang),np.cos(ang),-np.cos(ang)/R,-np.sin(ang)/R))
    return np.array(rows).T


def pole_rise():
    global _rise
    if '_rise' not in globals():_rise=float(axis_cap([.04+R*np.pi/2-.02])[1,0])
    return _rise


def profile_jets(t,u,height):
    p,z,pt,zt,ptt,ztt=axis_cap(t)
    a=np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=-1)
    b=np.stack((-np.sin(u),np.cos(u),np.zeros_like(u)),axis=-1)
    ez=np.array([0.,0.,1.])
    def world(rad,vert):return rad[:,None,None]*a[None]+vert[:,None,None]*ez
    return [world(p,z+height),world(pt,zt),p[:,None,None]*b[None],
            world(ptt,ztt),pt[:,None,None]*b[None],-p[:,None,None]*a[None]]


def sampled_ball(points,normals):
    X=np.vstack((points,points*np.array([1.,1.,-1.])))
    N=np.vstack((normals,normals*np.array([1.,1.,-1.])))
    tree=cKDTree(X);dist,idx=tree.query(X,k=min(17,len(X)))
    best=np.inf;pair=None
    def take(ids,near):
        nonlocal best,pair
        ds=X[near]-X[ids,None,:]
        sq=dot(ds,ds);den=2*abs(dot(ds,N[ids,None,:]))
        rad=np.divide(sq,den,out=np.full_like(sq,np.inf),where=(sq>1e-16)&(den>1e-14))
        i,j=np.unravel_index(np.argmin(rad),rad.shape)
        if rad[i,j]<best:best=float(rad[i,j]);pair=[int(ids[i]),int(near[i,j])]
    take(np.arange(len(X)),idx)
    aa=np.linspace(0,len(X)-1,min(len(X),1100),dtype=int)
    for start in range(0,len(aa),80):
        ids=aa[start:start+80];take(ids,np.broadcast_to(aa,(len(ids),len(aa))))
    return [best,pair]


def inspect_closed(model,cfg):
    s=np.sort(np.r_[model.s,(model.s[:-1]+model.s[1:])*.5])
    u=2*np.pi*(np.arange(cfg['held_angles'])+.375)/cfg['held_angles']
    X,T,U,TT,TU,UU=model.jets(s,u);p=model.sheet.rad.fields(s)[0][:,None]
    a=dot(T,T);b=dot(T,U)/p;c=dot(U,U)/p**2
    disc=np.sqrt((a-c)**2+4*b*b)
    gram=(abs(a+c-2)+disc)/2;rank=(a+c-disc)/2
    cross=np.cross(U,T);det=dot(cross,cross);N=cross/np.sqrt(np.maximum(det,1e-260))[...,None]
    E=a;F=b*p;G=c*p*p;l=dot(TT,N);m=dot(TU,N);n=dot(UU,N)
    tr=(G*l-2*F*m+E*n)/np.maximum(det,1e-260);kg=(l*n-m*m)/np.maximum(det,1e-260)
    curv=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*kg)))/2
    def extreme(f,method):
        i,j=np.unravel_index(method(f),f.shape);return [float(f[i,j]),float(s[i]),float(u[j])]
    pt=np.r_[np.linspace(0,.04,9),np.linspace(.04,.04+R*np.pi/2-.02,70)[1:]]
    polar=profile_jets(pt,u,model.height);pc,pz,pv,pw,pa,pza=axis_cap(pt)
    polar_k=max(1/R,float(np.max(abs(pv*pza-pw*pa))),float(np.max(abs(pw[:-1]/pc[:-1]))))
    whole_D=max(2*np.linalg.norm(X,axis=-1).max(),2*np.linalg.norm(polar[0],axis=-1).max(),
                2*np.hypot(max(model.sheet.waist.x0,model.sheet.waist.y1),.18))
    w=model.sheet.waist
    wa,xy,_=w.material(u);cyl0=np.column_stack((xy,np.zeros_like(u)));cn=np.stack((np.cos(wa),np.sin(wa),np.zeros_like(wa)),axis=-1)
    seam0=model.jets(np.array([0.,END]),u);true0=model.base(np.array([0.]),u);trueB=profile_jets([0.],u,model.height)
    errors=[[float(np.linalg.norm(v[i]-tt[k][0],axis=-1).max()) for k,v in enumerate(seam0)] for i,tt in enumerate((true0,trueB))]
    iU=slice(None,None,max(1,len(u)//80));iS=slice(None,None,max(1,len(s)//70))
    NN=np.stack((pw[:,None]*np.cos(u),pw[:,None]*np.sin(u),(-pv)[:,None]*np.ones_like(u)),axis=-1)
    cloud=np.vstack((X[iS,iU].reshape(-1,3),polar[0][::2,iU].reshape(-1,3),cyl0[iU],cyl0[iU]+[0.,0.,.18]))
    normals=np.vstack((N[iS,iU].reshape(-1,3),NN[::2,iU].reshape(-1,3),cn[iU],cn[iU]))
    return dict(gram=extreme(gram,np.argmax),smallest_relative_metric_eigenvalue=extreme(rank,np.argmin),
       free_actual_principal_peak=extreme(curv,np.argmax),two_mirror_diameter_lower=float(whole_D),
       sampled_ordered_tangent_ball_ratio=sampled_ball(cloud,normals),true_cap_curvature_max=polar_k,clamped_physical_sixjet_errors=errors,
       tube_radius_upper_from_curvature=float(1/max(curv.max(),polar_k,max(w.curv(0.)[0],w.outer))),true_round_pole_z=model.height+pole_rise(),
       uncorrected_terminal_position_gap=float(np.max(np.linalg.norm(model.gap,axis=1))),
       complete_spatial_sphere='one C2 finite position, waist and polar two-jets clamped; rank/injectivity and reach need separate proof')


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--config',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());out=args.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.perf_counter_ns();doc=dict(status='entered',cases=[],old_PDE=0,old_fits=0,
            fixed_material='epsilon=0 physical waist, common b43190ff meridian, delta=1e-12',pde_closure=False)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tic
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        files={}
        for source in (Path(__file__),Path(mat.__file__),args.config):
            buff=source.read_bytes();files[source.name]={'bytes':len(buff),'sha256':hashlib.sha256(buff).hexdigest()}
        doc['input_files']=files;save()
        for phase in cfg['phases']:
            wa=mat.Waist(phase);row=dict(phase=phase,levels=[],waist=[wa.x0,wa.y1,wa.outer,wa.area])
            doc['cases'].append(row);save();previous=None
            for j,cc in enumerate(cfg['levels']):
                rad=mat.Radial(cc['radial_modes']);sh=Sheet(rad,wa,cc['modes']);work=Work(sh,cc)
                x=np.zeros(sh.nc)
                if previous is not None:
                    oldx,pr,pm=previous
                    gr=np.array([np.mean(rad.bs.t[i+1:i+4]) for i in range(rad.n)])
                    lift=np.linalg.solve(rad.bs(gr),pr.bs(gr))
                    x.reshape(2,rad.n,-1)[:,:,:pm+1]=np.einsum('ij,hjk->hik',lift,oldx.reshape(2,pr.n,pm+1))
                tag=f'phase-{phase:g}-level-{j}'
                z=dict(status='entered',controls=len(x));row['levels'].append(z);save()
                def checkpoint(y,hist):
                    np.savez_compressed(out/(tag+'-controls.npz'),controls=y,phase=phase)
                    z['accepted_iterations']=len(hist);save()
                transferred=x.copy()
                for factor in (1.,.75,.5,.25,0.):
                    x=factor*transferred
                    try:
                        test=work.evaluate(x)
                        if np.all(np.isfinite(test)):break
                    except (ValueError,FloatingPointError):pass
                z['inherited_control_factor']=factor
                x,fit=optimise(work,x,cc['iterations'],checkpoint)
                z['fit']=fit;checkpoint(x,fit['steps'])
                z['radial_endpoint_moment_quadrature_residual']=float(np.max(abs(rad.ode.sol(END)[1:])))
                z['regular_exact_flat_ruling_required']=True
                ck=dict(cc,angles=cc['angles']*2,quad=cc['quad']+2,angle_quad=cc['angle_quad']+1,
                        rad_step=cc['rad_step']/1.6)
                try:
                    held=Work(sh,ck);z['independent']=held.evaluate(x,True)
                    dd=sh.fields(x,held.rr,held.tab)
                    np.savez_compressed(out/(tag+'-free-field.npz'),s=held.s,alpha=held.a,U_minus_alpha=dd['A'],
                         normal_height=dd['y'],U_alpha=dd['den'],torsion=dd['T'],controls=x,phase=phase)
                except (ValueError,FloatingPointError) as err:
                    z.update(status='held chart failed',held_error=repr(err));previous=None;save();continue
                save()
                try:
                    model=Closed(sh,x,cc);z['closed']=inspect_closed(model,cc)
                except (ValueError,FloatingPointError) as err:
                    z.update(status='finite position construction failed',position_error=repr(err));previous=None;save();continue
                np.savez_compressed(out/(tag+'-closed-position.npz'),s=model.s,u=model.u,coeff=model.Z,
                      controls=x,height=model.height,waist_phase=phase,terminal_gap=model.gap,
                      normal_angle=model.gap_angles,quantity='Cartesian residual, clamped quintic radial interpolant, one-sided real Fourier')
                z['status']='complete';previous=(x,rad,sh.m);save()
                print('BROAD_HAIRPIN_CASE',phase,j,z['independent'],z['closed'],flush=True)
        doc['status']='complete' if all(z['status']=='complete' for row in doc['cases'] for z in row['levels']) else 'completed with named held failures';save()
    except Exception as e:
        doc.update(status='partial',exception=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
