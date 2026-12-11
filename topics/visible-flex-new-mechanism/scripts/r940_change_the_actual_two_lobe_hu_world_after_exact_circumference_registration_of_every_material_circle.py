"""A complete arclength circle chart and its nonlocal physical derivatives on an attained cap."""
import json,math,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

def primitive(f):
    n=len(f);m=np.fft.fftfreq(n,1/n)
    d=np.zeros(n,dtype=complex);d[1:]=1/(1j*m[1:])
    scale=(-1,)+(1,)*(f.ndim-1)
    osc=np.fft.ifft(np.fft.fft(f,axis=0)*d.reshape(scale),axis=0).real
    u=np.arange(n)*2*np.pi/n
    return osc-osc[0]+u.reshape(scale)*f.mean(axis=0)

def one_ring(F,rad,r,n,c,jac=False):
    u=np.arange(n)*2*np.pi/n
    field=F.Fields(rad,[r],u,15,6)
    data=field.world(c,jac)
    Z,B=data if jac else (data,None)
    X,R,T,RR,RT,TT=Z;s=np.linalg.norm(T,axis=1);ell=s.mean()
    sr=(T*RT).sum(1)/s;er=sr.mean();h=(R*T).sum(1)/s
    arc=primitive(s);ar=primitive(sr)
    W=h+er*arc/ell-ar;S=(R*R).sum(1)-h*h
    if np.min(s)<=0 or np.min(S)<=0:raise ArithmeticError('invalid material immersion')
    P=S+W*W;A=(s*P).mean()/ell
    G=np.ones((n,2,2));G[:,0,0]=P/A;G[:,1,0]=G[:,0,1]=W/np.sqrt(A)
    lam,V=np.linalg.eigh(G)
    N=np.cross(R,T);N/=np.linalg.norm(N,axis=1)[:,None]
    I=np.array([R,T]).transpose(1,0,2);inv=np.linalg.inv(np.linalg.cholesky(I@I.swapaxes(1,2)))
    II=np.einsum('nki,ni->nk',np.array([RR,RT,TT]).transpose(1,0,2),N)[:,[0,1,1,2]].reshape(n,2,2)
    focal=.29*abs(np.linalg.eigvalsh(inv@II@inv.swapaxes(1,2))).max()
    row=dict(error=float(abs(lam-1).max()),focal=float(focal),projection=float(N[:,2].min()),
             radial_target=[A,ell**2],shear=float(abs(W).max()),schur=[float(S.min()),float(S.max())],
             top_height=float(.315-X[:,2].min()),bottom_height=float(.315-X[:,2].max()),
             maximum_projected_radius=float(np.linalg.norm(X[:,:2],axis=1).max()))
    row["squared_error"]=float(np.mean((G[:,0,0]-1)**2+2*G[:,0,1]**2))
    if not jac:return row
    def dot(x,b):return np.einsum('ni,nij->nj',x,b)
    ds=dot(T,B[2])/s[:,None];dell=ds.mean(0)
    dsr=(dot(RT,B[2])+dot(T,B[4])-sr[:,None]*ds)/s[:,None]
    dh=(dot(T,B[1])+dot(R,B[2])-h[:,None]*ds)/s[:,None]
    dW=dh+(arc/ell)[:,None]*dsr.mean(0)+(er/ell)*primitive(ds)-(er*arc/ell**2)[:,None]*dell-primitive(dsr)
    dS=2*(dot(R,B[1])-h[:,None]*dh);dP=dS+2*W[:,None]*dW
    dA=(ds*P[:,None]+s[:,None]*dP).mean(0)/ell-A*dell/ell
    da=dP/A-G[:,0,0,None]*dA/A
    db=dW/np.sqrt(A)-G[:,0,1,None]*dA/(2*A)
    row["squared_error_gradient"]=2*np.mean((G[:,0,0,None]-1)*da+2*G[:,0,1,None]*db,axis=0)
    loads=[]
    for i,sign in ((0,-1),(1,1)):
        price=sign*(lam[:,i]-1);idx=np.argsort(-price)[:6]
        v=V[idx,:,i];vx,vy=v[:,0,None],v[:,1,None]
        grad=sign*(vx*vx*da[idx]+2*vx*vy*db[idx])
        loads.extend(zip(price[idx],grad))
    return row,loads

