"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2018/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,360],
    "    q=np.linspace(0,2*np.pi if full else np.pi/2,nq,endpoint=not full)\n    return x,y,q\ndef original(x,y,q,t):",
    [363,373],
    "def raw_fields(x,y,q,t):\n    F,_=original(x,y,q,t)\n    G,_=original(x,y,q+np.pi,t)\n    F=.5*(F+G*np.array([-1.,-1.,1.]))\n    return F,togram(F).reshape(-1,3)\ndef modes(L,h):\n    return range(int(h!=2),len(L),2)\ndef sep(L):\n    n=[sum(L[m].shape[-1] for m in modes(L,h)) for h in range(3)]\n    return [slice(sum(n[:h]),sum(n[:h+1])) for h in range(3)]",
    [373,378],
    "def matrices(x,y,q,L,h,D,K):\n    parts=[]\n    for m in modes(L,h):\n        U,Q=axes(x,y,q,m,h%2,D,K,L[m])\n        parts.append((U[:,:,None,:]*Q[:,None,:,None]).reshape(6,-1,U.shape[-1]))\n    return np.concatenate(parts,axis=-1)\ndef fulljet(x,y,q,L,z,t,D,K):\n    A,g=raw_fields(x,y,q,t)\n    for h,B in enumerate(sep(L)):\n        offset=0\n        for m in modes(L,h):",
    [392,398],
    [452,464],
    "    k=jax.nn.softplus(2200*(r[3:]-2.988))*.19/2200\n    q=.45*first*jax.nn.softplus(4200*(j.linalg.norm(z[0])-1.653))/4200\n    w=.10*jax.nn.softplus(500*(.02-own))/500",
    [467,494],
    "        self.goal=g;self.col=sep(L);self.n=self.col[-1].stop\n        self.I=[matrices(x,y,q,L,h,D,K) for h in range(3)]",
    [496,515],
    "                A[:,:,h]+=(self.I[h]@local[B]).T",
    [516,519],
    "            match=A[0,0]",
    [520,537],
    "            dc=np.concatenate([.52*(match[k]/m)*self.I[k][0,0] for k in range(3)])",
    [538,551],
    "                    A0[:,:,B]=h[ids,:,:,k]@self.I[k][:,ids].transpose(1,0,2)",
    [552,590],
    "    a,s,paid=[[16522367202,\"d8797fe1576b7f2ce6295b57dc593e584dcfb170ce6a85eb4f746adcd15232b3\",88]][prior]",
    [591,599],
    "    old=position_space(d0,m0,k0)\n    out=np.zeros((len(ins),sep(L)[-1].stop))\n    for f,(a,b) in enumerate(zip(divisions(old),sep(L))):",
    [605,608],
    "            if m in modes(L,f):\n                c=R@w[:,ia:ia+R.shape[1]].T\n                h=np.zeros((D+1+K,len(ins)))\n                h[:d0+1]=c[:d0+1];h[D+1:D+1+k0]=c[d0+1:]\n                z=np.linalg.lstsq(S,h,rcond=1.e-12)[0]\n                assert np.max(abs(S@z-h))<5.e-10\n                out[:,ib:ib+S.shape[1]]=z.T\n                ib+=S.shape[1]\n            ia+=R.shape[1]",
    [615,695],
    "        (20,18,10,45,27,29,9,153,.000019,0.,0,6),\n        (27,20,10,57,28,32,10,122,.000015,0.,0,6),\n        (23,26,11,49,32,39,9,138,.000020,0.,0,6),\n        (21,19,10,46,29,29,13,118,.000010,0.,0,6)][part]",
    [699,710],
    "    for eps in (1e-7,1e-8,1.e-9):",
    [711,714],
    "    if min(max(c[1:]) for c in checks)>1e-5:raise ArithmeticError('differential')",
    [715,748]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
