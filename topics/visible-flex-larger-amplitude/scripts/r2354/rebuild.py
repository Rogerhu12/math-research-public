from pathlib import Path
import subprocess,sys
ref='ee1c919d78fcd853b316e0a4645d128f58fb9a76'
source=ref+':.github/workflows/larger-6b811939-free-coupled-shoulder.yml'
work=subprocess.check_output(['git','show',source],text=True)
a=[s[10:] for s in work.split("<<'INLINE_PROGRAM'\n")[1].split('          INLINE_PROGRAM')[0].rstrip().splitlines()]
builtin=a.copy()
a[1017:1030]=["if __name__==\"__main__\":","    part=int(os.environ[\"SECTION\"])","    ini,freq,L,peak,n=[","        ((20,14,12),7,56,.61,22),","        ((18,12,13),9,60,.83,21),","        ((22,14,13),7,57,.65,21),","        ((19,13,11),8,58,.70,25)][part]","    cfg=(ini[0]*freq,ini[1]*freq,L)","    ts=[.015225383132953851,5/256,.51953125,1.,.31640625,.703125,.814,.99475]","    ts+=list(.5*(1.-np.cos(np.pi*np.arange(1,n-7)/(n-7))))","    hybrid(cfg,ini,np.array(sorted(ts)),7,part)"]
a[1000:1001]=["    A,predict=new_base(cfg,setup,peak,7,.173)"]
a[989:991]=["        for row in systems:Path(row[2][0]).unlink()"]
a[952:956]=["                L=np.load(name,mmap_mode=\"r\")"]
a[929:932]=[]
a[914:920]=["    for it in range(paid,budget):","        mu=[2.e-13,2.3e-14,8.e-15,5.e-15,5.e-15,7.e-15,1.e-14,2.e-14][it]","        floor=[5.e-11,6.e-14,7.e-15,3.e-15,2.e-15,2.e-15,2.e-15,3.e-15][it]","        p=[2,2,2,2,2.4,2.8,3.3,4.1][it]","        r0,J0=O.residual(bases[0]+U.real(z0),True)"]
a[883:902]=["    assets=[[16592314758,\"8ee071cd4d39788909a113c6638600cb4cb1a761f3876dad9457aa6c3ac9cc27\"],[16593154470,\"6d27d5599f1b5a7265ea3ad3ac0dee6f8f0b19c6fdcbc07ed1e01c415f65a36f\"],[16593321953,\"ca4ea1fac2d16cc40695caceedc9f32d966466a0869974e19cbc769422e80c8b\"],[16594275983,\"eee3b78897fcf3fa66f163ecc9c274c5370704ffd8dda4110a97728e26766894\"]]","    aid,sha=assets[part]","    zip0=get_file(aid,sha)","    p0=zip0.read(\"coupled-state.npz\")","    with np.load(io.BytesIO(p0),allow_pickle=False) as f:","        z0=f['z0'].copy();Z=f['Z'].copy()","        paid=int(f['paid'])","        assert np.array_equal(f['ts'],ts) and np.array_equal(f['ini'],ini) and np.array_equal(f['cfg'],cfg)","        assert float(f['peak'])==peak and int(f['part'])==part","    print(\"RESUME_STAIR\",part,aid,sha,paid,hashlib.sha256(p0).hexdigest(),flush=True)","    T=control_basis(U,ini,bases[0])","    archive={}","    records=[dict(recovered=i) for i in range(paid)]"]
a[801:879]=["def hybrid(cfg,ini,ts,budget,part):","    start=time.monotonic()","    setup=profile(inputs[part])","    A,predict=new_base(cfg,setup,peak,4,.5)"]
a[700:701]=["            info,M,c=kappa_rows(F,J,Y,3.014)"]
a[599:601]=["    np.save(name,L)"]
if '--cold' in sys.argv:
    start=next(i for i,x in enumerate(a) if x.startswith('    assets=[['))
    stop=a.index('    T=control_basis(U,ini,bases[0])')
    i=builtin.index('    z0=np.zeros(U.n);Z=np.zeros((len(ts),A.n))')
    j=builtin.index('    trial=control_basis(U,ini,bases[0]);T=None')
    a[start:stop]=builtin[i:j]+['    paid=0']
print('\n'.join(a))
