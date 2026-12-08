"""Continue a returned material atlas and its four-step physical torus against one fixed H."""
import json
import time
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
import r940_release_a_full_periodic_material_control_net_while_preserving_both_witnesses_and_every_image_of_the_four_step_curvature_coupled_torus as maps
import r940_measure_a_common_torus_levi_civita_connection_in_two_world_jets_and_price_its_full_metric_holonomy as connection
joined=maps.joined
film,phys=joined.film,joined.phys
NW=film.NW


def net2(p,marks):
    bas=[];db=[];dd=[]
    for i,n in enumerate(maps.BINS):
        y=p[:,i]*n;k=np.floor(y).astype(int)[:,None]+np.arange(-2,4)
        ix=np.broadcast_to(np.arange(len(p))[:,None],k.shape)
        tab=[]
        for d in range(3):
            v=np.nan_to_num(maps.SPLINE(y[:,None]-k+3,nu=d),nan=0.)*n**d
            f=np.zeros((len(p),n));np.add.at(f,(ix,k%n),v);tab.append(f)
        bas.append(tab[0]);db.append(tab[1]);dd.append(tab[2])
    def mul(x,y):return (x[:,:,None]*y[:,None,:]).reshape(len(p),-1)
    f=mul(*bas);df=np.stack([mul(db[0],bas[1]),mul(bas[0],db[1])],axis=1)
    h=np.stack([mul(dd[0],bas[1]),mul(*db),mul(bas[0],dd[1])],axis=1)
    gate=np.ones(len(p));dg=np.zeros((len(p),2));dh=np.zeros((len(p),3))
    ab=[(0,0),(0,1),(1,1)];al=maps.ALPHA
    for mark in marks:
        x=2*np.pi*(p-mark);v=2*np.sum(np.sin(x/2)**2,axis=1);v1=2*np.pi*np.sin(x)
        ex=np.exp(-al*v);g=-np.expm1(-al*v);g1=al*ex[:,None]*v1
        g2=np.stack([al*ex*((4*np.pi**2*np.cos(x[:,a]) if a==b else 0.)-al*v1[:,a]*v1[:,b]) for a,b in ab],axis=1)
        dh=g[:,None]*dh+gate[:,None]*g2+np.stack([dg[:,a]*g1[:,b]+dg[:,b]*g1[:,a] for a,b in ab],axis=1)
        dg=g[:,None]*dg+gate[:,None]*g1;gate*=g
    f2=gate[:,None,None]*h+dh[:,:,None]*f[:,None]+np.stack([dg[:,a,None]*df[:,b]+dg[:,b,None]*df[:,a] for a,b in ab],axis=1)
    return gate[:,None]*f,gate[:,None,None]*df+dg[:,:,None]*f[:,None],f2


