from pathlib import Path
base=Path(__file__).resolve().parents[1]/"r2122/fixed.py"
print(base.read_text()[:9475]+r'''from scipy.fft import dct
from scipy.interpolate import BarycentricInterpolator
def read(level):
    ins=[[16552593939,"100fab395933aca96362d894f4265ddbb421c65ee449ed0a3bacd1ff540d7ccb",33],[16552294663,"70d3812d59e698d5458fa69106a74e878175fd2aafee38f0dcff7a30cafccb5d",33],[16552504209,"69684b1584d52e841e54c070f3236f384d4735706c719b33423b94c20db0c90a",32],[16553479490,"234005db7ed715c03c2811750d1ac7982af562ae4c8995e5b8c28ab429659070",25],[16555102031,"7aa666c7f21a01a83a55155c471b0db7498b07aab8869e2c56d0498de6b66acd",24],[16552624742,"695c498b1f404d61645530b2b835c0e980ce853e4db7653b16b10f18bdad803e",24],[16554876556,"51e068e96c612a2a68a87a40652f971c68e4d3627767eed40d12fb13bb46f501",24]]
    report=[]
    for i in [[0],[1,2],[3,4,5,6]][level]:
        aid,dig,paid=ins[i]
        a=get_file(aid,dig)
        d=a.read("coupled-state.npz")
        print("INNER",i,hashlib.sha256(d).hexdigest(),flush=True)
        with np.load(io.BytesIO(d),allow_pickle=False) as f:
            n=f['cfg'][-1];cfg=tuple(map(int,f['cfg']))
            assert paid==len(f['idx'])==len(f['Z'])
            if len(report)==0:
                Z=np.zeros((n+1,3,f['Z'].shape[2]))
                start=cfg
            assert cfg==start
            Z[f['idx']]=f['Z']
            report.extend(f['idx'].tolist())
    assert sorted(report)==list(range(n+1))
    assert not Z[0].any()
    return cfg,Z

def dvals(k,z):
    return np.stack([math.comb(25,j)*(1-z)**(25-j)*z**j for j in range(26)],axis=-1)@wt[k]
def timecheck(group,it):
    cfg,Z=read(group)
    D,M,K,nx,ny,nq,n=cfg
    L=position_space(D,M,K)
    O=Operator(*grids(157,103,111),L,D,K)
    t=.5*(1.-np.cos(np.pi*np.arange(n+1)/n))
    P=BarycentricInterpolator(t,Z[:,it],wi=np.r_[.5,(-1.)**np.arange(1,n),.5])
    assert np.max(abs(Z[:,it]@O.b))<1.e-10
    ranges=[0.,.25,.75,1.]
    metrics=[];start=time.monotonic()
    for slab,(a,b) in enumerate(zip(ranges,ranges[1:])):
        d=2*(n+25)
        z=.5*(1.-np.cos(np.pi*np.arange(d+1)/d))
        weight=dvals(slab,z)**2
        packets=np.empty((d+1,O.ref.shape[0]*O.ref.shape[1],3))
        diag=[];vel=0.
        for k,(tau,vec) in enumerate(zip(a+(b-a)*z,P(a+(b-a)*z))):
            B=basejet(*O.grid,tau)
            A=B+O.real(vec)
            packets[k]=O.residual(A).reshape(-1,3)*weight[k]
            if not k%4 or k==d:
                record=O.inspect(A,B)
                diag.append([float(tau),record])
        N=12*d
        fine=.5*(1.-np.cos(np.pi*np.arange(N+1)/N))
        scale=dvals(slab,fine)**2
        delta=wt[slab].max()**2*(1.-np.cos(np.pi*d/(2*N)))
        assert scale.min()>delta
        best=(0.,0,0);upper=0.
        for j in range(0,packets.shape[1],300):
            sig=dct(packets[:,j:j+300],type=1,axis=0)/(2*d)
            sig[-1]*=.5
            y=dct(sig,type=1,n=N+1,axis=0)
            u,v,w=y.transpose(2,0,1)
            out=.5*(abs(u+w)+np.sqrt((u-w)**2+2*v**2))
            upper=max(upper,float(np.max(out/(scale[:,None]-delta))))
            val=out/scale[:,None]
            idx=np.unravel_index(val.argmax(),val.shape)
            if val[idx]>best[0]:best=(float(val[idx]),int(idx[0]),int(j+idx[1]))
        rect=dict(peak=best[0],time=float(a+(b-a)*fine[best[1]]),index=best[2],coarse_upper=upper,
                  curvature=max(r['K'] for _,r in diag),differential=np.max(np.array([r['change'] for _,r in diag]),axis=0).tolist())
        print('TIME_AUDIT',group,it,slab,json.dumps(rect),round(time.monotonic()-start,3),flush=True)
        metrics.append([rect,diag])
        Path('coupled-progress.json').write_text(json.dumps(metrics)+'\n')
    test=Operator(*grids(227,151,163),L,D,K)
    report=[]
    times=np.r_[np.linspace(0.,1.,83),[p['time'] for p,r in metrics]]
    for tau,vec in zip(times,P(times)):
        A=basejet(*test.grid,tau)
        report.append([float(tau),test.inspect(A+test.real(vec),A)])
    high=max(report,key=lambda x:x[1]['peak'])
    print("OFF_GRID",group,it,json.dumps(high),flush=True)
    Path('coupled-report.json').write_text(json.dumps(dict(checks=report,slabs=metrics))+'\n')
    np.savez_compressed('coupled-state.npz',cfg=cfg,U=Z[:,it],t=t)
    print('FINISHED_COUPLED',len(report),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":
    p=int(os.environ['SECTION'])
    timecheck(p%3,[2,0,1][p//3])
''',end="")
