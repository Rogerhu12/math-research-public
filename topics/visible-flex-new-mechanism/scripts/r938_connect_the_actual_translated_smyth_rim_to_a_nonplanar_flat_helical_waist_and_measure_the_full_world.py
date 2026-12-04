"""Complete six-derivative Cartesian bridges from the archived polar rim to the true nonplanar flat strip."""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from r938_construct_the_four_quadrant_smoothed_space_helix_and_its_true_flat_material_strip import Helix,dot,mag

Q=np.array([[0,-1,0],[1,0,0],[0,0,-1]],float)
PER=2*np.pi
def clean(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    raise TypeError(type(x).__name__)
def append(f):return np.concatenate((f,f[:1]))
def sp(u,v):return CubicSpline(np.r_[u,PER],append(v),axis=0,bc_type='periodic')
def scale(v,w):return v[...,None]*w
def mix(j,a):
    x,p,u,pp,pu,uu=j;v,w,z=a
    return (scale(v,x),scale(w,x)+scale(v,p),scale(v,u),scale(z,x)+2*scale(w,p)+scale(v,pp),scale(w,u)+scale(v,pu),scale(v,uu))
def quintic(t):return t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t)
def mass_shell(X,N):
    x=np.concatenate((X,X@Q.T));n=np.concatenate((N,N@Q.T))
    return x,n
def pen(X,N,Y,r):
    tree=cKDTree(Y)
    return [float(r-np.min(tree.query(X+sg*r*N,k=1)[0])) for sg in (-1,1)]