class World:
    def __init__(self):
        self.m=maps.Movie()
        file=next(Path('full-net').rglob('actual-marked-full-net-material-coefficients.npz'))
        data=np.load(file);self.C=data['controls']
        self.initial=self.m.base.copy()
    def cache(self,p):
        xs=[joined.full_reference(self.m.at(j/8),self.initial[j],p,False)[0] for j in range(9)]
        w=np.einsum('prk,kt->tpr',joined.basis(p),self.m.weights,optimize=True)
        H,K,g,m,unused=joined.curve.mixture(np.stack(xs),w)
        return connection.target_cache(m),net2(p,self.m.anchors)
    def field(self,t,p,c,cache,der=False):
        st=self.m.at(t);f,g,h=cache
        i=min(15,int(16*t));a=16*t-i;C=(1-a)*self.C[i]+a*self.C[i+1]
        q=p+f@C;J=np.eye(2)+g@C;v=(h@C)[:,[0,1,1,2]].reshape(-1,2,2,2)
        X,V=joined.full_reference(st,st.b@c,q,der)
        def pull(z):
            T=z[...,1:3,:];D=z[...,[3,4,4,5],:].reshape(*z.shape[:-2],2,2,3)
            H=np.einsum('pab,pdc,...pbci->...padi',J,J,D,optimize=True)+np.einsum('pabj,...pji->...pabi',v,T,optimize=True)
            return np.concatenate([z[...,:1,:],J@T,H[...,[0,0,1],[0,1,1],:]],axis=-2)
        return pull(X),(pull(V) if der else None)
    def collect(self,ts,p,C,cache,der=False):
        (H,B,gamma),net=cache;gs=[];es=[];espeed=[];D=[]
        for t in ts:
            x,v=self.field(t,p,C,net,der)
            g,e=connection.residual(x,B,gamma);gs.append(g);es.append(e);espeed.append(connection.invariant_speed(g,e))
            if der:D.append(connection.physical_linearization(x,v,B,gamma))
        G=np.stack(gs);E=np.stack(es);ls,frames=np.linalg.eigh(G);logs=np.log(ls)
        k=np.unravel_index(abs(logs).argmax(),logs.shape)
        summary=dict(log=float(abs(logs).max()),relative=float(abs(ls-1).max()),rms=float(np.sqrt(np.mean(logs**2))),
            connection_rms=float(np.sqrt(np.mean(E**2))),connection_speed_max=float(np.max(espeed)),
            worst=[float(ts[k[0]]),*p[k[1]].tolist(),int(k[2])])
        return summary,(G,E,ls,frames,D)


def step(m,C,ts,p,ca,di,packet):
    G,E,ls,Q,D=packet;nall=9*NW;rows=[];rhs=[];active=[]
    gram=np.eye(nall)*.36;linear=np.zeros(nall)
    for t,(gprime,eprime),ee,vs,frames in zip(ts,D,E,ls,Q):
        b=film.tbase(t);ll=np.log(vs)
        for k in range(2):
            for i in np.argsort(abs(ll[:,k]))[-min(96,len(p)):]:
                z=frames[i,:,k];v=np.einsum('i,aij,j->a',z,gprime[:,i],z,optimize=True)/vs[i,k]
                sign=np.sign(ll[i,k]);rows.append(np.r_[sign*np.outer(b,v).ravel(),-1.]);rhs.append(-abs(ll[i,k]))
        # The measured covariant connection tensor is defined in H-orthonormal material frames.
        # Maintain non-saturating physical pressure on Gram and its true derivative together.
        n=len(p)
        de=eprime.reshape(NW,-1);dg=gprime.reshape(NW,-1)
        lam=.055/(n*len(ts));mu=.25/(n*len(ts))
        matrix=lam*(de@de.T)+mu*(dg@dg.T)
        load=lam*(de@ee.ravel())+mu*(dg@(G[len(active)]-np.eye(2)).ravel())
        gram+=np.kron(np.outer(b,b),matrix);linear+=np.outer(b,load).ravel();active.append(float(t))
    base_states=[m.m.at(j/8) for j in range(9)]
    J,h=film.contact_jac(base_states,C)
    J=J.reshape(len(J),9,-1)[:,:,:NW].reshape(-1,nall)
    R=np.asarray(rows);A=sparse.vstack([sparse.csr_matrix(R),sparse.csr_matrix(np.c_[J,np.zeros(len(J))]),
       sparse.eye(nall+1),-sparse.eye(nall+1)],format='csc')
    box=np.r_[np.full(nall,.0038),1.];rh=np.r_[rhs,h,box,box[:-1],0.]
    H=sparse.block_diag([sparse.csc_matrix(gram),[[1e-6]]],format='csc')
    st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=90
    z=clarabel.DefaultSolver(H,np.r_[linear,1.],A,rh,[clarabel.NonnegativeConeT(len(rh))],st).solve()
    if str(z.status) not in ('Solved','AlmostSolved'):return None,dict(status=str(z.status))
    return np.array(z.x[:-1]).reshape(9,NW),dict(status=str(z.status),predicted=float(z.x[-1]),rows=len(rh))


