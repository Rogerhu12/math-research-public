from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2146/higher.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:11319]
print(prefix+r'''def read(level):
    ins=[[16568161896,"8aed853aa4f503c0c9544ee8c2cefb45ca9f0dab885491476d4d819f261e3c76",19,"edd900b3d2bc6ce979e37a7fe8b85a978da2ae985225d15f647c124a0b212219"],[16566083691,"f9ceb849ec544d6b59df6a1384a9fea75dc89b8794b915b81338958f80f01407",19,"f37b50896a9f9c8cf9ad64a940b22cd657a547a535b69e573dd30d944c604aff"],[16565619510,"dce1733fe83cb4e702a1958e67479fc1b56357066fbf667e21169aa8d125037a",19,"e238d7cfa7a8e52052db05315f3265995e75bdeba8cebdecfa378fa69a949a46"],[16565809928,"3cf5cd7f29d06fd56aa48fe341923071a41e32ce5a9b04610967a67ca5383068",18,"d102c9932e70e74f489291fee4fed9b1f2192abae0e9c9bad837b90039b9825c"],[16567901000,"c68c6c84081b01b0e555775ea042c57615a75683cffd487cc7765fdfb2f6c21f",18,"1029fb34be57662a45594ba30ee32a51bd9d6b8bd8ee625adedd0fb653c909d3"],[16567192779,"278869d1d6ac03e61954bbbfd7d36e2063741eb6d856de73cc3f1dfca97dc39f",18,"291b870aa0301c812ae246c666cc716d63ae7fb10d73da3dca10363ceee6be63"],[16567107989,"b1fd80f0c74759ba3d935687d7f9e10e7c78347117693dbc0d604d2ac17d2c97",18,"648b8749caf27ae0aff1f28cc0fc49e52c8c417751d1c3c175016f77ebd21115"]]
    report=[]
    for i in range(7):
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
    O=higher(grids(185,125,133),L,D,K)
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
    test=higher(grids(257,169,191),L,D,K)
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
    timecheck(3,[2,0,1][p])
''',end="")
