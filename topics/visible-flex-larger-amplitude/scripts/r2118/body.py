"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2074/body.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,434],
    "    a,s,paid=[16542516638,\"01ca850c9becbb2404e0fb1a60b9b78c6aab1ad6863d1c5bc3e9271225ea57cd\",12]",
    [435,441],
    "    nx,ny=352,224",
    [442,471],
    "    assert (D,M,K)==(26,25,14) and len(ts)==26 and len(p)==10 and ts[0]==0 and ts[-1]==1\n    # Only the resulting dyadics define the body. Keep identical junction rows.\n    import mpmath as mp\n    mp.mp.dps=70\n    knots=[0.,.25,.75,1.]\n    n=len(ts)-1\n    def bez(d,t):\n        return [mp.mpf(comb(d,i))*t**i*(1-t)**(d-i) for i in range(d+1)]\n    nodes=[mp.mpf(float(t)) for t in ts]\n    P=mp.matrix([bez(n,t) for t in nodes])\n    b=mp.matrix([mp.mpf(float(k)) for k in np.r_[1.,np.exp(3*np.tanh(p))]])\n    d=mp.matrix([bez(10,t) for t in nodes])*b\n    left=P**-1\n    right=left*mp.diag(d)\n    rows=[];weights=[]\n    for l,r in zip(knots,knots[1:]):\n        S=mp.matrix([bez(n,l+(r-l)*t) for t in nodes])\n        T=left*S*right\n        wt=T*mp.matrix([1]*len(nodes))\n        J=mp.diag([1/w for w in wt])*T\n        T0=np.array(J.tolist(),dtype=np.float64)\n        W=np.array(list(wt),dtype=np.float64)\n        if rows:\n            T0[0]=rows[-1][-1];W[0]=weights[-1][-1]\n        rows.append(T0);weights.append(W)\n    weights=np.array(weights);rows=np.array(rows)\n    rows[0,0]=np.eye(len(nodes))[0];rows[-1,-1]=np.eye(len(nodes))[-1]\n    assert np.min(weights)>.5 and np.max(weights)<5\n    def move(P):\n        Z=(rows@P.reshape(len(ts),-1)).reshape((len(rows),)+P.shape)\n        Z[0,0]=P[0];Z[-1,-1]=P[-1]\n        Z[1:,0]=Z[:-1,-1].copy()\n        return Z\n    U,V=move(u),move(v)\n    U[:,:,0,0,::2]=0;U[:,:,0,2,::2]=0;U[:,:,0,1,1::2]=0\n    for A in (U,V):\n        assert np.all(A[1:,0]==A[:-1,-1])\n        assert not np.any(A[:,:,:,:,0,1])\n        assert not np.any(A[:,:,:,:,::2,:2]) and not np.any(A[:,:,:,:,1::2,2])\n    print(\"TRANSFER\",np.max(abs(rows)),np.min(weights),np.max(weights),flush=True)\n    return x,y,U,V,weights,seam\n\ndef main():\n    x,y,U,V,wt,seam=prepare()\n    np.savez_compressed(\"coupled-state.npz\",x=x,y=y,U=U,V=V,wt=wt,seam=seam)\n    def sq(row,a):\n        j=[1,0,-1,0]\n        return sum(sum(exact(row[m,k])*j[(m*a-int(k==1))%4] for m in range(26))**2 for k in range(3))\n    A=sq(U[0,0,0,0],0);B=sq(U[-1,-1,0,0],0)\n    k,D=max([(i,sq(row,1)) for i,row in enumerate(U[-1,-1,:-1,0])],key=lambda x:x[1])\n    print(\"WITNESS\",dec(A),dec(B),k,dec(D),flush=True)\n    assert A>Q(13751,10000)**2 and B<Q(7102,10000)**2 and D>Q(172,100)**2\n    print(\"FINISHED_COUPLED\",len(x)+len(y)-2,hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)\nif __name__=='__main__':main()"
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