def shape(m,C,ts,grid):
    states=[m.m.at(t) for t in ts];ge=film.geo(states,C,*grid)
    X=[st.registered(st.b@C,m.m.anchors)[0] for st in (states[0],states[-1])]
    d=[np.linalg.norm(z[0]-z[1]) for z in X];ge['macro']=float(abs(d[1]-d[0])/2)
    return ge


def main():
    start=time.monotonic();m=World();C=m.initial.copy()
    ts=np.linspace(0,1,9);tt=np.linspace(0,1,17)
    p=phys.grid(41,23).reshape(-1,2);pv=(phys.grid(69,39).reshape(-1,2)+[.11/69,.197/39])%1
    ca=m.cache(p);cb=m.cache(pv)
    st=m.m.at(.375);ids=np.arange(19);py=p[ids];ck=m.cache(py)
    X,V=m.field(.375,py,C,ck[1],True);v=np.einsum('apij,a->pij',V,np.cos(np.arange(NW))*.01)
    audit=connection.connection_audit(X,v,ck[0][1],ck[0][2]);diff=abs(X[:,1:3]@X[:,1:3].swapaxes(1,2)-
        np.linalg.inv(ck[0][1])@connection.residual(X,ck[0][1],ck[0][2])[0]@np.linalg.inv(ck[0][1]).swapaxes(1,2)).max()
    hh=m.collect(tt,pv,C,cb)[0];init=hh.copy();ge=shape(m,C,tt,(71,39));hist=[]
    for it in range(5):
        extra=np.array(hh['worst'][1:3])[None]
        p=np.unique(np.vstack([p,extra]),axis=0);ca=m.cache(p)
        # Newly discovered time extrema participate with their actual time basis.
        times=sorted(set(ts.tolist()+[hh['worst'][0]]))
        current,pack=m.collect(times,p,C,ca,True);dx,pred=step(m,C,times,p,ca,current,pack)
        key=dict(it=it,pred=pred,accepted=False,tries=[])
        if dx is None:hist.append(key);break
        def price(d):return d['log']+.02*d['connection_rms']
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            c=C.copy();c[:,:NW]+=a*dx
            r=m.collect(times,p,c,ca)[0]
            if price(r)>=price(current)-2e-7:continue
            held=m.collect(tt,pv,c,cb)[0]
            if price(held)>=price(hh)-3e-7 or held['log']>hh['log']+1e-7:
                key['tries'].append([a,'held',held]);continue
            g=shape(m,c,tt,(71,39))
            if min(g['minimum'])<phys.R+1e-5 or g['diameters'][0]>phys.D_MAX or g['macro']<.3*phys.D_MAX+.004:
                key['tries'].append([a,'geometry',g]);continue
            C=c;ge=g;hh=held;key.update(accepted=True,alpha=a,data=r,held=hh,shape=g);break
        hist.append(key);print('CONNECTION ACTUAL',it,key['accepted'],hh,flush=True)
        np.savez_compressed('torus-spatial-world-controls-with-fixed-target-and-fixed-new-registration.npz',controls=C)
        Path('connection-and-full-metric-physical-history.json').write_text(json.dumps(hist))
        if not key['accepted']:break
    independent=(phys.grid(91,43).reshape(-1,2)+[.091/91,.39/43])%1
    ck=m.cache(independent);tind=np.linspace(0,1,33)
    final=m.collect(tind,independent,C,ck)[0];original=m.collect(tind,independent,m.initial,ck)[0]
    ret=dict(status='actual physical tests',accepted=sum(k['accepted'] for k in hist),start=init,held=hh,independent=final,
       initial_independent=original,held_shape=ge,independent_shape=shape(m,C,tind,(91,47)),new_control_norm=float(abs(C-m.initial).max()),
       derivative_audit=audit,gram_whitening_error=float(diff),seconds=time.monotonic()-start)
    Path('true-connection-work-and-complete-torus-physical-spectrum.json').write_text(json.dumps(ret))
    print('RESULT '+json.dumps(ret,separators=(',',':')),flush=True)

if __name__=='__main__':main()
