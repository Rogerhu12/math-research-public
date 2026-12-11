"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r1950/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,486],
    "        from scipy.interpolate import BarycentricInterpolator\n        count=len(self.ts); tfit=.5*(1-np.cos(np.linspace(0,np.pi,2*count-1)))\n        weights=BarycentricInterpolator(self.ts,np.eye(count),axis=0)(tfit)\n        mat=z.reshape(count,N)\n        for a,(t,ww) in enumerate(zip(tfit,weights)):\n            local=ww@mat\n            A=self.aa+t*self.ab\n            for h,B in enumerate(self.col):\n                A[:,:,h]+=(self.I[h%2]@local[B]).T",
    [491,510],
    "            gr=.64*(m-target)*dc;Acur=np.outer(dc,dc)\n            cross=np.zeros((N,N))",
    [511,521],
    "                    Acur+=G.T@G\n                    gr+=G.T@(F[ids,3:].ravel()[keep]*cf)",
    [523,527],
    "                    gr+=GA.T@rhs;grad[:N]+=GB.T@rhs\n                    Acur+=GA.T@GA;J[:N,:N]+=GB.T@GB\n                    cross+=GA.T@GB\n            for i,c0 in enumerate(ww):\n                if abs(c0)<1e-15:continue\n                b=slice(i*N,(i+1)*N);grad[b]+=c0*gr\n                for j0 in range(i+1):\n                    k=c0*ww[j0]\n                    if abs(k)>1e-16:J[b,j0*N:(j0+1)*N]+=k*Acur\n                if a:\n                    J[b,:N]+=c0*cross\n                    if not i:J[:N,:N]+=c0*cross.T\n        if normal:\n            for i in range(1,count):\n                J[:i*N,i*N:(i+1)*N]=J[i*N:(i+1)*N,:i*N].T",
    [531,534],
    "    from scipy.interpolate import BarycentricInterpolator\n    a,s,paid=[16516035349,\"5ef1c60f44d3e478e7f952c6c9ef47d75b07a1a78c9867fa15a2a9ead177bec0\",72]\n    archive=get_file(a,s)\n    with np.load(io.BytesIO(archive.read('coupled-state.npz')),allow_pickle=False) as data:\n        assert data['paid']==paid and len(data['ts'])==5\n        ins=data['ts'];w=data['controls'].reshape(len(ins),-1);d0,m0,k0,*_=data['config']\n    if (d0,m0,k0)==(D,len(L)-1,K):\n        return BarycentricInterpolator(ins,w,axis=0)(ts).ravel()\n    # Transfer each of the actual maps by exact polynomial inclusion.\n    old=position_space(d0,m0,k0)\n    out=np.zeros((len(ins),divisions(L)[-1].stop))\n    for f,(a,b) in enumerate(zip(divisions(old),divisions(L))):\n        ia=a.start;ib=b.start\n        for m in range(f%2,len(old)):\n            R=old[m];S=L[m]\n            c=R@w[:,ia:ia+R.shape[1]].T\n            h=np.zeros((D+1+K,len(ins)))\n            h[:d0+1]=c[:d0+1];h[D+1:D+1+k0]=c[d0+1:]\n            z=np.linalg.lstsq(S,h,rcond=1.e-12)[0]\n            assert np.max(abs(S@z-h))<5.e-10\n            out[:,ib:ib+S.shape[1]]=z.T\n            ia+=R.shape[1];ib+=S.shape[1]\n    return BarycentricInterpolator(ins,out,axis=0)(ts).ravel()",
    [556,583],
    "        (14,11,5,31,17,39,7,36),(14,11,5,31,17,39,10,40),\n        (17,14,6,37,19,45,7,36)][part]\n    epsGram=.00085\n    ts=.5*(1-np.cos(np.linspace(0,np.pi,nt)))",
    [587,632]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
