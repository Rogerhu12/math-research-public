from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2142/fit.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:10642]
print(prefix+r'''def read(level):
    ins=[[16563787693,"40c410f7bb29fd0a511536ec12236c8bbf104a21ae923a666af838c29ea901c4",33,"dd73f470278c27609d0e15bf8bbc57c198ff87567b61d00fa497aa0cbc28a77b"],[16563003743,"cb915cd0c70fa42e5a127461305409d8f8c95e0f0128971c0c3c9391e39d0dc2",33,"be9f170c6a8a8af6757fdbc4bf258b31fc4a66fdbdc4ffd34e01acada438afce"],[16565161998,"0a8d70224c515de34ca9bc801a7baebd9febd07441475d3d6c2593d21f358fb2",32,"2fe5b4983236684d625d9d6c0c4b3bb81173871f8fc171ee51e72b968741c325"],[16563214444,"04a1d3b85f03c547199ed520892a2bddd4a00fc39942046c6f3e5b76929969d4",25,"afd8032869fcf4ac4735b5f260c7b61eb0c72be8daa6a9351ca71a0e6f405910"],[16563644206,"b99540248fbeab9b3f7409ffb2b2e3f049f5347d38b4028527c06d4a23d608a5",24,"e40918096677d58f56413b6d597a24492c37d9ce32e22c7b2fc1b0dbc4d023eb"],[16562994676,"7fd2313fce6036d2171b963d81addcaff025dd272ae3502e9b5b195b361a639a",24,"c281473f7147f494daffd19ce0659fd14efc585a9ce19a27f9b16b11123c1760"],[16563709349,"712fdd2a1b0edb332dbbabc3dbc3aac281ecfc8926200708b803d996422418a6",24,"9f209167642ab36110fe1e084092573db37c36c17ca43e7073d172cd1848b317"]]
    report=[]
    for i in [[0],[1,2],[3,4,5,6]][level]:
        aid,dig,paid,inner=ins[i]
        a=get_file(aid,dig)
        d=a.read("coupled-state.npz")
        assert hashlib.sha256(d).hexdigest()==inner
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
    O=operators(grids(157,103,111),L,D,K)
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
            B=O.baseline(tau)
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
    test=operators(grids(227,151,163),L,D,K)
    report=[]
    times=np.r_[np.linspace(0.,1.,83),[p['time'] for p,r in metrics]]
    for tau,vec in zip(times,P(times)):
        A=test.baseline(tau)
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