def main(inputs):
    finite,p,primitive_src,lobe,driver,art,parent,out=inputs
    import importlib.util
    def get(path,name):
        spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod);return mod
    F,P,C,B,D=[get(v,n) for v,n in zip((finite,p,primitive_src,lobe,driver),('f','p','pr','l','dr'))]
    rad=D.reference(F,P,C,B,art)
    data=next(parent.rglob('attained-shared-mean-hu-worlds.json'))
    records=json.loads(data.read_text());last=records[-1]
    c=np.load(data.parent/last['file'])['coefficient'].copy()
    if np.linalg.norm(c)<1e-12:raise ValueError('no new nonzero physical input')
    out.mkdir(exist_ok=True,parents=True)
    base=np.unique(np.r_[.002,.019,.04,.047,rad.breaks,np.linspace(rad.a,rad.b,48),
           rad.g[0][0]+.00037,rad.g[1][0]-.00049,1.052,1.059])
    fine=np.unique(np.r_[.003,.014,.037,.04,rad.breaks,np.linspace(rad.a,rad.b,79),
           rad.g[0][0]+.00051,rad.g[1][0]-.00036,1.054,1.0595])
    def check(c,radii,n):
        rows=[one_ring(F,rad,float(r),n,c) for r in radii]
        return dict(error=max(v['error'] for v in rows),focal=max(v['focal'] for v in rows),
            projection=min(v['projection'] for v in rows),minimum_upper_height=min(v['bottom_height'] for v in rows),
            maximum_upper_height=max(v['top_height'] for v in rows),max_planar_radius=max(v['maximum_projected_radius'] for v in rows),
            worst_radius=float(radii[np.argmax([v['error'] for v in rows])]))
    coarse=check(c,base,65);best=check(c,fine,103)
    op=[]
    def save():
        np.savez_compressed(out/('complete-arclength-cap-%02d.npz'%len(op)),coefficient=c)
        (out/'complete-arclength-cap-movie.json').write_text(json.dumps(dict(actual_source=last,accepted=op,independent=best),indent=2))
    save();print('ATTAINED ARCLENGTH CHART ON TWO-LOBE WORLD',coarse,best,flush=True)
    # A separate physical directional test includes both angular primitives and the moving mean.
    rr=float(base[len(base)//2]);u=np.arange(len(c))+1.;d=np.sin(u*1.31);d[-3:]=0;d/=np.linalg.norm(d)
    smooth,_=one_ring(F,rad,rr,65,c,True)
    grad=smooth['squared_error_gradient'];errors=[]
    for h in (1e-5,2e-6,4e-7):
        fd=(one_ring(F,rad,rr,65,c+h*d)['squared_error']-one_ring(F,rad,rr,65,c-h*d)['squared_error'])/(2*h)
        errors.append(abs(grad@d-fd)/(1+abs(fd)))
    print('ACTUAL ARCLENGTH ENERGY DIRECTION',rr,float(grad@d),errors,flush=True)
    if min(errors)>2e-6:raise ArithmeticError('full clock derivative failed')
    # Hold the entire tilted inner plate and the exterior fixed in each new physical proposal.
    for step in range(5):
        rows=[]
        for r in np.unique(np.r_[base,best['worst_radius']]):
            _,grad=one_ring(F,rad,float(r),65,c,True);rows.extend(grad)
        A=np.array([np.r_[v,-1.] for _,v in rows]);b=-np.array([x for x,_ in rows])
        accepted=False
        for trust in (.004,.001):
            bounds=[(-trust,trust)]*(len(c)-3)+[(0,0)]*3+[(0,None)]
            res=linprog(np.r_[np.zeros(len(c)),1.],A_ub=A,b_ub=b,bounds=bounds,method='highs')
            if not res.success:continue
            for k in range(7):
                gain=2.**-k;trial=c+gain*res.x[:-1]
                coarse=check(trial,base,65)
                if coarse['error']>=best['error'] or coarse['focal']>max(1.,best['focal'])+.0001 or coarse['projection']<=.03:continue
                val=check(trial,fine,103)
                if (val['error']>=best['error']-1e-8 or val['focal']>max(1.,best['focal'])+.0001 or
                    val['projection']<=.03 or val['minimum_upper_height']<.29 or
                    val['max_planar_radius']>1.0600000001):continue
                c=trial;best=val;op.append(dict(step=step,gain=gain,trust=trust,independent=val));save()
                print('NEW COMPLETE PHYSICAL ARCLENGTH CAP',len(op),val,flush=True);accepted=True;break
            if accepted:break
        if not accepted:break

if __name__=='__main__':main(list(map(Path,sys.argv[1:])))
