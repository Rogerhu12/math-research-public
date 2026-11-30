"""Solve the two angular-average radius and axial speed relations on the true physical field."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.linalg import lstsq
def mod(n):
 sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
N=mod('3f95_short_waist_direct_metric_newton');J2=mod('3f95_short_waist_exact_numeric_jets')
def mean_rows(g,c,ref):
    nu=len(g.u);I0=g.init;er=np.stack([np.cos(g.u),np.sin(g.u),0*g.u],axis=1)
    def data(y):
        p,v,u,h,b,d=[(a+q@y).reshape(-1,nu,3) for a,q in zip(I0,g.B)]
        mean=lambda x:x.mean(axis=1);dot=lambda x,z:np.einsum('...j,...j->...',x,z)
        return mean(dot(p,er)),mean(p[:,:,2]),mean(dot(v,er)),mean(v[:,:,2]),mean(dot(v,v)),mean(dot(u,u)),2*mean(dot(u,b))
    r,z,rt,zt,e,h,ht=data(c);rr,zz,rrt,zzt,eg,hg,hgt=data(ref)
    want=np.sqrt(r*r+hg-h)
    wantt=(r*rt+(hgt-ht)/2)/want
    sq=eg-e+rt*rt+zt*zt-wantt*wantt
    speed=np.sign(zt)*np.sqrt(np.maximum(sq,0.))
    R=np.concatenate([r.toarray() for r,u in g.B[0].factors]);Rs=np.concatenate([r.toarray() for r,u in g.B[1].factors])
    return dict(r=r,z=z,rt=rt,zt=zt,e=e,h=h,eg=eg,hg=hg,rstar=want,zspeed2=sq,rstar_t=wantt,zstar_t=speed,R=R,Rs=Rs)
def main():
    p=argparse.ArgumentParser();p.add_argument('warm',type=Path);p.add_argument('reference',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--steps',type=int,default=5);o=p.parse_args();f=np.load(o.warm);sp=int(f['spans']);degree=len(f['ks'])
    m=N.A.O.Outer();S=N.Eq.space(N.A,m,sp,f['ks'],int(f['equator_multiplicity']) if 'equator_multiplicity' in f else 1)
    c=N.Eq.load(o.warm,S);ref=N.Eq.load(o.reference,S)
    grids=[J2.replace(N.A.Grid(S,sp*2+d,4*degree+2+a,b)) for d,a,b in [(0,0,.318),(7,14,.715),(13,30,.008),(5,20,0.)]]
    for g in grids:N.D.install(g,ref)
    def see(x):return [g.evaluate(x) for g in grids]
    o.out.mkdir(exist_ok=True,parents=True);history=[];before=see(c)
    for it in range(o.steps):
        old=see(c);g=grids[0];v=mean_rows(g,c,ref);r,rt,zt,E,G=(v[k] for k in ('r','rt','zt','eg','hg'));oldE=v['e'];oldG=v['h']
        e=np.sqrt(E);gg=np.sqrt(G);R,Rs=v['R'],v['Rs'];z0=np.zeros_like(R);B=[]
        nr=S.nr
        high=np.maximum(abs(oldE/E-1),abs(oldG/G-1));w=np.sqrt(1+6*(high/(np.max(high)+1e-16))**2)
        blocks=[];rhs=[]
        for coef,target,scale in [(np.hstack([R,z0]),v['rstar']-r,1/gg),(np.hstack([Rs,z0]),v['rstar_t']-rt,1/e),
                                  (np.hstack([z0,Rs]),v['zstar_t']-zt,1/e)]:
            blocks.append((w*scale)[:,None]*coef);rhs.append(w*scale*target)
        for lam in (.1,1.,5.):
            a=blocks[:];b=rhs[:];a[0]=lam*a[0];b[0]=lam*b[0]
            B.append(lstsq(np.vstack(a),np.concatenate(b),cond=1e-10)[0])
        lin1=2*np.hstack([rt[:,None]*Rs,zt[:,None]*Rs])/E[:,None];lin2=2*np.hstack([r[:,None]*R,z0])/G[:,None]
        for wg in (.5,1.,4.):
            B.append(lstsq(np.vstack([w[:,None]*lin1,wg*w[:,None]*lin2]),np.r_[w*(E-oldE)/E,wg*w*(G-oldG)/G],cond=1e-9)[0])
        diagnostics=dict(mean_relative=float(np.max(high)),exact_radial_speed_negative_min=float(np.min(v['zspeed2'])),negative_count=int(np.sum(v['zspeed2']<0)),integrated_axial_mismatch=float(sum((v['zstar_t'][i:i+len(t)]-zt[i:i+len(t)]).mean()*((g.S.core/g.S.m.flat) if j in (1,4) else 1.) for i,(j,t) in zip(np.cumsum([0]+[len(q) for _,q in g.block[:-1]]),g.block))))
        best=None
        for k,sol in enumerate(B):
            dr,dz=np.split(sol,2);dx=np.zeros((S.nr,S.nu,3));dx[:,0,2]=dz;dx[:,1,0]=dr;dx[:,degree+1,1]=dr
            for a in (1.,.7,.4,.2,.1,.05,.02,.01,-.1):
                y=c+a*dx.reshape(-1,3);rows=see(y)
                if max(z['K'] for z in rows)>2.699 or not all(z['peak']<r0['peak'] for z,r0 in zip(rows,old)):continue
                q=max(z['peak'] for z in rows)
                if best is None or q<best[0]:
                    images=grids[1].compare(y)
                    if images['held_sample']>.19 and images['D_sample']<3.698:best=(q,y,k,a,rows)
        if best is None:print('actual mean trial rejected',diagnostics,flush=True);break
        q,c,k,a,rows=best;history.append(dict(rows=rows,mode=k,scale=a,diagnostics=diagnostics));print('actual mean trial',it+1,q,k,a,diagnostics,flush=True)
    np.savez(o.out/'field.npz',c=c,spans=sp,ks=S.ks,eps=m.eps,roots=m.bs,equator_multiplicity=S.equator_mult)
    sha=lambda x:hashlib.sha256(x.tobytes()).hexdigest()
    data=dict(field=sha(c),parent=sha(np.load(o.warm)['c']),reference=sha(np.load(o.reference)['c']),accepted=len(history),start=before,final=see(c),history=history)
    (o.out/'actual.json').write_text(json.dumps(data,default=float));print('final',json.dumps({k:v for k,v in data.items() if k!='history'},default=float))
if __name__=='__main__':main()
