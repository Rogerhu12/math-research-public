"""Assemble the complete screw annulus as a true scalar normal graph on its tubular return.
The metric chart is independent of the geometry splice. Quadrature stabilizes the signed double-root square root.
"""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
from numpy.polynomial.legendre import leggauss
import world as W
import free_spine as F
from sections import signed_witness,log_metric,local

TAU=2*np.pi
J=W.Jet
def curve(y):
    n=len(y);t=np.linspace(0,TAU,n+1);return make_interp_spline(t,np.concatenate([y,y[:1]],axis=0),k=5,bc_type='periodic')
def fftder(y):
    k=np.fft.fftfreq(len(y),1/len(y));return np.fft.ifft(np.fft.fft(y,axis=0)*(1j*k[:,None]),axis=0).real
def dots(a,b):
    return sum(x*y for x,y in zip(a,b))
def sub(a,b):
    return [x-y for x,y in zip(a,b)]
def get(func,arg):
    return [W.compose(func,arg,k) for k in range(3)]
def hard(m,U,S):
    c=get(m['C'],U);a=m['om']*S;co=W.cs(a);si=W.sn(a)
    return [c[0]*co-c[1]*si,c[1]*co+c[0]*si,c[2]+m['v']*S]
def hard_jac(m,U,S):
    t=U.a[0]%TAU;ss=S.a[0];p=m['C'](t);cu=m['C'](t,nu=1);co=np.cos(m['om']*ss);si=np.sin(m['om']*ss)
    x=p[...,0]*co-p[...,1]*si;y=p[...,0]*si+p[...,1]*co
    return ([cu[...,0]*co-cu[...,1]*si,cu[...,0]*si+cu[...,1]*co,cu[...,2]],[-m['om']*y,m['om']*x,np.zeros_like(x)+m['v']])
def build(z,v,n):
    p=np.asarray(z['par']);R=p[9];side=z['side'];W.P[:]=p[:15]
    u=np.arange(n)*TAU/n;f,d,z0,m,g=W.dat(u)
    ss=np.linspace(-.54,.54,127);root=float(ss[np.argmax(F.metric_speed(ss,v,p))])
    for j in range(7):
        val,dd,ddd=F.metric_speed(root,v,p,True);root-=np.clip(dd/ddd,-.04,.04)
    V=float(F.metric_speed(root,v,p));om=np.sqrt(V)
    r=np.sqrt(f*f-v*v)/om;dr=f*d/(om*om*r)
    x=(u-root+np.pi/2)%np.pi-np.pi/2
    h=np.sign(np.sin(u-root))*np.sqrt(np.maximum(0,m*m-dr*dr))
    ix=abs(x)<.06;nodes,w=leggauss(12);lam=(1+nodes)/2
    _,_,dd=F.metric_speed(root+x[ix,None]*lam,v,p,True)
    fac=-((w*(1-lam)/2)*dd).sum(1)/V
    if np.any(fac<=0):raise ValueError('local double root')
    h[ix]=np.sign(np.sin(u[ix]-root))*abs(x[ix])*m[ix]*np.sqrt(fac)
    pu=v*h/(r*f);zu=-om*r*h/f;ang=W.numericalperiodic(pu)+om*g
    C=np.column_stack([r*np.cos(ang),r*np.sin(ang),W.numericalperiodic(zu)+v*g])
    nr=(om*r*zu-v*r*pu)/(f*m);na=v*dr/(f*m);nz=-om*r*dr/(f*m)
    N=-side*np.column_stack([nr*np.cos(ang)-na*np.sin(ang),nr*np.sin(ang)+na*np.cos(ang),nz])
    G=C-R*N;dg=fftder(G);T=dg/W.norm(dg)[:,None];B=np.cross(T,N);B/=W.norm(B)[:,None]
    Cu=fftder(C);S=W.scale*np.column_stack([-om*C[:,1],om*C[:,0],np.full(n,v)])
    a=(S*T).sum(1)/(Cu*T).sum(1);b=((S-a[:,None]*Cu)*B).sum(1)/R
    if b.max()<0:B=-B;b=-b
    if b.min()<=0:raise ValueError('wrong contact direction')
    alpha=curve(a/b);nu=.12/max(1.,np.max(abs(alpha(u,nu=1))))
    model=dict(om=om,v=v,R=R,C=curve(C),G=curve(G),T=curve(T),N=curve(N),B=curve(B),b=curve(b),alpha=alpha,nu=nu)
    hess=height(model,J(u,1,0),J(u*0,0,1)).a[5]
    model['hww']=curve(hess)
    model['check']=dict(root=root,omega=om,orthogonal=float(abs((T*N).sum(1)).max()),hww_max=float(abs(hess).max()),b_min=float(b.min()),b_max=float(b.max()))
    return model
