"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2042/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
src+="\n"+(base.parent.parent/"r2046/enclose.py").read_text()
a=src.split("\n")
edit=[
    [0,408],
    [700,724],
    "    # The finite object has quintic positions. Every knot stores common position,\n    # radial derivative and second derivative in the physical radius.\n    a,s,paid=[16522564566,\"e572ac868fe406e6b76b36a62458e3f48b496d7c6a77046eefe04f2f3783e916\",118]\n    archive=get_file(a,s)\n    with np.load(io.BytesIO(archive.read('coupled-state.npz')),allow_pickle=False) as data:\n        assert data['paid']==paid\n        ts=data['ts'];vec=data['controls'];D,M,K,*_=data['config']\n        npar=int(data['npar'])\n        w=vec[:-npar].reshape(len(ts),-1);p=vec[-npar:]\n    nx,ny=216,120\n    # End-biased cells also keep a positive lower limit on knot spacing.\n    def points(n,r):\n        v=np.linspace(0.,1.,n+1)\n        return (v-.58*np.sin(2*np.pi*v)/(2*np.pi))*r\n    x=points(nx,X);y=points(ny,1.)\n    L=position_space(D,M,K)\n    q=2*np.pi*np.arange(64)/64\n    raw=[]\n    for t,z in zip(ts,w):\n        A,_=fulljet(x,y,q,L,z,t,D,K)\n        B=np.fft.rfft(A[:,:,[0,1,3]],axis=1)[:,:M+1]/len(q)\n        C=B.real.copy();C[...,1]=-B[...,1].imag;C[:,1:]*=2;C[:,0,:,1]=0\n        raw.append(C.transpose(0,2,1,3))\n    Z=np.array(raw)\n    U=Z[:,:nx+1].copy();V=Z[:,nx+1:].copy()\n    U[:,0,0,::2]=0;U[:,0,2,::2]=0;U[:,0,1,1::2]=0\n    for l in range(3):\n        for m in range(M+1):\n            if l<m or (l-m)%2:V[:,0,l,m]=0\n    u,up,*_=geom.state(1.);rx=-u*geom.R;rxx=(u*u-up)*geom.R\n    U[:,-1,0]=V[:,-1,0];U[:,-1,1]=rx*V[:,-1,1];U[:,-1,2]=rx**2*V[:,-1,2]+rxx*V[:,-1,1]\n    change=np.max(abs(np.concatenate((U,V),axis=1)-Z),axis=(0,1,3,4))\n    y=y*geom.R\n    seam=np.array([rx,rxx])\n    print('DEFECT',change.tolist(),flush=True)\n    u,v=U,V\n    for J in (u,v):\n        J[:,:,:,::2,:2]=0\n        J[:,:,:,1::2,2]=0\n    assert len(ts)==13 and len(p)==6 and ts[0]==0 and ts[-1]==1",
    [730,733],
    "    L=np.linalg.solve(basis(12),np.diag(d))",
    [734,737],
    "        Z=((L/weights[:,None])@P.reshape(13,-1)).reshape(P.shape)",
    [738,746],
    "            j=np.arange(20)*a",
    [747,759],
    "        for m in range(20):\n            y=[(1,0)]\n            for h in range(38):\n                z=[(0,0)]*(len(y)+1);sign=1 if h<19+m else -1",
    [763,772],
    "        w=np.array([d/(comb(38,i)*n**38) for i,d in enumerate(D)])\n        for sign in (1,):\n            m=np.arange(20);f=np.array(A).T*(sign**m);g=np.array(B).T*(sign**(m+1))",
    [775,789],
    "def finite_radial(grid,body,j,disk,V,seam):",
    [790,795],
    "    coeff=np.empty((13,deg+1,6,3,20))\n    rx,rxx=map(exact,seam)\n    for t in range(13):\n        for m in range(20):",
    [799,844],
    "    Net(int m,int a=39,int r=6){",
    [845,855],
    "            double w[39][19];",
    [856,876],
    "constexpr double rho=.3312,K=3.019;",
    [877,935],
    "        constexpr double eps=4.e-8;",
    [936,940],
    "            if(!(r.hi()<1.6556*1.6556-1.e-10))return false;",
    [941,988],
    "    if(depth>=18 || s.tries>3200){s.miss++;return;}",
    [989,996],
    "    Net q(13,39,r);",
    [997,1018],
    "        for j in range(len(r)-1):\n            u,w=finite_radial(r,pos,j,side,V,seam)\n            A=np.empty((13,39,len(w),19))",
    [1021,1040]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
