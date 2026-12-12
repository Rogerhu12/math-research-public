"""Release the Fourier field at the actual terminal landmarks using their certified pre-existing movement budgets."""
from pathlib import Path
import json
import numpy as np
from flint import arb, ctx
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import actual_periodic_coframe_bank_on_the_common_support_torus as prev
from actual_periodic_world_before_removing_terminal_cardinals import RUN,HASH
old=prev.old;mod=prev.base;co=prev.co;pair=prev.pair
DEN=2**27
OUT='terminally_free_world_fourier_profiles_on_the_attained_common_support_torus.json'
PAR='unanchored_closed_cartesian_fourier_corrections_and_full_physical_gains.npz'


class Basis:
    def __init__(self,q,k):
        self.q=q;self.k=k;self.E=np.exp(2j*np.pi*(q@k.T))
        x,y=(2j*np.pi*k).T;self.mult=np.stack([np.ones(len(k)),x,y,x*x,x*y,y*y],axis=1)
    def jets(self,c,idx):
        val=c[:,0]-1j*c[:,1];m=self.mult[:,idx,None]*val[:,None,:]
        return (self.E@m.reshape(len(c),-1)).real.reshape(len(self.q),len(idx),3)


def rows(F,T,wh,r):
    tang=F[:,1:3];G=tang@tang.swapaxes(1,2);wn=np.linalg.inv(np.linalg.cholesky(G))
    n=np.cross(tang[:,0],tang[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    b=(F[:,[3,4,4,5]]@n[:,:,None])[...,0].reshape(-1,2,2)
    ev,V=np.linalg.eigh(wn@b@wn.swapaxes(1,2));x=F[:,0];tree=cKDTree(x);events=[]
    for side,sg in ((0,-1),(1,1)):
        ix=np.argsort(sg*ev[:,side])[-15:];v=np.einsum('pi,pij->pj',V[ix,:,side],wn[ix]);vv=np.stack([v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2],axis=1)
        H=np.einsum('pi,pia->pa',vv,F[ix,3:]);u=np.einsum('pi,pia->pa',v,tang[ix]);a=np.linalg.solve(G[ix],(tang[ix]@H[:,:,None]))[...,0]
        g=sg*r*ev[ix,side];events.append(('geo',g,lambda Y,Z,ix=ix,sg=sg,v=v,vv=vv,u=u,a=a,g=g:
             sg*r*np.sum(n[ix]*np.einsum('pi,pia->pa',vv,Y[ix,3:]),1)-sg*r*np.sum(a*(Y[ix,1:3]@n[ix,:,None])[...,0],1)-2*g*np.sum(u*np.einsum('pi,pia->pa',v,Y[ix,1:3]),1)))
        I=np.arange(len(x));near=tree.query(x+sg*r*n,k=2)[1];j=np.where(near[:,0]==I,near[:,1],near[:,0])
        d=x[j]-x;ss=np.sum(d*d,1)
        if ss.min()<1e-15:raise ArithmeticError('distinct coarse footprints too near')
        g=2*sg*r*np.sum(n*d,1)/ss;ix=np.argsort(g)[-9:];jj=j[ix];end=(2*sg*r*n[ix]-2*g[ix,None]*d[ix])/ss[ix,None]
        a=np.linalg.solve(G[ix],(tang[ix]@d[ix,:,None]))[...,0];v=(-2*r*sg/ss[ix])[:,None]*a
        events.append(('geo',g[ix],lambda Y,Z,ix=ix,jj=jj,end=end,v=v: np.sum(end*(Y[jj,0]-Y[ix,0]),1)+np.sum(v*(Y[ix,1:3]@n[ix,:,None])[...,0],1)))
    for target,w in enumerate(wh):
        U=w@T;e,V=np.linalg.eigh(U@U.swapaxes(1,2))
        for side,sg in ((0,-1),(1,1)):
            y=sg*(e[:,side]-1);ix=np.argsort(y)[-21:];v=np.einsum('pi,pij->pj',V[ix,:,side],w[ix]);u=np.einsum('pi,pij->pj',v,T[ix])
            events.append((target,y[ix],lambda Y,Z,ix=ix,v=v,u=u,sg=sg:2*sg*np.sum(u*np.einsum('pi,pia->pa',v,Z[ix]),1)))
    return events


def choose(events,geom,metric,bank,target,trust):
    active=[z for z in events if z[0] in (target,'geo')]
    A=np.column_stack([np.concatenate([f(Y,Z) for _,_,f in active]) for Y,Z in zip(geom,metric)])
    v=np.concatenate([e for _,e,_ in active]);g=np.concatenate([np.full(len(e),i=='geo') for i,e,_ in active]);n=len(bank)
    M=np.column_stack((A,-(~g).astype(float),-g.astype(float)));b=np.where(g,.9965-v,-v)
    obj=np.r_[np.zeros(n),1.,12.,np.full(n,.0001)]
    I=np.eye(n);Z=np.zeros((n,2));M=np.block([[M,np.zeros((len(M),n))],[I,Z,-I],[-I,Z,-I]])
    sol=linprog(obj,A_ub=M,b_ub=np.r_[b,np.zeros(2*n)],bounds=[(-trust,trust)]*n+[(0,None)]*2+[(0,trust)]*n,method='highs')
    if not sol.success:return np.zeros_like(bank[0]),dict(status=sol.message)
    return np.einsum('k,kabc->abc',sol.x[:n],bank),dict(peak=sol.x[n],contact_slack=sol.x[n+1])


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=175
    report=json.loads((p/prev.OUT).read_text());body=old.Body(p);m=body.movie;W=m.W;k=co.modes();kn=body.knots
    if not report['finished'] or report['source']!=old.ID or report['common_Gauss_candidate']!=body.pick or any(x is not None for x in report['selection']):
        raise ValueError('unexpected actual coframe parent')
    with np.load(p/prev.PAR,allow_pickle=False) as z:
        if int(z['source'])!=old.ID or not np.array_equal(z['modes'],k) or not np.array_equal(z['knots'],kn):raise ValueError('wrong Fourier field bank')
        src=z['controls'].astype(float)/int(z['denominator'])
    if np.any(src[:,0]) or np.any(body.coeff[0]):raise ValueError('changed reference at time zero')
    ep=m.parent_witness;d=m.d;l0=int(m.bank.lipschitz_numerator(m.C)[0])
    # In the inherited movement proof W_abs >= sigma0 * raw_cap_with_spreads * signed.
    # The initial area scale satisfies sigma0 >= sref/(1+l0/DEN_prior).
    sref=arb(d.sref.numerator)/d.sref.denominator
    denom=(sref*d.endpoint['raw_cap']/(1+arb(l0)/mod.model.DEN)).lower()
    if not denom>0:raise ArithmeticError('positive absolute normalization required for registered movements')
    r=np.nextafter(float((arb(ep['D'])/10).upper()),np.inf);q=W.q[::5];g=mod.model.fit.points((33,39));A=Basis(q,k);B=Basis(g,k)
    phase=lambda t,sh:old.Phase(body,t,sh)
    ref=phase(0.,(51,57));white=lambda q:np.linalg.inv(np.linalg.cholesky((lambda T:T@T.swapaxes(1,2))(ref.registered(q)[1][1])))
    wh=[W.W[::5],white(q)];f=(k*k).sum(1);low=[]
    for h in np.flatnonzero(f<=9):
        for side in range(2):
            for axis in range(3):
                a=np.zeros((len(k),2,3));a[h,side,axis]=.003/(1+f[h]);low.append(a)
    yg=[B.jets(z,range(6)) for z in low];zt=[A.jets(z,[1,2]) for z in low];ctrl=[];stats=[]
    for j,t in enumerate(kn):
        ph=phase(t,(41,47));F=prev.six(ph,g);T=ph.registered(q)[1][1];ev=rows(F,T,wh,r)
        raw=src[:,j];c=[z*.01/max(.01,abs(z).sum()) for z in raw]
        bank=np.array([*c,*low]);G=[*[B.jets(z,range(6)) for z in c],*yg];Q=[*[A.jets(z,[1,2]) for z in c],*zt]
        pack=[];rec=[]
        for target,trust in ((0,.35),(1,.35),(0,.85),(1,.85)):
            z,s=choose(ev,G,Q,bank,target,trust);pack.append(z);rec.append(s)
        pack.extend((raw[0],raw[2],raw[0]/(1+.125*f[:,None,None]),raw[2]/(1+.125*f[:,None,None])))
        if not j:pack=[np.zeros_like(a) for a in pack]
        ctrl.append(np.rint(DEN*np.array(pack)).astype(np.int64));stats.append(rec)
    ctrl=np.swapaxes(np.asarray(ctrl),0,1);keys=[[-1,0]]+[[j,u] for j in range(len(ctrl)) for u in (1,2,4,8,16,32,64)]
    ends=[]
    for j,u in keys:
        e=arb(0) if j<0 else arb(int(abs(ctrl[j,-1]).sum()))/(DEN*u)
        signs=[(arb(x)-e/denom).lower() for x in ep['signed']];image=(arb(ep['image'])-e).lower()
        ends.append(dict(valid=bool(min(signs)>arb(3)/10 and image>0),D=ep['D'],signed=list(map(str,signs)),image=str(image),terminal_loss=str(e)))
    np.savez_compressed(o/PAR,source=RUN,knots=kn,modes=k,denominator=DEN,controls=ctrl,keys=keys)
    S=dict(finished=False,source=RUN,source_zip=HASH,retained_support=body.pick,endpoint_absolute_unit=str(denom),keys=keys,ends=ends,programs=stats)
    save=lambda:(o/OUT).write_text(json.dumps(S));save()
    def price(ts,ix,gq,sh,sel):
        A=Basis(W.q[ix],k);B=Basis(gq,k);w=[W.W[ix],white(W.q[ix])];H=np.zeros((len(keys),4));G=np.zeros((len(keys),3));ft=[None]*len(keys)
        for t in ts:
            ph=phase(t,sh);F=prev.six(ph,gq);T=ph.registered(W.q[ix])[1][1];cache={}
            for j in set(keys[i][0] for i in sel if i):
                z=mod.model.op.interpolate(t,kn,ctrl[j])/DEN;cache[j]=(A.jets(z,[1,2]),B.jets(z,range(6)))
            for i in sel:
                j,u=keys[i];a,z=(T,F) if j<0 else (T+cache[j][0]/u,F+cache[j][1]/u)
                v=np.r_[mod.model.core.spectrum(w[0]@a),mod.model.core.spectrum(w[1]@a)]
                gc=pair.geometry(*pair.surface(z),r);H[i]=np.maximum(H[i],v)
                if max(gc)>max(G[i]):ft[i]=float(t)
                G[i]=np.maximum(G[i],gc)
        return H,G,ft
    ts=W.M.ts;ct=np.unique(np.r_[kn,(kn[1:]+kn[:-1])/2,ts[::8],(np.arange(37)+.639)/37])
    valid=[i for i,e in enumerate(ends) if e['valid']];H,G,_=price(ct,np.arange(len(W.q))[::5],mod.model.fit.points((29,33)),(35,41),valid)
    S.update(coarse_times=len(ct),coarse_spectrum=H.tolist(),coarse_geometry=G.tolist());save()
    ok=[i for i in valid if i and G[i].max()<1.016];nz=[i for i in valid if i]
    fine=list(dict.fromkeys([0,*sorted(ok,key=lambda i:H[i,:2].max())[:2],*sorted(ok,key=lambda i:H[i,2:].max())[:2],
                            *sorted(nz,key=lambda i:G[i].max())[:2],*sorted(nz,key=lambda i:H[i,2:].max())[:1]]))
    ft=np.unique(np.r_[ts,kn,(ts[1:]+ts[:-1])[::2]/2,W.view['price_times'][::3],W.view['geometry_times'][::2],(np.arange(109)+.739)/109])
    H,G,where=price(ft,np.arange(len(W.q)),mod.model.fit.points((57,65)),(51,57),fine)
    select=[min((i for i in fine if i and G[i].max()<1. and H[i,2*s:2*s+2].max()<H[0,2*s:2*s+2].max()-1e-9),
                key=lambda i:H[i,2*s:2*s+2].max(),default=None) for s in (0,1)]
    S.update(finished=True,grid=[len(ft),len(W.q),57*65],fine=fine,selection=select,spectrum=H.tolist(),geometry=G.tolist(),worst_times=where);save()
    print('free terminal physical Fourier displacements on the support torus',S['grid'],len(valid),fine,select,
          [(i,keys[i],H[i].tolist(),G[i].tolist(),ends[i]) for i in fine],flush=True)


if __name__=='__main__':main()
