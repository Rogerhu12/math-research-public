"""Change the actual convex sections of a closed screw carrier while keeping their perimeter and the full wide contact arc.

Physical curvature distributions and both endpoint bodies are independently variable. A separate material diffeomorphism
is the identity on the complete true screw splice. All geometry and image diameters are evaluated without that diffeomorphism.
"""
import json
from pathlib import Path
from math import comb
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
import world as W
import free_spine as F

TAU=2*np.pi
CUT=.65
PI=np.pi
def norm(x):
    return np.linalg.norm(x,axis=-1)
def derivative(x,axis,degree=1):
    n=x.shape[axis]
    sh=[1]*x.ndim;sh[axis]=n
    k=np.fft.fftfreq(n,1/n).reshape(sh)
    return np.fft.ifft(np.fft.fft(x,axis=axis)*(1j*k)**degree,axis=axis).real
def periodic(x,axis=0):
    n=x.shape[axis]
    data=np.concatenate([x,np.take(x,[0],axis=axis)],axis=axis)
    return CubicSpline(np.linspace(0,TAU,n+1),data,axis=axis,bc_type='periodic')
def make_table():
    theta=np.linspace(0,TAU,4097)
    x=np.clip((theta-CUT)/(TAU-2*CUT),0,1)
    chosen=(theta>CUT)&(theta<TAU-CUT)
    rows=[]
    for phase,j in [(0,0),(0,1),(1,1),(0,2)]:
        modes=np.arange(-4,5)+j
        coef=np.array([(-1)**h*comb(8,h)/256 for h in range(9)])
        freq=1j*TAU*modes/(TAU-2*CUT)
        exp=np.exp(1j*TAU*x[:,None]*modes)
        cols=np.stack([exp@(coef*freq**j1) for j1 in range(4)],axis=1)
        cols=cols.real if phase==0 else cols.imag
        denom=max(abs(cols[:,1]+cols[:,3]))
        cols*=chosen[:,None]/denom;rows.append(cols)
    return CubicSpline(theta,np.stack(rows,axis=1),axis=0,bc_type='periodic')
TABLE=make_table()
def tables(theta):
    a=np.asarray(theta)%TAU
    b=TABLE(a)
    return np.where(((a>CUT)&(a<TAU-CUT))[...,None,None],b,0.)
def fields(x,u,t):
    su,cu=np.sin(u),np.cos(u)
    v=(2*t-1)
    return np.stack([(x[1]+v*x[2])*(1+.45*cu)+x[3]*su,
                     (x[4]+v*x[5])*(1-.45*su)+x[6]*cu,
                     x[7]+v*x[8]+x[9]*np.sin(2*u),
                     x[10]+v*x[11]+x[12]*np.cos(2*u)],axis=-1)
def physical_curve(q,coef):
    q=q%TAU
    theta=q.copy()
    for _ in range(9):
        P=tables(theta)
        defect=theta+np.einsum('...j,...j->...',coef,P[...,0]+P[...,2])-q
        speed=1+np.einsum('...j,...j->...',coef,P[...,1]+P[...,3])
        if np.min(speed)<.2: raise ValueError('nonpositive angular curvature radius')
        theta-=defect/speed
        if max(abs(defect).flat)<4e-13:break
    P=tables(theta)
    err=theta+np.sum(coef*(P[...,0]+P[...,2]),axis=-1)-q
    if np.max(abs(err))>4e-10:raise ValueError('section arclength inversion')
    h=1+np.sum(coef*P[...,1],axis=-1)
    hp=np.sum(coef*P[...,2],axis=-1)
    n=h*np.cos(theta)-hp*np.sin(theta)
    b=h*np.sin(theta)+hp*np.cos(theta)
    return n,b
def shape_setup(z,source):
    old=np.load(source/f"actual-full-return-{z['index']}.npz")
    orientation=np.arange(len(old['v']))
    if z['take_last_as_initial']:orientation=orientation[::-1]
    result=[]
    for idx in orientation:
        C=old['C'][idx];n=-z['side']*old['N'][idx];S=np.column_stack([-old['omega'][idx]*C[:,1],old['omega'][idx]*C[:,0],np.full(len(C),old['v'][idx])])
        result.append((C,n,S,old['v'][idx]))
    old.close()
    return result