def height(m,U,V):
    # Foot station and azimuth are prescribed. Solve two tangent equations for the source hard point.
    C=get(m['C'],U);G=get(m['G'],U);T=get(m['T'],U);N=get(m['N'],U);B=get(m['B'],U)
    cv=W.cs(V);sv=W.sn(V);bt=[cv*b-sv*n for b,n in zip(B,N)];nw=[cv*n+sv*b for b,n in zip(B,N)]
    hU=U;hS=V*0
    for i in range(5):
        hp=hard(m,hU,hS);offset=sub(hp,G)
        e=dots(offset,T);f=dots(offset,bt)
        du,ds=hard_jac(m,hU,hS);t=[z.a[0] for z in T];ww=[z.a[0] for z in bt]
        aa=dots(du,t);bb=dots(ds,t);cc=dots(du,ww);dd=dots(ds,ww);det=aa*dd-bb*cc
        if np.min(abs(det))<1e-6:raise ValueError('singular hard graph inverse')
        hU=hU-(dd*e-bb*f)/det;hS=hS-(-cc*e+aa*f)/det
    hp=hard(m,hU,hS)
    return dots(sub(hp,C),nw)-2*m['R']*W.sn(V*.5)*W.sn(V*.5)
def proj(m,U,S):
    hp=hard(m,U,S);t=U
    for i in range(5):
        g=get(m['G'],t);tt=get(m['T'],t)
        d=sub(hp,g);e=dots(d,tt)
        tv=t.a[0]%TAU
        der=sum(x.a[0]*y for x,y in zip(d,np.moveaxis(m['T'](tv,nu=1),-1,0)))-sum(x.a[0]*y for x,y in zip(tt,np.moveaxis(m['G'](tv,nu=1),-1,0)))
        t=t-e/der
    d=sub(hp,get(m['G'],t));xx=dots(d,get(m['N'],t));yy=dots(d,get(m['B'],t));z=yy/xx;val=z.a[0]
    ang=W.chain(z,np.arctan(val),1/(1+val**2),-2*val/(1+val**2)**2)
    return t,ang
def kern(x):
    inside=abs(x)<1;z=np.clip(x,-1,1);z2=z*z
    k=np.where(inside,(1-z2)**4,0);dk=np.where(inside,-8*z*(1-z2)**3,0)
    integ=z*(1+z2*(-4/3+z2*(6/5+z2*(-4/7+z2/9))))
    return integ,k,dk
def mask(arg,lo,hi):
    v=arg.a[0];z,d,e=W.cutoff((abs(v)-lo)/(hi-lo))
    return W.chain(arg,z,d*np.sign(v)/(hi-lo),e/(hi-lo)**2)
def finite_argument(y,cap):
    v=y.a[0];return W.chain(y,np.clip(v,-cap,cap),(abs(v)<cap).astype(float),np.zeros_like(v))
def base_register(m,U,Q):
    vv=Q.a[0];be=W.compose(m['b'],U);a=.005;L=.55;sc=1-a/L
    fa,ha,da=kern(vv/a);fL,hL,dL=kern(vv/L)
    corr=W.chain(Q,a*(fa-fL)/sc,(ha-a*hL/L)/sc,(da/a-a*dL/L**2)/sc)
    V=Q+(be-1)*corr;nu=m['nu'];z=V.a[0]/nu;_,k,dk=kern(z)
    clipped=np.clip(z,-1,1)
    ddk=np.where(abs(z)<1,-8*(1-clipped**2)**2*(1-7*clipped**2),0)
    A=U+W.compose(m['alpha'],U)*V*W.chain(V,k,dk/nu,ddk/nu**2)
    return A,V
def material_map(m,U,Q):
    oldU,oldW=base_register(m,U,Q)
    clip=finite_argument(Q,.0021);nearU,nearW=base_register(m,U,clip)
    targetU,targetW=proj(m,U,W.scale*clip);c=mask(Q,.00035,.002)
    return oldU+c*(targetU-nearU),oldW+c*(targetW-nearW)