def maxcross(x,y):
    return max(float(cdist(v,y).max()) for v in np.array_split(x,max(1,len(x)//110)))
def diameter(x):return maxcross(x,x)

class Boundary:
    def __init__(self,u,X,V,A):
        self.x=sp(u,X);self.v=sp(u,V);self.a=sp(u,A)
        self.v1=self.v.antiderivative();self.a1=self.a.antiderivative();self.a2=self.a.antiderivative(2)
    def primitive(self,u,f,degree):
        k=np.floor(u/PER);y=u-k*PER
        base=f(y)
        if degree==1:return base+scale(k,f(PER))
        s1=self.a1(PER)
        return base+scale(k,f(PER))+scale(PER*k*(k-1)/2+k*y,s1)
    def extend(self,d,u,rate):
        z=rate*d;p=u+z;m=u-z
        V=(self.primitive(p,self.v1,1)-self.primitive(m,self.v1,1))/(2*rate)
        A=(self.primitive(p,self.a2,2)+self.primitive(m,self.a2,2)-2*self.primitive(u,self.a2,2))/(2*rate**2)
        def au(x):return self.primitive(x,self.a1,1)
        ap,am,aa=self.a(p),self.a(m),self.a(u)
        vp,vm=self.v(p),self.v(m);jp,jm=self.v(p,1),self.v(m,1)
        return (self.x(u)+V+A,(vp+vm)/2+(au(p)-au(m))/(2*rate),
          self.x(u,1)+(vp-vm)/(2*rate)+(au(p)+au(m)-2*au(u))/(2*rate**2),
          rate*(jp-jm)/2+(ap+am)/2,(jp+jm)/2+(ap-am)/(2*rate),
          self.x(u,2)+(jp-jm)/(2*rate)+(ap+am-2*aa)/(2*rate**2))

def section(left,right,t,u,L,drift):
    t,u=np.broadcast_arrays(t,u)
    W=quintic(t);a=left.extend(L*t,u,drift);b=right.extend(L*(1-t),u,drift)
    def rate(q,k):return q[0],k*q[1],q[2],k*k*q[3],k*q[4],q[5]
    a=mix(rate(a,L),(1-W[0],-W[1],-W[2]));b=mix(rate(b,-L),W)
    return np.stack([x+y for x,y in zip(a,b)])

def hard_cloud(data,delta):
    x=data['cloud_X'].reshape(-1,3);n=data['cloud_N'].reshape(-1,3)
    step=max(1,len(x)//4800);x=x[::step].copy();n=n[::step].copy()
    x[:,2]+=delta;n=n/mag(n)[:,None]
    return mass_shell(x,n)

def targets(t,L,p0,v0,K0,P1):
    w=quintic(t)[0]
    # Left exact physical logP Taylor data; the generalized cylinder end is flat.
    d1=L*v0/p0;d2=L**2*(-K0-(v0/p0)**2)
    logP=(1-w)*(np.log(p0)+d1*t+d2*t*t/2)+w*np.log(P1)
    return np.exp(logP),L*np.ones_like(t)

def full_metrics(J,P,lam):
    X,T,U,tt,tu,uu=J
    cr=np.cross(T,U);area=mag(cr);N=cr/np.maximum(area,1e-14)[...,None]
    E=dot(T,T);F=dot(T,U);G=dot(U,U);det=area**2
    A=E/lam**2-1;B=F/(P*lam);C=G/P**2-1
    err=(abs(A+C)+np.sqrt((A-C)**2+4*B**2))/2
    h=np.stack([-dot(N,k) for k in (tt,tu,uu)])
    tr=(h[0]*G-2*h[1]*F+h[2]*E)/np.maximum(det,1e-24)
    K=(h[0]*h[2]-h[1]**2)/np.maximum(det,1e-24)
    kk=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*K)))/2
    return dict(X=X,T=T,U=U,N=N,area=area,E=E,F=F,G=G,A=A,B=B,C=C,err=err,h=h,kap=kk,K=K)

def envjet(t,k):
    # sin^3(pi*t) cos(k*pi*t), evaluated together with its two derivatives.
    a=np.pi*t;s=np.sin(a);c=np.cos(a);w=np.cos(k*a);v=np.sin(k*a)
    return s**3*w,np.pi*(3*s*s*c*w-k*s**3*v),np.pi**2*((6*s*c*c-3*s**3)*w-6*k*s*s*c*v-k*k*s**3*w)

def basis(t,u):
    t,u=np.broadcast_arrays(t,u);cols=[]
    for typ,j,k in [('r',0,0),('r',2,0),('r',2,1),('r',0,1),('r',4,0),('z',0,0),
                    ('z',2,0),('z',2,1),('z',0,1),('z',4,0),('a',2,0),('a',2,1),('a',4,0)]:
        f,d,dd=envjet(t,k);sin=np.sin(j*u);cos=np.cos(j*u);zero=np.zeros_like(u)
        er=np.stack([np.cos(u),np.sin(u),zero],axis=-1);et=np.stack([-np.sin(u),np.cos(u),zero],axis=-1)
        ez=np.stack([zero,zero,1+zero],axis=-1)
        if typ=='z':vec=scale(cos,ez);du=scale(-j*sin,ez);ddu=scale(-j*j*cos,ez)
        elif typ=='r':
            vec=scale(cos,er);du=scale(-j*sin,er)+scale(cos,et)
            ddu=scale(-(1+j*j)*cos,er)+scale(-2*j*sin,et)
        else:
            vec=scale(sin,et);du=scale(j*cos,et)-scale(sin,er)
            ddu=scale(-(1+j*j)*sin,et)-scale(2*j*cos,er)
        cols.append(np.stack([scale(f,vec),scale(d,vec),scale(f,du),scale(dd,vec),scale(d,du),scale(f,ddu)]))
    return np.stack(cols)

def gridcase(left,right,L,drift,p,v,K,P,nt,nu,shift=0):
    t=np.unique(np.r_[0.,(np.arange(nt)+.24)/nt,1.]);u=PER*(np.arange(nu)+shift)/nu
    if nu>=120:
        near=np.r_[0.,-.022,-.010,-.0058,-.0035,-.0011,.0011,.0035,.0058,.010,.022]
        u=np.unique(np.r_[u,np.mod((np.arange(4)*np.pi/2)[:,None]+near[None,:],PER).ravel()])
    xx,uu=np.broadcast_arrays(t[:,None],u[None,:])
    # Include extra points in both smoothing transitions at the two exact mirrors.
    t0=np.sin(np.pi*xx)**3
    G=np.stack([t0,t0*np.cos(np.pi*xx),t0*np.cos(2*np.pi*xx)])
    return (section(left,right,xx,uu,L,drift),basis(xx,uu),*targets(xx,L,p,v,K,P),G,t,u)

def instance(c,st):
    J,F,P,lam,G,t,u=st
    return J+np.tensordot(c[:13],F,axes=1),P*np.exp(np.tensordot(c[13:16],G,axes=1)),lam*np.exp(np.tensordot(c[16:19],G,axes=1))

def summary(c,st,hard,r,balls=True):
    J,P,lam=instance(c,st);m=full_metrics(J,P,lam);t,u=st[-2:];ij=np.unravel_index(np.argmax(m['kap']),m['kap'].shape)
    pos,normal=mass_shell(m['X'].reshape(-1,3),m['N'].reshape(-1,3))
    out=dict(gram=float(m['err'].max()),kappa=float(m['kap'][ij]),kap_at=[float(t[ij[0]]),float(u[ij[1]])],
              area_min=float(m['area'].min()),max_R=float(mag(pos).max()),mean_gram=float(m['err'].mean()))
    if balls:
        x,n=hard
        step=max(1,len(pos)//3200);samp=pos[::step];nn=normal[::step]
        out.update(signed_self_full_to_subsample=pen(pos,normal,samp,r),
            signed_surface_to_hard=pen(pos,normal,x,r),signed_hard_to_surface=pen(x,n,samp,r),
            D_lower=max(diameter(samp),maxcross(samp,x)),required_center_D_lower=
            max(diameter(samp-r*nn),maxcross(samp-r*nn,x-r*n))+2*r)
    return out

def fit(c,st,hard,r,nfev):
    xh,nh=hard
    sample=np.arange(0,len(xh),max(1,len(xh)//3000));xd=xh[sample];nd=nh[sample]
    ht=cKDTree(xd);ct=[cKDTree(xd+sg*r*nd) for sg in (-1,1)]
    angles=np.arange(8)*np.pi/8
    def fun(p):
        J,P,lam=instance(p,st);m=full_metrics(J,P,lam)
        blocks=[m['A'].ravel(),(1.414*m['B']).ravel(),m['C'].ravel()]
        D=m['h']
        for a in angles:
            v=np.cos(a)/lam;w=np.sin(a)/P
            g=m['E']*v*v+2*m['F']*v*w+m['G']*w*w;h=D[0]*v*v+2*D[1]*v*w+D[2]*w*w
            blocks.append((.53*np.maximum(0,r*np.abs(h)-g)).ravel())
        x=m['X'].reshape(-1,3);n=m['N'].reshape(-1,3)
        for sg,tree in zip((-1,1),ct):
            blocks.append(5*np.maximum(0,r-ht.query(x+sg*r*n)[0]))
            blocks.append(5*np.maximum(0,r-tree.query(x)[0]))
        blocks.extend([.14*p[:13],.10*p[13:]])
        return np.concatenate(blocks)
    b=np.r_[np.full(13,.28),np.full(6,.32)]
    res=least_squares(fun,c,bounds=(-b,b),max_nfev=nfev,ftol=1e-7,xtol=1e-7,gtol=1e-7)
    return res.x,dict(nfev=res.nfev,njev=res.njev,cost=res.cost,status=res.status)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);tick=time.perf_counter_ns()
    raw=Path('restored-fine.npz').read_bytes()
    assert len(raw)==cfg['fine_bytes'] and hashlib.sha256(raw).hexdigest()==cfg['fine_sha256']
    src=np.load('restored-fine.npz');us=src['u'];P0=float(src['P']);v0=float(src['v']);K0=float(src['K'])
    A0=-src['n'][:,None]*src['F'][:,:,2];V0=src['F'][:,:,0];c0=np.zeros(19);models=[];hardreceipts=[];reports=[]
    def save(stage):
        report=dict(stage=stage,hard=hardreceipts,all_base=[dict(score=z[0],H=z[1],r=z[2],A=z[3],c=z[4],L=z[5],work=z[9]) for z in models],results=reports,elapsed_ns=time.perf_counter_ns()-tick)
        f=out/'summary.tmp';f.write_text(json.dumps(report,indent=2,default=clean)+'\n');f.replace(out/'summary.json')
    for aa,cc in cfg['waists']:
        waist=Helix(aa,cc,cfg['seam_fraction']);wd=waist.mark()
        assert wd['room_after_sweep']>.001
        u=PER*np.arange(cfg['angular_hard'])/cfg['angular_hard']
        W=waist.at(u,waist.sleeve);right=Boundary(u,W[0],W[1],W[3])
        search=PER*(np.arange(cfg['angular_hard'])+.37)/cfg['angular_hard'];actual=waist.at(search,waist.sleeve)
        rhs=[right.x(search),right.v(search),right.x(search,1),right.a(search),right.v(search,1),right.x(search,2)]
        wd['six_interpolated_rim_differences']=[float(np.max(mag(q-v))) for q,v in zip(rhs,actual)]
        ids=np.arange(0,len(u),max(1,len(u)//384));we=W[0][ids];wn=np.cross(W[2][ids],W[1][ids]);wn/=mag(wn)[:,None]
        we,wn=mass_shell(we,wn)
        for H,r in cfg['setups']:
            X0=src['X'].copy();X0[:,2]+=H-1.06;left=Boundary(us,X0,V0,A0)
            hard=hard_cloud(src,H-1.06);xx,nn=hard
            frame=src['F'];e0=frame[:,:,1];n0=frame[:,:,2]
            exact_left=[X0,V0,P0*e0,A0,v0*e0-P0*src['m'][:,None]*n0,-P0*v0*V0-P0*P0*src['ell'][:,None]*n0]
            left_at=[left.x(us),left.v(us),left.x(us,1),left.a(us),left.v(us,1),left.x(us,2)]
            hrec=dict(H=H,r=r,waist=wd,left_six_physical_trace_discrepancies=[float(np.max(mag(x-y))) for x,y in zip(left_at,exact_left)],waist_to_poles=pen(we,wn,xx,r),poles_to_waist=pen(xx,nn,we,r),
                hard_cross_width=maxcross(we,xx),hard_center_required=maxcross(we-r*wn,xx-r*nn)+2*r)
            hardreceipts.append(hrec);save('new-hard-wallet')
            for L in cfg['lengths']:
                drift=cfg['angular_drift'];st=gridcase(left,right,L,drift,P0,v0,K0,waist.P,14,40,.13)
                sm=summary(c0,st,(np.r_[xx,we],np.r_[nn,wn]),r,False)
                score=sm['gram']+.45*np.log1p(sm['kappa'])+2*max(0,*hrec['waist_to_poles'],*hrec['poles_to_waist'])
                models.append((score,H,r,aa,cc,L,left,right,waist,sm,hrec));save('new-full-initial-position')
    models.sort(key=lambda row:row[0]);selected=[];used=set()
    for row in models:
        key=(row[3],row[4])
        if key in used:continue
        selected.append(row);used.add(key)
        if len(selected)==cfg['fit_count']:break
    for number,sel in enumerate(selected):
        _,H,r,A,c,L,left,right,waist,base,hrec=sel
        xx,nn=hard_cloud(src,H-1.06)
        uu=PER*np.arange(450)/450;cols=[]
        for ss in (0.,waist.sleeve,-waist.sleeve):
            W=waist.at(uu,ss);n=np.cross(W[2],W[1]);cols.append((W[0],n/mag(n)[:,None]))
        hard=(np.concatenate([xx]+[x for x,n in cols]),np.concatenate([nn]+[n for x,n in cols]))
        st=gridcase(left,right,L,cfg['angular_drift'],P0,v0,K0,waist.P,22,62,.12)
        cnew,rec=fit(c0,st,hard,r,cfg['nfev'])
        held=[]
        item=dict(H=H,r=r,A=A,c=c,L=L,initial=base,hard=hrec,fit=rec,controls=cnew.tolist(),held=held)
        reports.append(item);save('new-physical-fit')
        np.savez_compressed(out/('coefficients-'+str(number)+'.npz'),controls=cnew,H=H,A=A,c=c,L=L,sleeve=waist.sleeve)
        for nt,nu,sh in cfg['held']:
            z=gridcase(left,right,L,cfg['angular_drift'],P0,v0,K0,waist.P,nt,nu,sh)
            g=summary(cnew,z,hard,r)
            J,P,lam=instance(cnew,z);g0=full_metrics(J,P,lam)
            np.savez_compressed(out/('world-'+str(number)+'-'+str(nt)+'.npz'),t=z[-2],u=z[-1],
                    X=J[0],N=g0['N'],P=P[:,0],lapse=lam[:,0],gram=g0['err'],kappa=g0['kap'],
                    controls=cnew,H=H,A=A,c=c,L=L,sleeve=waist.sleeve)
            held.append(g);save('new-held-world')
        print('HELICAL_WAIST_COMPLETE_WORLD',json.dumps(item,default=clean),flush=True)
    report=dict(hard=hardreceipts,all_base=[dict(score=z[0],H=z[1],r=z[2],A=z[3],c=z[4],L=z[5],work=z[9]) for z in models],
                results=reports,previous_polar_or_bridge_integrations=0,elapsed_ns=time.perf_counter_ns()-tick)
    (out/'summary.json').write_text(json.dumps(report,indent=2,default=clean)+'\n')
    print('HELICAL_WAIST_TOTAL',json.dumps(dict(hard=len(hardreceipts),base=len(models),fits=len(reports),
          elapsed_ns=report['elapsed_ns'])),flush=True)

if __name__=='__main__':main()
