"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2106/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,544],
    "def seed(L,D,K,ts):\n    from scipy.interpolate import BarycentricInterpolator\n    a,s,paid=[16539471788,\"3b557c5ad81404635f5dda00b078f72cef66bd8ea7a102839497063e0d167053\",11]\n    archive=get_file(a,s)\n    with np.load(io.BytesIO(archive.read('coupled-state.npz')),allow_pickle=False) as data:\n        assert data['paid']==paid and len(data['ts'])==22 and int(data['npar'])==10\n        ins=data['ts'];vec=data['controls'];w=vec[:-10].reshape(len(ins),-1);d0,m0,k0,*_=data['config']\n        b=denominator([0.,1.],vec[-10:])[2]\n    for j0 in range(len(b),npar+1):\n        t=np.arange(1,j0)/j0\n        b=np.r_[b[0],t*b[:-1]+(1-t)*b[1:],b[-1]]\n    assert np.max(abs(np.log(b)))<3.\n    p=vec[-10:]\n    def lift(W):\n        assert np.max(abs(ts-ins))<1.e-14\n        vals=W\n        return np.r_[vals.ravel(),p]\n    old=position_space(d0,m0,k0)\n    out=np.zeros((len(ins),sep(L)[-1].stop))\n    for f,(a,b) in enumerate(zip(sep(old),sep(L))):\n        ia=a.start;ib=b.start\n        for m in modes(old,f):\n            R=old[m];S=L[m]\n            if m in modes(L,f):\n                c=R@w[:,ia:ia+R.shape[1]].T\n                h=np.zeros((D+1+K,len(ins)))\n                h[:d0+1]=c[:d0+1];h[D+1:D+1+k0]=c[d0+1:]\n                z=np.linalg.lstsq(S,h,rcond=1.e-12)[0]\n                assert np.max(abs(S@z-h))<5.e-10\n                out[:,ib:ib+S.shape[1]]=z.T\n                ib+=S.shape[1]\n            ia+=R.shape[1]\n    return lift(out)",
    [544,547],
    "    npar=10;n=21;nt=42\n    D,M,K,nx,ny,nq,k,eps,limit=[\n        (31,29,16,65,44,48,6,2.8e-7,12),\n        (35,31,19,72,49,52,5,1.4e-7,12),\n        (30,27,15,64,45,46,10,1.8e-7,13)][part]\n    L=position_space(D,M,K);cols=sep(L);N=cols[-1].stop\n    def grid(m):return .5*(1-np.cos(np.arange(m+1)*np.pi/m))\n    ts=grid(n);v=seed(L,D,K,ts)\n    B=interpolation(ts,v);den=v[-10:]\n    def basis(t):\n        x=np.arccos(np.clip(1-2*np.atleast_1d(t),-1.,1.))[:,None]\n        return (np.cos(np.arange(1,k+1)*x)-1)/denominator(t,den)[0][:,None]\n    def original(t):return np.stack([B(x) for x in t])\n    x,y,q=grids(nx,ny,nq)",
    [564,567],
    "    phase=grid(nt)[1:]\n    W=basis(phase)",
    [571,576],
    "    baseline=np.stack([jets(t,B(t)) for t in phase])\n    b=I[0][0,0].copy();pivot=np.argmax(abs(b))\n    ratio=b/b[pivot]\n    def project(z):\n        out=z.copy()\n        out[:,pivot]-=z[:,cols[0]]@ratio\n        return out\n    I[0]-=I[0][:,:,pivot,None]*ratio[None,None,:]\n    I[0][:,:,pivot]=0.\n    scale=1/np.sqrt(len(goal))\n    print('CONFIG',n,k,nt,eps,nx,ny,nq,N,len(phase),flush=True)",
    [578,583],
    "        for P,c,w in zip(baseline,W@delta,W):\n            Y=P.copy()\n            for j in range(3):Y[:,:,j]+=(I[j]@c[cols[j]]).T\n            Y=Y.reshape(-1,18)",
    [585,605],
    "        t=ts\n        return t,np.r_[(original(t)+basis(t)@project(z)).ravel(),den]\n    hist=[];mu=2.e-10;z=np.zeros((k,N));start=time.monotonic()\n    def save():\n        t,w=expand(z)\n        np.savez_compressed('coupled-state.npz',ts=t,controls=w,config=[D,M,K,nx,ny,nq],npar=npar,paid=len(hist),correction=project(z))",
    [611,619],
    "            for step in [1.e-9,1.e-10,1.e-11]:",
    [620,626],
    "            assert min(max(a) for a in tests)<5.e-5",
    [627,645],
    "        print('FIXED_REFERENCE',it,ok,cost,mu,trial,time.monotonic()-start,flush=True)",
    [646,651],
    "    print('ANCHOR_DIFF',np.max(abs(project(z)[:,cols[0]]@b)),flush=True)\n    assert gaps[0]<1.e-12 and np.max(abs(project(z)[:,cols[0]]@b))<1.e-12\n    final=validation(w,L,D,K,t,171,87,408,8*n+1)\n    bound=check_time(w,L,D,K,t,171,87,408)",
    [654,657]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
