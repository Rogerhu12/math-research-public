"""Register and change complete spatial bridges on the new horizontal cuts, keeping the true initial induced tensor."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
import r939_join_the_full_wide_shoulder_and_widening_spindles_through_ordered_horizontal_sections_with_both_material_ports as surface
import r939_fit_the_direct_joins_of_five_widening_spindles_to_the_true_initial_metric_inside_the_slab_that_certifies_the_image_change as old
g=surface.g

def gram(W):
    V=np.moveaxis(W[1:3],0,-2)
    return V@V.swapaxes(-1,-2)

def relative(G,W):
    C=np.linalg.inv(np.linalg.cholesky(G));ev=np.linalg.eigvalsh(C@gram(W)@C.swapaxes(-1,-2))
    return [float(ev.min()),float(ev.max())]

def cutoff(x,a,b):
    t=(x-a)/(b-a);p=(4*t*(1-t)).power(3)
    p.a[:,(t.a[0]<=0)|(t.a[0]>=1)]=0.
    return p

def labels(x,u,c):
    x=g.Jet(x,1.,0.);u=g.Jet(u,0.,1.)
    y=x+c[3]*cutoff(x,.018,.982)*(2*u).cos()
    a=u+cutoff(y,.018,.982)*(c[0]+c[1]*(2*u).sin()+c[2]*(2*u).cos())
    return y,a

def compose(W,x,u):
    out=[]
    for e in range(3):
        f=surface.pull(*[W[k,:,e] for k in (0,1,2,3,4,5)],x,u)
        out.append(f.a)
    return np.stack(out,axis=-1)

def fit_angles(G,W,x,u):
    ref=np.linalg.inv(np.linalg.cholesky(G));I=gram(W);H=ref@I@ref.swapaxes(-1,-2)
    scale=np.linalg.norm(H,axis=(-1,-2)).clip(.5)
    z=(H-np.eye(2))/scale[:,None,None];columns=[]
    for i in range(4):
        eps=1e-6;c=np.zeros(4);c[i]=eps
        a,b=labels(x,u,c);da=(a.a-g.Jet(x,1.,0.).a)/eps;db=(b.a-g.Jet(u,0.,1.).a)/eps
        dt=da[0,:,None]*W[3]+db[0,:,None]*W[4]+da[1,:,None]*W[1]+db[1,:,None]*W[2]
        du=da[0,:,None]*W[4]+db[0,:,None]*W[5]+da[2,:,None]*W[1]+db[2,:,None]*W[2]
        B=np.stack((dt,du),axis=1)@W[1:3].transpose(1,2,0);B+=B.swapaxes(-1,-2).copy()
        col=ref@B@ref.swapaxes(-1,-2)/scale[:,None,None]
        columns.append(col.ravel())
    A=np.stack(columns,axis=1)
    c=np.linalg.solve(A.T@A+.003*len(x)*np.eye(4),-A.T@z.ravel())
    c[:3]*=min(1.,.45/max(abs(c[0]),1e-12),.39/max(np.linalg.norm(c[1:3]),1e-12))
    c[3]=np.clip(c[3],-.046,.046)
    return c

def shape_columns(body,W):
    X,Y,Z=[g.Jet.array(W[...,i]) for i in range(3)]
    R=(X*X+Y*Y).power(.5);p=surface.bearing(W,np.arctan2(W[0,:,1],W[0,:,0]));co=p.cos();si=p.sin()
    # All target sections lie in the same horizontal disk at z. The narrower semiaxis
    # lies in the y-slab for every initial point. Convex weights are bounded by one.
    radius=1.4985+.16*surface.previous.parent.smooth(body.t)
    h=(radius**2-Z*Z).power(.5)
    y_limit=.738+.22*surface.previous.parent.smooth(body.t)
    q=(Z-body.lo)/(body.hi-body.lo)
    gate=cutoff(Z,body.lo+.024,body.hi-.017)
    cols=[]
    for fa,fb in ((.99,.997),(.66,.66)):
        a=fa*h
        # h>=1.13 in the active zone; use an additional smooth radial cap on y
        # valid at every stored height, including the true polar boundary.
        b=fb*y_limit*h/(h*h+y_limit*y_limit).power(.5)
        target=(co*co/(a*a)+si*si/(b*b)).power(-.5)
        delta=gate*(target-R)
        for rad in (1-q,q):
            for aa in (co*co,si*si):
                v=delta*rad*aa
                cols.append(np.stack(((v*co).a,(v*si).a,np.zeros_like(v.a)),axis=-1))
    return np.stack(cols,axis=-1)

def cloud(wide,body,data):
    sel=(data['t']<=.148)
    j=data['jets'][sel][::2,:,::max(1,len(data['u'])//124)].transpose(1,0,2,3).reshape(6,-1,3)
    ns=np.cross(j[2],j[1]);ns/=np.linalg.norm(ns,axis=1)[:,None]
    n=120;b=2*np.pi*np.arange(n)/n
    gamma=body.q/body.h+.008
    e,u=np.meshgrid(np.linspace(gamma/36,gamma,36),b,indexing='ij')
    z=body.H-body.S*body.h*(1-np.cos(e.ravel()));W=body.sp.raw(z,u.ravel())
    nc=np.cross(W[2],W[1]);nc/=np.linalg.norm(nc,axis=1)[:,None]
    # Use actual shoulder material rows through ring 23 plus upper hard disk;
    # the supplementary shoulder slice is kept only when it is below the fixed cut.
    ids=j[0,:,2]<=body.lo
    return np.vstack((j[0,ids],W[0],[[0.,0.,body.H]])),np.vstack((ns[ids],nc,[[0.,0.,1.]]))

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['horizontal_widening']
    args.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='reading positive horizontal sections',base=[],layouts=[])
    def write():doc.update(elapsed_ns=time.perf_counter_ns()-start);(args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**kw):
        f=args.out/name;np.savez_compressed(f,**kw);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    try:
        p=cfg['native']['samples'];f=args.input/'native'/p['name'];raw=f.read_bytes()
        assert len(raw)==p['bytes'] and hashlib.sha256(raw).hexdigest()==p['sha256']
        with np.load(f,allow_pickle=False) as q:data=dict(q)
        wide=surface.Wide(data,cfg['shifted']['ring']);times=cfg['velocity_motion']['times'];L=1.68
        bodies=[surface.Body(wide,t,L) for t in times];hard=[cloud(wide,b,data) for b in bodies]
        def grid(a,b,shift):
            x,u=np.meshgrid(np.linspace(0.,1.,a),2*np.pi*(np.arange(b)+shift)/b,indexing='ij')
            return x.ravel(),u.ravel(),x.shape
        x,u,sh=grid(*o['work'],.13);A=[];angles=[];G=None;small=[(v[0][::9],v[1][::9]) for v in hard]
        def top(v,n=8):
            y=np.ravel(v);return np.sort(np.partition(y,-n)[-n:])
        prior=cfg.get('horizontal_return',{})
        for i,b in enumerate(bodies):
            if i<len(prior.get('base',[])):
                row=prior['base'][i];spec=prior['w'+str(i)]
                f=args.input/'horizontal_return'/spec['name'];raw=f.read_bytes()
                assert len(raw)==spec['bytes'] and hashlib.sha256(raw).hexdigest()==spec['sha256']
                with np.load(f,allow_pickle=False) as paid:
                    assert np.array_equal(paid['x'],x) and np.array_equal(paid['u'],u)
                    W=paid['W']
                A.append((W,shape_columns(b,W)));angles.append(np.array(row['label']))
                if G is None:G=gram(W)
                doc['base'].append(dict(row,restored_from=prior['run']));write();continue
            W,info=b.field(x,u)
            if G is None:G=gram(W)
            c=np.zeros(4) if i==0 else fit_angles(G,W,x,u);best=None
            for rate in ([0.] if i==0 else [0.,.55,1.]):
                if rate:
                    v,a=labels(x,u,rate*c);P,report=b.field(v.a[0],a.a[0]);V=compose(P,v,a)
                else:V=W;report=info
                pair=relative(G,V)
                score=max(abs(np.log(np.maximum(1e-12,pair))))
                if best is None or score<best[0]:best=(score,rate,V,report,pair)
            _,rate,W,info,pair=best;angles.append(rate*c);C=shape_columns(b,W);A.append((W,C))
            doc['base'].append(dict(time=float(times[i]),label=angles[-1].tolist(),label_bounds=[1-12*abs(angles[-1][3])/.964,1-2*np.linalg.norm(angles[-1][1:3])],
                                     relative=pair,chart=info,baseline=save(f'horizontal-work-{i}.npz',W=W,x=x,u=u)))
            write()
        def exert(W,C,c):return W+np.einsum('tnid,d->tni',C,c)
        def residual(c):
            out=[];G=None
            for i,(W,C) in enumerate(A):
                Y=exert(W,C,c[8*i:8*i+8])
                if G is None:G=gram(Y)
                else:
                    P=np.linalg.inv(np.linalg.cholesky(G));v=np.linalg.eigvalsh(P@gram(Y)@P.swapaxes(-1,-2))
                    log=abs(np.log(np.maximum(v,1e-14)))/2
                    out.extend(top(log,12));out.append(np.sqrt(np.mean(log**2)))
                k=old.pose.previous.geom.geometry(Y)[3]
                out.extend(.72*top(np.maximum(.2997*abs(k)-1,0.)))
                q=old.prev.small_balls(Y.reshape((6,)+sh+(3,)),small[i],.2997)
                out.extend(1.4*np.array([max(q[:6]),max(q[6:])])/.2997)
            return np.r_[out,.04*c]
        c0=np.full(8*len(times),.08);first=residual(c0)
        fit=least_squares(residual,c0,bounds=(0.,.499),max_nfev=o['steps'],diff_step=1e-5,ftol=1e-4,xtol=1e-5)
        c=fit.x;doc.update(controls=c.reshape(-1,8).tolist(),evaluations=fit.nfev,initial_cost=float(first@first/2),final_cost=fit.cost);write()
        for l,dims in enumerate(o['layouts']):
            xx,uu,sz=grid(*dims,.31+.14*l);rows=[];G=None
            for i,b in enumerate(bodies):
                v,a=labels(xx,uu,angles[i]);P,info=b.field(v.a[0],a.a[0]);W=compose(P,v,a)
                Y=exert(W,shape_columns(b,W),c[8*i:8*i+8]).reshape((6,)+sz+(3,))
                if G is None:G=gram(Y)
                q=old.earlier.energy.metrics(Y,hard[i],.2997);q['relative']=relative(G,Y)
                q['slab']=float(max(abs(Y[0,:,:,1]).max(),abs(hard[i][0][:,1]).max()))
                q['field']=save(f'horizontal-widening-{i}-{l}.npz',W=Y,x=xx.reshape(sz),u=uu.reshape(sz))
                q['chart']=info
                Z=b.wide.raw(np.full(sz[1],b.wide.ta),uu[:sz[1]]+b.beta)
                U=b.cap.upper(np.full(sz[1],L),uu[:sz[1]],L);scale=np.array([1,L,1,L*L,L,1])[:,None,None]
                q['hard_six']=[abs(Y[:,0]-Z*scale).max(axis=(1,2)).tolist(),abs(Y[:,-1]-U*scale).max(axis=(1,2)).tolist()]
                rows.append(q)
                if i==0:doc['layouts'].append(dict(dims=dims,reference=save(f'horizontal-induced-{l}.npz',G=G),field=rows))
                write()
        doc.update(status='complete',scope='Five genuinely different widening disks, positive planar sections and physical bearing charts. The finite negative shoulder representation interpolates the native endpoint six jets. Finite curvature, eigenvalues and ball tests on two layouts are separate from the continuous hard-cap bounds.');write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