def ramp(V,a,outer):
    # Make the even integrated cutoff a univariate spline once; internal values use true quadrature.
    qs=V.a[0]
    z=np.minimum(abs(qs)/a,2.)
    key=float(a)
    if key not in RAMP:
        from scipy.integrate import cumulative_simpson
        t=np.linspace(0,2,8193);cv=W.cutoff(t-1)[0]
        slope=cumulative_simpson(cv,x=t,initial=0)
        val=cumulative_simpson(slope,x=t,initial=0)
        RAMP[key]=(make_interp_spline(t,val,k=5),make_interp_spline(t,slope,k=5),val[-1],slope[-1])
    val,slope,v2,s2=RAMP[key]
    p=val(z)*a*a+np.maximum(abs(qs)-2*a,0)*a*s2
    vv=slope(z)*a*np.sign(qs);dd=W.cutoff(abs(qs)/a-1)[0]
    return W.chain(V,p,vv,dd)*mask(V,outer*.5,outer)
RAMP={}
def asarray(y,shape):
    return np.stack([np.stack([b.a[i]+np.zeros(shape) for b in y],axis=-1) for i in range(6)],axis=-2)
def field(m,us,qs,a,outer,registered):
    U=J(us,1,0);Q=J(qs,0,1)
    A,V=material_map(m,U,Q) if registered else (U,Q)
    jac=A.a[1]*V.a[2]-A.a[2]*V.a[1]
    vv=finite_argument(V,2.1*a);true=height(m,A,vv)
    hww=W.compose(m['hww'],A)
    h=mask(V,a,2*a)*(true-hww*V*V*.5)+ramp(V,a,outer)*hww
    # In the inner region use its exact graph value to avoid quadrature cancellation at the stitching seam.
    inside=abs(V.a[0])<.999999*a
    h=J(*[np.where(inside,x,y) for x,y in zip(true.a,h.a)])
    N=get(m['N'],A);B=get(m['B'],A);G=get(m['G'],A)
    co=W.cs(V);si=W.sn(V)
    X=[gi+(m['R']+h)*(ni*co+bi*si) for gi,ni,bi in zip(G,N,B)]
    Wout=asarray(X,us.shape)
    hm=inside&(abs(qs)<.00035)
    exact=asarray(hard(m,U,W.scale*Q),us.shape)
    err=[float(abs(Wout[...,j,:]-exact[...,j,:])[hm].max()) if hm.any() and registered else None for j in range(6)]
    return Wout,float(np.min(jac)),err
