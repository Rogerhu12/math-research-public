from pathlib import Path
import subprocess,sys
ref='ee1c919d78fcd853b316e0a4645d128f58fb9a76'
source=ref+':.github/workflows/larger-6b811939-free-coupled-shoulder.yml'
work=subprocess.check_output(['git','show',source],text=True)
a=[s[10:] for s in work.split("<<'INLINE_PROGRAM'\n")[1].split('          INLINE_PROGRAM')[0].rstrip().splitlines()]
a[1021:1030]=["    ini,freq,L,peak,n=[","        ((21,14,12),6,49,.71,32),","        ((18,12,13),7,50,.605,30),","        ((25,17,11),5,49,.829,31)][part]","    cfg=(ini[0]*freq,ini[1]*freq,L)","    ts=list(.5*(1.-np.cos(np.pi*np.arange(1,n+1)/n)))","    # Include interstitial phases with known broad residuals as well as high curvature phases.","    ts+=[.015225383132953851,.31640625,.703125,.622,.776,.51953125]","    hybrid(cfg,ini,np.array(sorted(ts)),10,part)"]
a[1000:1001]=["    A,predict=new_base(cfg,setup,peak,7,.173)"]
a[916:920]=["        floor=[5.e-11,6.e-14,7.e-15,3.e-15,2.e-15,2.e-15,2.e-15,2.e-15,2.e-15,3.e-15][it]","        p=[2,2,2,2,2,2.1,2.3,2.55,2.9,3.45][it]","        r0,J0=O.residual(bases[0]+U.real(z0),True)"]
a[899:900]=["    T=control_basis(U,ini,bases[0])"]
a[801:879]=["def hybrid(cfg,ini,ts,budget,part):","    start=time.monotonic()","    print(\"AVAILABLE\",shutil.disk_usage(\".\"),flush=True)","    setup=profile(inputs[0])","    A,predict=new_base(cfg,setup,peak,4,.5)"]
print('\n'.join(a))
