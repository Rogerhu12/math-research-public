"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r1942/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,295],
    "            X[:,:,k%3]+=(self.I[k%2]@z[B]).T\n        a=.5*(X[0,0]-X[len(self.q)//2,0]);t=np.linalg.norm(a)",
    [297,308],
    "                A[:,:,B]=h[ids,:,:,k%3]@self.I[k%2][1:,ids,:].transpose(1,0,2)",
    [309,312],
    "        chord=np.concatenate([.375*(a[k%3]/t)*(self.I[k%2][0,0]-self.I[k%2][0,len(self.q)//2]) for k in range(6)])",
    [313,387],
    "def all_cols(L):\n    total=sum(B.shape[-1] for B in L); odd=total-L[0].shape[-1];a=0;out=[]\n    for h in range(6):\n        b=a+(odd if h%2 else total)\n        out.append(slice(a,b));a=b\n    return out\ndef seed_both(part,L,t,D,K,amplitude):\n    i=part if part<3 else 0\n    arc,sha,paid=[[16512658943,\"ce7984a2b3c99f7e80507f3d4353e43fafe32d5ba2b680818f497836461358ed\",48],[16514915185,\"efde8228b4e16ef25d0a6e4b0ba93e0661fb7f55d67398a62d9e35a24b41dadc\",48],[16512793973,\"cff96db660ad4c9cd02e1d09710fe0782e4dd785ba25c19ab161b86c7a447ba5\",48],[16514741827,\"db22df7de12652d15244b1f8be5c3a8bcec700897de0b7d3d1206e6ab71b9df6\",55]][i]\n    obj=get_file(arc,sha)\n    with np.load(io.BytesIO(obj.read('coupled-state.npz')),allow_pickle=False) as a:\n        assert a['paid']==paid and a['phase']==t and tuple(a['config'][:3])==(D,len(L)-1,K)\n        base=a['controls'].copy()\n    col=all_cols(L)\n    assert col[2].stop==len(base)\n    z=np.zeros(col[-1].stop);z[:len(base)]=base\n    x,y,q=grids(47,26,72,True)\n    angle=np.pi/4\n    co,si=np.cos(angle),np.sin(angle)\n    R=np.array([[co,si,0],[-si,co,0],[0,0,1.]])\n    H=raw_fields(x,y,q-angle,0.)[0]@R\n    J=H[:,(-np.arange(len(q)))%len(q),:,:]*np.array([1.,-1.,1.])*np.array([1,1,-1,1,-1,1])[None,None,:,None]\n    C=amplitude*np.sqrt(t*(1-t))*(H-J)\n    weight=np.array([1.,1.,1.,.001,.001,.001])[:,None,None]\n    for sine,indices in [(True,[3,5]),(False,[4])]:\n        mat=matrices(x,y,q,L,sine,D,K)\n        w=mat.shape[-1]\n        rhs=C.reshape(-1,6,3)[:,:,[h%3 for h in indices]].transpose(1,0,2)\n        c=np.linalg.lstsq((weight*mat).reshape(-1,w),(rhs*weight).reshape(-1,len(indices)),rcond=1e-12)[0]\n        for j0,h in enumerate(indices):z[col[h]]=c[:,j0]\n        del mat\n    return z\ndef fulljet(x,y,q,L,z,t,D,K):\n    A,g=raw_fields(x,y,q,t)\n    for h,B in enumerate(all_cols(L)):",
    [390,395],
    "            A[:,:,:,h%3]+=(P[:,:,None]*Q[:,None,:]).transpose(1,2,0)",
    [396,419],
    "        self.x,y,self.q=grids(nx,ny,nq,True)",
    [420,423],
    "        self.col=all_cols(L)",
    [424,449],
    "    Jref=J[:,(-np.arange(nq))%nq,:,:]*np.array([1.,-1.,1.])*np.array([1,1,-1,1,-1,1])[None,None,:,None]\n    res['broken']=float(np.max(abs(J[:,:,0]-Jref[:,:,0])))\n    res['markRadii']=[float(np.linalg.norm(P[0,i])) for i in range(0,nq//2,nq//8)]\n    res['radiusDifference']=res['markRadii'][1]-res['markRadii'][3]",
    [449,456],
    "    D,M,K,nx,ny,nq,limit,amplitude=[\n        (22,18,7,45,22,84,70,1.),(22,18,7,45,22,84,65,.7),\n        (22,18,7,45,22,84,60,.4),(22,18,7,45,22,84,70,.12)][part]\n    scale=.00075",
    [459,462],
    "    z=seed_both(part,L,phase,D,K,amplitude)\n    initial=audit(z,L,phase,D,K,93,52,232)",
    [464,473],
    "    init=dict(phase=phase,amplitude=amplitude,mark=mark,D=D,M=M,K=K,ny=ny,nx=nx,nq=nq,limit=limit,scale=scale)",
    [474,504]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
