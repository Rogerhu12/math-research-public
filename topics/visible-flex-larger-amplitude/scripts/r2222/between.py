from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2222/arc.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:21060]
print(prefix+r'''zips=[[16584687373,"488fc0c6396ffa82e85be5b326690de5334bf6ae0cb97a4dcb6a3b1351e1f0fc",29,"1368498e1b26da14ab8563c280996f7930ed20ac0f6a573dfd3bbdffa1b26ba0"],[16584039886,"efff9111e7e200886231d459f4876dc37e8aa2e5ce2e4f242aa327d8df2b98d0",28,"527d96bdfac7ba8538d8e087fc07f33ac60ee5c5ed050c6a34ed9dc65466eeaa"],[16582738922,"46a2afaae443f0ec6f651df679db14443d7e6a2d107958bcd21f196c154c67a4",23,"e688fa525d08732083a7ad3ff13d04a405fb59c942e3455ae7ea5b22fcdf7afa"],[16585336286,"31e2447b62f815c85cf96bc67a46b37647f6434dd12e5a8c12c3fb0457d91c46",23,"0353cf8e59d62dbb8291085e912098ceed851030946733f9d277910405db8b4c"],[16582994150,"b789a47017d2c7bba614d66cfcc0c3cb4e8077f509781fd929cbb9a701cf7a19",23,"ada2331f8e91a24ce330086162e414cc5c3d3c04269163657532591e3abf419a"],[16582704000,"52e612bf48f116f5baf9db5d6489ae8a83e0f76c2ba0d23d131c915c3a093b26",22,"cc254b7f1e532b10a1cdc3d721ce7e6a4d2908946cb429b7e87955a217eec55a"],[16585282953,"d24763c3068bff01c5abf659c2bf3ea4768b895ff4b2c8667540942219a61b90",22,"39a34032bdc913369a35a7cb8e57a993314eefd6f4a6947c4aea8ee1448cb07d"],[16586596217,"b7ae7d59fd4279778a5172a0249ed6bff933a233e5a93db0ef5e841ae75b966e",18,"ac5039c164b9a5e3ee374b952f3fddccbf792220bf65ad56644f72681000f9ba"],[16585151214,"0b481f606497e930a9f274857006b2c77bdab1c0c1c4467ed4b4d53f723a89fc",18,"412279222f6f8a68de297d556c9911a639887461a2b13966c08c8ddaf2813638"],[16585292549,"07bc5aa4d79442c31c9167bf329694ce73c43aa6c2abd971f8b0c76ba4ef2737",18,"a10c03c515cd9308e4c5b4c2e88ce447df78418a3e0bbcba89e3f0461998ff14"],[16585147555,"d405557749c5f8ae5c79b05506416adfdf05e2ea87686222d20e1eacaa482f00",18,"0e290bd7cd8cc2af4ab67f5d71c09c2c599db1b88f8202162a9f0dea3bd370f0"],[16586172087,"5863327c9be8247494023301aeec5f42af18db114c88b98dd08b0c4f784059ef",17,"379908f28be65eea78e65ad5808b7b35b89e196db12fe82b2785452e3b5f60b6"],[16585650715,"71a0ee62509c51ab994d3b6f61d1d475cb379ed1717b2b91615f2d64a08095a4",17,"2cb3def231cd186410631dc4989cdf40ba5f01da06cecb7c11c73665a8eb9647"],[16585510274,"9298d98fb68c0fa45622b03777c8384a802d1d10ccd333bd6b6b35c17587f84c",17,"e9397dbbac4de46b60ff2766e51479ec64f2efe10f7d747b4998d2d333aadc99"],[16584559814,"fe38d485f8c5232268ab8bc2c79a3c5af07329a280cefe7b1acdf056c19b3a8c",17,"4e6b2b4987d48c34be4459d2eaea71bd9254e4a08eb33f5eda70f89e3380f4ef"],[16585054721,"529d5bd3cd9c058180e028cecec1f4726f63f85deb838446f423615a0ba64019",17,"3557684463ca552181ff60a85a603144d1d12283feeb0c211cc5a5807c2aabfc"],[16585556831,"3caa7e4b04219cc6d1d13cd503e6e906c80096fd9a6cff3001a7eb5c919364ce",17,"4fdf5fdd57c0eb5a0d24caac04555d6329f9a08b6a259d8d232c9071ac149cb0"],[16586521014,"328b7b5cad996c85bb61c9d54caf5a07ab2c6b7d80bf27d3143ff0a64add0105",17,"ee38a9e973c5072734f9171f0ef02e17aed1a0b31828e4fa2e5b8d4b035dd89c"],[16586156850,"cd7f291a96f6335b4f2127eab977f09dc605808fe1a01adc65b6e362f8d1d57b",17,"c754aff853ade374e18ac5974f8b30c989ff38e9c8eb9e0b0bcd302741929975"],[16585434008,"3b9fd8d019158651036a87b0f2f85b52933d8fff7cb95747bf36e0a7958df991",17,"475f4058e9df00caabee826dba56148c5be515193c3103eeda15e654a9bf17e5"]]
plain_get=get_file
def get_file(which,sha):
    for i in range(6):
        try:return plain_get(which,sha)
        except Exception:
            if i==5:raise
            time.sleep(3+5*i)
def read_arc(k):
    ids=np.full(len(phase_grid(k)),-1,dtype=int)
    ts=None
    for j,(aid,sha,count,inner) in enumerate(zips):
        if (0 if j<2 else 1 if j<7 else 2)!=k:continue
        raw=get_file(aid,sha).read("coupled-state.npz")
        assert hashlib.sha256(raw).hexdigest()==inner
        with np.load(io.BytesIO(raw),allow_pickle=False) as f:
            assert int(f["level"])==k and np.array_equal(f["cfg"],arc_cfg[k])
            I=f["ids"];assert count==len(I) and np.all(ids[I]==-1)
            ids[I]=j
            if ts is None:
                ts=f["ts"].copy()
                Z=np.empty((len(ts),f['Z'].shape[1]))
            assert np.array_equal(f["ts"],ts)
            Z[I]=f['Z']
    assert np.all(ids>=0) and not np.any(Z[0])
    parts=[]
    from scipy.interpolate import CubicSpline
    natural=CubicSpline(ts,Z,axis=0)
    j=0
    for m in (16,24,16):
        n=m*2**k
        x=ts[j:j+n+1].astype(np.longdouble)
        d=(x[:,None]-x[None,:])*2/(x[-1]-x[0])
        np.fill_diagonal(d,1.)
        w=1/np.prod(d,axis=1)
        parts.append(BarycentricInterpolator(ts[j:j+n+1],Z[j:j+n+1],wi=(w/np.max(abs(w))).astype(float)))
        j+=n
    assert j+1==len(ts)
    return ts,Z,lambda t: (parts[0 if t<=.25 else 1 if t<=.75 else 2](t),natural(t))
def moving_average(A,B,t,guess,ts,Z):
    x=float(np.interp(t,ts,np.arange(len(ts))))
    lev=(x-np.arange(len(ts)))/5.
    idx=np.where(abs(lev)<1.)[0]
    offset=(Z[idx]-guess)*((1.-lev[idx]**2)**2*min(1.,x))[:,None]
    O=A.O
    def jets(F):
        s=O.a[:,:,None]*F[:,:,1]
        r=O.d[:,:,None]*(F[:,:,2]-O.c[:,:,None]*F[:,:,1])
        return s.reshape(-1,3),r.reshape(-1,3)
    v,w=jets(B+A.real(guess))
    Y=np.empty((len(v)*3,len(idx)));T=np.empty_like(Y)
    for j,row in enumerate(offset):
        f,g=jets(A.real(row));Y[:,j]=f.ravel();T[:,j]=g.ravel()
    u=Y.reshape(-1,3,len(idx));h=T.reshape(-1,3,len(idx))
    coef=np.zeros(len(idx))
    for a,p,l in [(1.,2.,4.e-11),(.85,2.,1.e-11),(.65,3.5,2.e-11),(.38,5.,5.e-11)]:
        r=np.stack((dot(v,v)-1.,np.sqrt(2.)*dot(v,w),dot(w,w)-1.),axis=1)
        y=dot(r,r)
        weight=np.minimum(900.,(1.+y/(np.mean(y)+1.e-24))**(.25*p-.5))
        J=np.empty((len(v),3,len(idx)))
        def gram(q,Q):return np.einsum('ij,ijk->ik',q,Q)
        J[:,0]=2*gram(v,u);J[:,2]=2*gram(w,h)
        J[:,1]=np.sqrt(2.)*(gram(v,h)+gram(w,u))
        J*=weight[:,None,None];J=J.reshape(-1,len(idx))
        rhs=(r*weight[:,None]).ravel()
        H=J.T@J
        mu=l*l*len(v)+np.trace(H)*1.e-13
        step=-np.linalg.solve(H+mu*np.eye(len(H)),J.T@rhs+mu*coef)
        coef+=a*step
        v+=a*(Y@step).reshape(-1,3);w+=a*(T@step).reshape(-1,3)
    return guess+coef@offset,float(np.linalg.norm(coef))
def reference_jet(P):
    p,q=P[:,:,1],P[:,:,2]
    E=dot(p,p);F=dot(p,q);G=dot(q,q)
    D=E*G-F*F
    n=np.cross(p,q)/np.sqrt(D)[:,:,None]
    b=P[:,:,3:6]
    e=np.einsum('ijk,ijlk->ijl',p,b)
    h=np.einsum('ijk,ijlk->ijl',q,b)
    s=(G[:,:,None]*e-F[:,:,None]*h)/D[:,:,None]
    t=(E[:,:,None]*h-F[:,:,None]*e)/D[:,:,None]
    k=np.einsum('ijk,ijlk->ijl',n,b)
    return n,s,t,k
def curvature_test(P,V,R):
    n,s,t,k=R
    E,F,G=np.moveaxis(togram(P+V)-togram(V),-1,0)
    c=F/E;d=G-F*c
    if np.min(E)<=0 or np.min(d)<=0:return 1.e10
    u,v=V[:,:,1],V[:,:,2]
    def jet(i):
        return k[:,:,i,None]*n+V[:,:,i+3]-s[:,:,i,None]*u-t[:,:,i,None]*v
    a,b,e=[jet(i) for i in range(3)]
    h=a/E[:,:,None];w=(b-c[:,:,None]*a)/np.sqrt(E*d)[:,:,None]
    y=(e-c[:,:,None]*(2*b-c[:,:,None]*a))/d[:,:,None]
    m=(h+y)*.5;l=(h-y)*.5
    p=dot(n,m);q=dot(n,l);r=dot(n,w)
    K=abs(p)+np.hypot(q,r)
    m-=p[:,:,None]*n;l-=q[:,:,None]*n;w-=r[:,:,None]*n
    L=dot(l,l);B=dot(l,w);H=dot(w,w)
    T=np.sqrt(dot(m,m))+np.sqrt(.5*(L+H+np.hypot(L-H,2*B)))
    return float(np.hypot(K,T).max())
def eval_arc(part):
    interp=[read_arc(k) for k in range(3)]
    grid=new_grid(176,127,66,5,.213)
    F=[Band(cfg,grid) for cfg in arc_cfg]
    O=F[0].O
    for A in F[1:]:del A.O
    grid2=new_grid(111,71,40,3,.39)
    G=[Band(cfg,grid2) for cfg in arc_cfg]
    for A in G[1:]:A.O=G[0].O
    mid=[]
    for a,b,n in [(0.,.25,64),(.25,.75,96),(.75,1.,64)]:
        mid.extend(a+(b-a)*.5*(1-np.cos(np.pi*(np.arange(n)+.5)/n)))
    ts=np.unique(np.r_[np.arange(513)/512,mid,.015225383132953851,.0199404296875,.247,.3164,.421,.644,.106,.926])
    print("AUDIT_GRID",len(ts),list(map(len,grid)),flush=True)
    idx=np.arange(part,len(ts),16)
    data=[];start=time.monotonic()
    for i in idx:
        t=ts[i];base=O.baseline(t)
        vals=[O.inspect(base,base)]
        ref=reference_jet(base)
        low=G[0].O.baseline(t)
        for A,A2,(knots,Z,w) in zip(F,G,interp):
            poly,cubic=w(t)
            local,norm=moving_average(A2,low,t,cubic,knots,Z)
            for z in (poly,cubic,local):
                v=A.real(z,True)
                u=O.inspect(base+v,base)
                u['linear_guard']=stats(O.residual(base+v)-second_term(O,v))[0]
                u['kappa_guard']=curvature_test(base,v,ref)
                if z is local:u['meta_norm']=norm
                vals.append(u)
        data.append(vals)
        if len(data)%7==0:
            print("AUDIT",len(data),t,[q['peak'] for q in vals],time.monotonic()-start,flush=True)
            Path('coupled-progress.json').write_text(json.dumps(data)+'\n')
    peaks=np.array([[v['peak'] for v in row] for row in data])
    for m in range(10):
        j=peaks[:,m].argmax()
        print("MAX_ARC",m,ts[idx[j]],peaks[j,m],max(row[m]["K"] for row in data),max(row[m]["change"][0] for row in data),max(row[m].get("linear_guard",0) for row in data),max(row[m].get("kappa_guard",0) for row in data),max(row[m].get("meta_norm",0) for row in data),flush=True)
    Path('coupled-report.json').write_text(json.dumps(dict(rows=data,ts=ts[idx].tolist()))+'\n')
    np.savez_compressed("coupled-state.npz",ts=ts[idx],peaks=peaks,idx=idx)
    print('FINISHED_COUPLED',len(idx),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
def second_term(O,V):
    a=O.a[:,:,None]*V[:,:,1];b=O.d[:,:,None]*(V[:,:,2]-O.c[:,:,None]*V[:,:,1])
    return np.stack((dot(a,a),np.sqrt(2.)*dot(a,b),dot(b,b)),axis=-1)
if __name__=="__main__":eval_arc(int(os.environ["SECTION"]))
''',end="")