def registration(x,u,q,t):
    # This clock is exactly the identity on the whole old splice. It can never change the shape or diameter.
    distance=np.minimum(q%TAU,TAU-q%TAU)
    h=np.clip((distance-CUT)/(1.65-CUT),0,1)
    eta=h**4*(35+h*(-84+h*(70-20*h)))
    v=2*t-1
    move=(x[13]+v*x[14])+(x[15]+v*x[16])*np.sin(u)+(x[17]+v*x[18])*np.cos(u)
    return u+eta*move
def chart(base,R,side):
    C,n,S,v=base
    Cu=derivative(C,0);nu=derivative(n,0)
    ds=Cu-R*nu
    T=ds/norm(ds)[:,None]
    b=np.cross(T,n);b/=norm(b)[:,None]
    perp=S-((S*T).sum(1)/(Cu*T).sum(1))[:,None]*Cu
    signs=np.sign((perp*b).sum(1))
    if signs.min()!=signs.max() or np.min((Cu*T).sum(1))<=.015:raise ValueError('mixed contact orientation')
    b*=signs[0]
    return periodic(np.concatenate([C,n,b],axis=1))
def physical(z,x,base,t,U,Q,registered,sp=None):
    R=z['par'][9]*np.exp(x[0])
    if sp is None:sp=chart(base,R,z['side'])
    V=registration(x,U,Q,t) if registered else U
    f=fields(x,V,t)
    if np.sum(abs(f),axis=-1).max()>.77:raise ValueError('convex section radius budget')
    rel,b=physical_curve(Q,f)
    cp=sp(V%TAU)
    return cp[...,:3]+R*((rel-1)[...,None]*cp[...,3:6]+b[...,None]*cp[...,6:9])
def surface_jets(X):
    xu=derivative(X,0);xq=derivative(X,1)
    return np.stack([X,xu,xq,derivative(xu,0),derivative(xu,1),derivative(xq,1)],axis=-2)
def local(W1):
    xu,xq=W1[...,1,:],W1[...,2,:]
    n=np.cross(xu,xq);area=norm(n)
    if area.min()<1e-4:raise ValueError('small area density')
    n/=area[...,None]
    E=(xu*xu).sum(-1);F2=(xu*xq).sum(-1);G=(xq*xq).sum(-1)
    L,M,N=np.moveaxis(np.sum(W1[...,3:,:]*n[...,None,:],axis=-1),-1,0)
    H=(G*L-2*F2*M+E*N)/(2*area**2)
    K=(L*N-M*M)/area**2
    kapp=abs(H)+np.sqrt(np.maximum(0,H*H-K))
    return np.stack([E,F2,G],axis=-1),n,kapp,area
def log_metric(a,b):
    E,F0,G=np.moveaxis(a,-1,0);e,f,g=np.moveaxis(b,-1,0)
    det=E*G-F0**2;detb=e*g-f*f
    tr=(E*g+G*e-2*F0*f)/det
    lam=(tr+np.sqrt(np.maximum(0,tr**2-4*detb/det)))/2
    return np.maximum(abs(np.log(lam)),abs(np.log(detb/(det*lam))))