def one(z,bases,vv,n,order,a,outer,out=None):
    u=np.arange(order)*TAU/order
    # Resolve the physical graph and the unrelated material chart at their own scales.
    q=np.unique(np.r_[np.arange(max(order,128))*TAU/max(order,128)-np.pi,[0.],np.geomspace(a/7,.64,38),-np.geomspace(a/7,.64,38),np.linspace(a,2*a,11),-np.linspace(a,2*a,11),[.00035,.002,.005],[-.00035,-.002,-.005]])
    U,Q=np.meshgrid(u,q,indexing='ij')
    diam=[];K=[];Kphys=[];labels=[];XX=[];NN=[];gs=[];areas=[];jj=[];errors=[];checks=[];mats=[];acts=[]
    for j,(v,raw0) in enumerate(zip(vv,bases)):
        m=build(z,float(v),n);checks.append(m['check'])
        X,Jmin,er=field(m,U,Q,a,outer,True)
        world,_,_=field(m,U,Q,a,outer,False)
        G,N,k,ar=local(X)
        _,nphys,kp,arp=local(world)
        pts=world[...,0,:].reshape(-1,3)
        hull=ConvexHull(pts);diam.append(float(pdist(pts[hull.vertices]).max()))
        row=np.unravel_index(k.argmax(),k.shape);rp=np.unravel_index(kp.argmax(),kp.shape)
        labels.append([float(u[row[0]]),float(q[row[1]]),float(u[rp[0]]),float(q[rp[1]])])
        K.append(float(k.max()));Kphys.append(float(kp.max()))
        XX.append(pts);NN.append(nphys.reshape(-1,3));gs.append(G);mats.append(X[...,0,:]);jj.append(Jmin);errors.append(er)
        areas.append(float(np.mean(np.trapezoid(np.c_[arp,arp[:,:1]],x=np.r_[q,q[0]+TAU],axis=1))*TAU))
        check_world=float(abs(m['C'](raw0['u'])-raw0['C']).max())
        check_n=float(abs(m['N'](raw0['u'])+z['side']*raw0['N']).max())
        acts.append([check_world,check_n])
        if out:
            np.savez_compressed(out/f'scalar-normal-complete-order-{order}-phase-{j}.npz',u=u,q=q,W=X.astype(np.float32),normal=N.astype(np.float32),physical_W=world.astype(np.float32),v=v)
    D=diam[0];r=.1*D;balls=[]
    for p,nn in zip(XX,NN):
        x=p+r*nn;y=p-r*nn;tree=cKDTree(p)
        balls.append([float(tree.query(x)[0].min()-r),float(tree.query(y)[0].min()-r),float(cKDTree(x).query(y)[0].min()-2*r)])
    S=[log_metric(a1,b) for i,a1 in enumerate(gs) for b in gs[:i]]
    # Measure inner hard metric on a COMMON fixed material interval even when the graph coordinate maps differ.
    hard_width=min(.00030,a/(3*max(c['b_max'] for c in checks)))
    hmask=abs(q)<=hard_width;hard_log=max(x[:,hmask].max() for x in S)
    ir=np.arange(0,order,max(1,order//64))
    # The finite weighted test uses the literal hard circle or the literal far soft grid only.
    ptsq=np.r_[0.,np.arange(2,15)*TAU/16]
    iq=np.unique([int(np.argmin(abs(np.angle(np.exp(1j*(q-s)))))) for s in ptsq])
    A=mats[0][np.ix_(ir,iq)].reshape(-1,3);B=mats[-1][np.ix_(ir,iq)].reshape(-1,3)
    pro=[signed_witness(A,B,s) for s in (1,-1)]
    macro=max(min(v1['lower'] for v1 in pro),abs(pdist(A)-pdist(B)).max()/2)
    info=dict(a=a,outer=outer,order=order,radial_resolution=n,D=diam,actual_K_mapped=K,actual_K_geometric=Kphys,curvature_labels=labels,ball=balls,minimum_registration_jacobian=min(jj),minimum_phase_jacobians=jj,maximum_hard_world_six=np.array(errors,dtype=float).max(0).tolist(),hard_width=hard_width,hard_log=float(hard_log),pair_log=float(max(s.max() for s in S)),areas=areas,movement_lower=float(macro/D),movement_finite_upper=float(min(o['upper'] for o in pro)/D),diameter_change_ratio=float(abs(diam[-1]-D)/(2*D)),input_numerical_deviations=acts,actual_contact=checks,signed_weights=pro,u_witness=u[ir].tolist(),q_witness=q[iq].tolist())
    print('world normal graph',json.dumps({k:info[k] for k in ['a','outer','order','D','actual_K_mapped','actual_K_geometric','curvature_labels','ball','minimum_registration_jacobian','maximum_hard_world_six','hard_width','hard_log','pair_log','areas','movement_lower','movement_finite_upper','diameter_change_ratio','input_numerical_deviations']}),flush=True)
    return info
def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    z=next(x for x in json.loads((root/'actual-geometry-and-movement.json').read_text())['held'] if x['index']==2)
    print('precise shape parameters',json.dumps(z['par']),z['side'],z['pitches'],z['take_last_as_initial'],flush=True)
    with np.load(root/'actual-full-return-2.npz') as v:
        ids=np.array([0,3,7,10,13,17,20]);ids=20-ids if z['take_last_as_initial'] else ids
        vv=v['v'][ids];bases=[dict(u=v['u'],C=v['C'][i],N=v['N'][i]) for i in ids]
    results=[]
    for a,outer,order,n in [(.00025,.4,80,2048),(.00008,.4,80,2048)]:
        results.append(one(z,bases,vv,n,order,a,outer))
        (out/'true-complete-normal-graph-price.json').write_text(json.dumps(dict(z=z,results=results),indent=1))
    win=min(results,key=lambda s:max(max(s['actual_K_geometric']),max(s['actual_K_mapped'])))
    for order,n in [(160,4096),(256,6144)]:
        results.append(one(z,bases,vv,n,order,win['a'],win['outer'],out if order==256 else None))
        (out/'true-complete-normal-graph-price.json').write_text(json.dumps(dict(z=z,results=results),indent=1))
if __name__=='__main__':main()
