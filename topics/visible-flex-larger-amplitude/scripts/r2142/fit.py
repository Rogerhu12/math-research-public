from pathlib import Path
base=Path(__file__).resolve().parents[1]/"r2122/fixed.py"
print(base.read_text()[:9475]+r'''from scipy.interpolate import BarycentricInterpolator
from scipy.fft import dct
def retrieve():
    aid,sha,paid,inner=[16564940522,"ab395f43f0c05a1210978cef80a6fe489c8d6cc6222e0410332debf0d23b5023",27,"3481625ace55e283319d6ddd88aa5f737786778534b96a25651c35ea9533b9b1"]
    data=get_file(aid,sha).read('coupled-state.npz')
    assert hashlib.sha256(data).hexdigest()==inner
    with np.load(io.BytesIO(data)) as a:
        assert int(a['paid'])==paid
        return a['cfg'].tolist(),a['t'].copy(),a['z0'].copy(),a['z'].copy()
def interp(t,z):
    return BarycentricInterpolator(t,z,wi=np.r_[.5,(-1.)**np.arange(1,len(t)-1),.5])
old,told,zinit,zold=retrieve()
d,m,k,Do,Mo,Ko=old[:6]
L0=position_space(d,m,k);Lo=position_space(Do,Mo,Ko)
guess=interp(told,np.eye(len(told)))
def operators(grid,L,D,K):
    P=Operator(*grid,L0,d,k)
    U=Operator(*grid,Lo,Do,Ko)
    O=Operator(*grid,L,D,K)
    Z=P.real(zinit)
    O.ref=togram(basejet(*grid,0.)+Z)
    E,T,G=np.moveaxis(O.ref,-1,0)
    O.c=T/E;O.a=1/np.sqrt(E);O.d=1/np.sqrt(G-T*O.c)
    def baseline(t):
        s=guess(t)
        return basejet(*grid,t)+s[0]*Z+U.real(s[1:]@zold)
    O.baseline=baseline
    return O
def trajectory(O,t):
    B=O.baseline(t);A=B.copy()
    z=np.zeros(O.N);states=[]
    if t==0:return np.array([z,z,z]),[O.inspect(B,B)]*4
    stats=[O.inspect(B,B)]
    steps=[(2,1.,8.e-10),(2,1.,2.e-11),(2,1.,1.6e-12),(3,.65,1.e-12),(4,.36,8.e-13)]
    for it,(power,step,mu) in enumerate(steps):
        r,M0=O.residual(A,True)
        norm=dot(r,r);scale=norm.mean()+1.e-19
        beta=(norm/scale+1.)**(.5*power-1)
        M0*=np.sqrt(beta)[:,:,None,None,None]
        g=O.adj(np.einsum('ijr,ijrhl->ijhl',r*np.sqrt(beta)[:,:,None],M0))
        H=O.form(M0)
        # Only lower blocks between coordinate groups were accumulated.
        for f in range(3):
            for h in range(f):H[O.col[h],O.col[f]]=H[O.col[f],O.col[h]].T
        dia=np.maximum(H.diagonal(),1.e-9)
        H.flat[::O.N+1]+=mu*dia
        R=H.T
        h=cho_factor(R,lower=True,check_finite=False,overwrite_a=True)
        y,u=cho_solve(h,np.stack([-g,O.b],axis=1),check_finite=False).T
        def project(v):return v-u*((O.b@v)/(O.b@u))
        y=project(y)
        S=O.real(y)
        q=O.residual(A+S)-r-np.einsum('ijrhl,ijlh->ijr',M0,S[:,:,1:3])/np.sqrt(beta)[:,:,None]
        g2=O.adj(np.einsum('ijr,ijrhl->ijhl',q*np.sqrt(beta)[:,:,None],M0))
        u2=project(cho_solve(h,-g2,check_finite=False))
        del h,R
        Z=O.real(u2)
        del H
        z+=step*y+step**2*u2
        A=B+O.real(z)
        if it in [0,2,4]:states.append(z.copy());stats.append(O.inspect(A,B))
    return np.array(states),stats

def main():
    section=int(os.environ['SECTION'])
    # Sections solve distinct time nodes in each level, with one common solve rule.
    group,slot=[(0,0),(1,0),(1,1),(2,0),(2,1),(2,2),(2,3)][section]
    levels=[(36,33,18,94,68,71,32),(47,45,25,114,81,83,64),(59,57,32,133,94,98,96)]
    cfg=levels[group];D,M,K,nx,ny,nq,n=cfg
    L=position_space(D,M,K)
    O=operators(grids(nx,ny,nq),L,D,K)
    Z=[];data=[];start=time.monotonic()
    idx=np.arange(slot,n+1,2**group)
    ts=.5*(1.-np.cos(np.pi*idx/n))
    print('FIXED_FAMILY',section,cfg,idx.tolist(),flush=True)
    for i,t in zip(idx,ts):
        z,r=trajectory(O,t)
        Z.append(z);data.append(r)
        assert np.max(abs(z@O.b))<1.e-10
        print('TIME_SECTION',i,float(t),[v['peak'] for v in r],[v['K'] for v in r],time.monotonic()-start,flush=True)
        np.savez_compressed("coupled-state.npz",cfg=cfg,Z=np.array(Z),idx=idx[:len(Z)],t=ts[:len(Z)])
        Path('coupled-progress.json').write_text(json.dumps(data)+'\n')
    Path('coupled-report.json').write_text(json.dumps(data)+'\n')
    print('FINISHED_COUPLED',len(data),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()''',end="")