def evaluate(z,bases,x,n,indices,extra=False):
    A=np.arange(n)*TAU/n;U,Q=np.meshgrid(A,A,indexing='ij')
    Ks=[];vs=[];gs=[];areas=[];dets=[];balls=[];matches=[];Ds=[];pos=[];normals=[]
    for k in indices:
        t=k/(len(bases)-1);r=z['par'][9]*np.exp(x[0])
        sp=chart(bases[k],r,z['side'])
        X=physical(z,x,bases[k],t,U,Q,False,sp);Y=physical(z,x,bases[k],t,U,Q,True,sp)
        G,N,kap,ar=local(surface_jets(X));g,ny,ky,ary=local(surface_jets(Y))
        gs.append(g);pos.append(X);matches.append(Y);normals.append(N)
        pts=X.reshape(-1,3)
        if k in (indices[0],indices[-1]) or extra:
            hull=ConvexHull(pts)
            Ds.append(float(pdist(pts[hull.vertices]).max()))
        else:Ds.append(np.nan)
        Ks.append(float(kap.max()));areas.append(TAU**2*float(ar.mean()));dets.append(float(ary.min()))
    D=Ds[0];Rgoal=.1*D;clearance=1.
    for P,N in zip(pos,normals):
        if not extra:
            P=P[::2,::2];N=N[::2,::2]
        P=P.reshape(-1,3);N=N.reshape(-1,3)
        kd=cKDTree(P);a=P+Rgoal*N;b=P-Rgoal*N
        ball=min(kd.query(a)[0].min()-Rgoal,kd.query(b)[0].min()-Rgoal,cKDTree(a).query(b)[0].min()-2*Rgoal)
        clearance=min(clearance,ball/Rgoal)
        balls.append(float(ball))
    raw=matches[0];terminal=matches[-1]
    ids=np.arange(0,n,max(1,n//32))
    js=np.arange(0,n,max(1,n//12))
    X=raw[np.ix_(ids,js)].reshape(-1,3);Y=terminal[np.ix_(ids,js)].reshape(-1,3)
    chord=float(np.max(abs(pdist(X)-pdist(Y)))/2)
    diffs=[log_metric(a,b) for i,a in enumerate(gs) for b in gs[:i]]
    mx=float(max(a.max() for a in diffs));rms=float(np.sqrt(np.mean([np.mean(a*a) for a in diffs])))
    # Check every sampled same-longitude route outside either registration splice.
    du=norm(derivative(raw,0));incr=(du+np.roll(du,-1,axis=0))*(PI/n)
    dist=np.concatenate([np.zeros((1,n)),np.cumsum(incr,axis=0)])
    route=0.
    for j in range(0,n,max(1,n//24)):
        if min(A[j],TAU-A[j])<CUT:continue
        lengths=abs(dist[:-1,j,None]-dist[None,:-1,j]);lengths=np.minimum(lengths,dist[-1,j]-lengths)
        c=norm(terminal[:,None,j]-terminal[None,:,j])
        route=max(route,float(np.max(c-lengths)))
    dat=dict(index=z['index'],x=x.tolist(),D0=D,Ds=Ds,K=Ks,area=areas,relative_area=max(areas)/min(areas),min_J=min(dets),ratio=chord/D,image_diameter_lower=abs(Ds[-1]-D)/(2*D),focal=Rgoal*max(Ks),ball=balls,ball_ratio=clearance,all_time_log=mx,all_time_rms=rms,route=route)
    return dat
def cost(z):
    if z is None:return 1e3
    # Feasible candidates are always compared in a separate pool; this only proposes new candidates.
    return (14*max(z['focal']-1,0)+28*max(-z['ball_ratio']-1e-5,0)+
            2*max(.304-z['ratio'],0)+1.8*z['route']/z['D0']+.32*z['all_time_log']+
            .11*z['all_time_rms']+.9*np.log(z['relative_area']))
def rank(z):
    return (max(z['focal']-1.,-z['ball_ratio']-1e-5,0),cost(z))
def geometry_candidates(z,bases):
    rng=np.random.default_rng(899312+z['index'])
    n=40;indices=[0,10,20]
    p=np.zeros(19);base=evaluate(z,bases,p,n,indices);keep=[base];best=base
    scale=np.array([.07]+[.029]*12+[.090]*6)
    for stage,amp in enumerate([1.8,1.,.55,.27]):
        wins=[]
        for j in range(40):
            if j%3==0 and len(keep)>2:  ref=keep[rng.integers(0,len(keep))]['x']
            else:ref=best['x']
            x=np.array(ref)+amp*scale*rng.normal(size=19)
            if np.max(abs(x[13:]))>.55:continue
            try:v=evaluate(z,bases,x,n,indices)
            except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
            wins.append(v)
        if wins:
            wins+=keep
            gf=sorted(wins,key=rank)[:3];tf=sorted(wins,key=cost)[:3]
            pool={tuple(s['x']):s for s in [*gf,*tf]};keep=list(pool.values())
            best=keep[0] if rank(keep[0])[0]==0 else min(keep,key=cost)
        print('true section stage',z['index'],stage,'geometry/focal/macro/route/log',best['focal'],best['ball_ratio'],best['ratio'],best['route'],best['all_time_log'],flush=True)
    return base,keep
def correct_pieces():
    import ast,inspect,textwrap
    root=ast.parse(textwrap.dedent(inspect.getsource(F.whole_stage)))
    definition=next(node for node in root.body[0].body if isinstance(node,ast.FunctionDef) and node.name=='matpieces')
    module=ast.Module(body=[definition],type_ignores=[])
    env={'W':W,'np':np}
    exec(compile(ast.fix_missing_locations(module),'<pinned-material-chart>','exec'),env)
    return env['matpieces']

def signed_witness(X,Y,sign):
    from scipy.optimize import minimize
    n=len(X);active=np.unique(np.linspace(0,n-1,32,dtype=int));weights=np.ones(len(active))/len(active)
    def moments(xx,yy,w):
        w=np.maximum(0,w);w/=w.sum()
        a=w@xx;b=w@yy;u,s,vh=np.linalg.svd((xx-a).T@(w[:,None]*(yy-b)))
        d=sign*np.sign(np.linalg.det(u@vh));T=(u*np.array([1,1,d]))@vh;t=b-a@T
        sq=np.sum((xx@T+t-yy)**2,axis=1)
        return float(w@sq),sq,T,t
    for it in range(24):
        xx=X[active];yy=Y[active]
        def objective(w):
            v,sq,_,_=moments(xx,yy,w);return -v,-sq
        res=minimize(objective,weights,jac=True,method='SLSQP',bounds=[(0,1)]*len(active),constraints=[{'type':'eq','fun':lambda w:w.sum()-1,'jac':lambda w:np.ones_like(w)}],options={'ftol':1e-12,'maxiter':160})
        weights=np.maximum(res.x,0.);weights/=weights.sum()
        val,sq,T,t=moments(xx,yy,weights);allp=np.sum((X@T+t-Y)**2,axis=1)
        if allp.max()-val<3e-6:break
        top=np.argsort(-allp)[:30]
        new=np.setdiff1d(top,active)[:6]
        if not len(new):break
        if it+1==24:break
        keep=weights>2e-7
        active=np.r_[active[keep],new];weights=np.r_[weights[keep],np.full(len(new),1e-6)];weights/=weights.sum()
    return dict(sign=sign,lower=float(np.sqrt(val)),upper=float(np.sqrt(allp.max())),labels=active.tolist(),weights=weights.tolist(),T=T.tolist(),translation=t.tolist())

def complete(z,x,base,ids,order,save):
    W.P[:]=z['par'][:15]
    R=z['par'][9]*np.exp(x[0]);W.R=z['side']*R
    W.pieces=correct_pieces()
    us=np.arange(order)*TAU/order
    q_regular=np.arange(2*order)*TAU/(2*order)
    qu=np.unique(np.r_[np.arange(order)*TAU/order-np.pi,0.,np.geomspace(.000018,.62,32),-np.geomspace(.000018,.62,32),np.linspace(.00008,.00016,9),np.linspace(-.00016,-.00008,9)])
    U,Q=np.meshgrid(us,qu,indexing='ij');Uf,Qf=np.meshgrid(us,q_regular,indexing='ij')
    pts=[];norms=[];g=[];K=[];D=[];area=[];low=[];active=[];legs=[]
    for ind in ids:
        t=ind/(len(base)-1);v=base[ind][-1]
        m=W.raw(v,2048);uu=np.arange(len(m['C']))*TAU/len(m['C'])
        X=m['C'];normal=z['side']*m['N'](uu)
        S=np.column_stack([-m['om']*X[:,1],m['om']*X[:,0],np.full(len(X),v)])
        b=(X,normal,S,v)
        sp=chart(b,R,z['side'])
        raw=sp(Uf)
        circ=raw[...,:3]+R*((np.cos(Qf)-1)[...,None]*raw[...,3:6]+np.sin(Qf)[...,None]*raw[...,6:9])
        new=physical(z,x,b,t,Uf,Qf,True,sp)
        delta=new-circ
        a=periodic(surface_jets(delta),axis=1)(qu%TAU)
        a[:,abs(qu)<CUT]=0
        w=W.field(m,U,Q)+a
        gram,nn,k,den=local(w);Dpt=w[...,0,:];pos=Dpt.reshape(-1,3)
        pts.append(Dpt);norms.append(nn);g.append(gram);K.append(float(k.max()));low.append(float(den.min()))
        pp=np.unravel_index(k.argmax(),k.shape);active.append([float(us[pp[0]]),float(qu[pp[1]])])
        extended=np.c_[den,den[:,:1]]
        area.append(float(np.trapezoid(extended,x=np.r_[qu,qu[0]+TAU],axis=1).mean()*TAU))
        hull=ConvexHull(pos);D.append(float(pdist(pos[hull.vertices]).max()))
        for qroot in (7*PI/8,9*PI/8):
            jj=int(np.argmin(abs(np.angle(np.exp(1j*(qu-qroot))))))
            speed=norm(w[:,jj,1]);step=TAU/order
            legs.append([ind,qroot,step*float(np.trapezoid(speed[order*192//256:order*232//256+1]))])
        if save:
            np.savez_compressed(save/f'complete-section-{z["index"]}-order-{order}-phase-{ind}.npz',u=us,q=qu,W=w.astype(np.float32),actual_shape_parameters=x,v=v)
    radius=D[0]/10
    balls=[]
    for xw,nn in zip(pts,norms):
        X=xw.reshape(-1,3);N=nn.reshape(-1,3);p=X+radius*N;q=X-radius*N
        tree=cKDTree(X);balls.append([float(tree.query(p)[0].min()-radius),float(tree.query(q)[0].min()-radius),float(cKDTree(p).query(q)[0].min()-2*radius)])
    log=float(max(log_metric(a,b).max() for i,a in enumerate(g) for b in g[:i]))
    hmask=abs(qu)<.000078
    hlog=float(max(log_metric(a[:,hmask],b[:,hmask]).max() for i,a in enumerate(g) for b in g[:i]))
    ui=np.arange(0,order,max(1,order//64));qi=np.unique([int(np.argmin(abs(np.angle(np.exp(1j*(qu-yy)))))) for yy in np.arange(24)*TAU/24])
    X=pts[0][np.ix_(ui,qi)].reshape(-1,3);Y=pts[-1][np.ix_(ui,qi)].reshape(-1,3)
    a=signed_witness(X,Y,1);b=signed_witness(X,Y,-1)
    macro=max(float(np.max(abs(pdist(X)-pdist(Y)))/2),min(a['lower'],b['lower']))
    return dict(index=z['index'],order=order,parameters=x.tolist(),K=K,active_k=active,areas=area,area_ratio=max(area)/min(area),D=D,all_log=log,hard_log=hlog,min_J=low,ball=balls,signed_O3=[a,b],u_marks=us[ui].tolist(),q_marks=qu[qi].tolist(),delta_lower=macro/D[0],delta_upper=min(a['upper'],b['upper'])/D[0],diameter_change=abs(D[-1]-D[0])/(2*D[0]),route_legs=legs)
def main():
    previous=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    rows={s['index']:s for s in json.loads((previous/'actual-geometry-and-movement.json').read_text())['held']}
    allworld=[]
    for i in (2,3):
        z=rows[i];bases=shape_setup(z,previous)
        xbase,pool=geometry_candidates(z,bases)
        best=[]
        for v in pool:
            try:
                w=evaluate(z,bases,np.asarray(v['x']),80,[0,3,7,10,13,17,20],True);best.append(w)
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as err:
                print('held rejection',str(err))
        best=sorted(best,key=lambda s:(rank(s)[0],cost(s)))
        print('held-section',i,json.dumps([dict(focal=s['focal'],ball=s['ball_ratio'],macro=s['ratio'],route=s['route'],all_log=s['all_time_log']) for s in best]),flush=True)
        if not best:continue
        chosen=best[0];X=np.array(chosen['x']);summ=[]
        for order in (96,192):
            try:
                full=complete(z,X,bases,[0,3,7,10,13,17,20],order,out if order==192 else None)
                print('complete-new-physical-section',i,order,json.dumps({k:full[k] for k in ['K','active_k','area_ratio','D','all_log','hard_log','min_J','ball','delta_lower','delta_upper','diameter_change']}),flush=True)
                summ.append(full)
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as err:
                print('complete rejection',i,order,str(err),flush=True)
        allworld.append(dict(index=i,reference=xbase,work=pool,held=best,complete=summ))
        (out/'all-new-complete-moving-section-cases.json').write_text(json.dumps(allworld,indent=1))
if __name__=='__main__':main()
