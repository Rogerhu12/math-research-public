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
    [408,431],
    "\ndef loadbody():\n    z=get_file(16543322183,\"ebbae2b69afa2132ad617b2dc6773b6df560281108322727570ef6e013d74f60\").read('coupled-state.npz')\n    assert hashlib.sha256(z).hexdigest()==\"99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6\"\n    with np.load(io.BytesIO(z),allow_pickle=False) as f:\n        x,y,U,V,wt,seam=tuple(np.ascontiguousarray(f[k]) for k in [\"x\",\"y\",\"U\",\"V\",\"wt\",\"seam\"])\n    assert np.min(wt)>.8 and np.max(wt)<4\n    assert np.array_equal(U[1:,0],U[:-1,-1]) and np.array_equal(V[1:,0],V[:-1,-1])\n    assert np.all(U[:,:,0,0,::2,:]==0) and np.all(U[:,:,0,1,1::2,:]==0) and np.all(U[:,:,0,2,::2,:]==0)\n    for Q0 in (U,V):\n        assert np.all(Q0[:,:,:,:,::2,:2]==0) and np.all(Q0[:,:,:,:,1::2,2]==0)\n    return x,y,U,V,wt,seam\ndef angles(n=12):",
    [497,501],
    "        for m in range(26):\n            y=[(1,0)]\n            for h in range(50):\n                z=[(0,0)]*(len(y)+1);sign=1 if h<25+m else -1",
    [505,514],
    "        w=np.array([d/(comb(50,i)*n**50) for i,d in enumerate(D)])\n        for sign in (1,):\n            m=np.arange(26);f=np.array(A).T*(sign**m);g=np.array(B).T*(sign**(m+1))",
    [517,537],
    "    coeff=np.empty((26,deg+1,6,3,26))\n    rx,rxx=map(exact,seam)\n    for t in range(26):\n        for m in range(26):",
    [541,586],
    "    Net(int m,int a=51,int r=6){",
    [587,597],
    "            double w[51][19];",
    [598,618],
    "constexpr double rho=.3308,K=3.022;",
    [619,677],
    "        constexpr double eps=5.e-8;",
    [678,682],
    "            if(!(r.hi()<1.6534*1.6534-1.e-10))return false;",
    [683,730],
    "    if(depth>=18 || s.tries>2400){s.miss++;return;}",
    [731,737],
    "extern \"C\" void apply(double *data,int r,int init,double *out){\n    Net q(26,51,r);\n    copy_n(data,q.data.size(),q.data.begin());\n    State s;\n    visit(q,0,init==1,s);",
    [742,754],
    "    fn.argtypes=[pt,ctypes.c_int,ctypes.c_int,pt];fn.restype=None\n    x,y,U,V,wt,seam=loadbody()\n    arc=angles()\n    results=[]\n    for slab in range(3):\n      for side,(r,pos) in enumerate(((x,U[slab]),(y,V[slab]))):\n        for j in range(part,len(r)-1,4):\n            u,w=finite_radial(r,pos,j,side,V[slab],seam)\n            A=np.empty((26,51,len(w),19))\n            for l,(b,S,T) in enumerate(arc):\n                A[:,:,:,18]=wt[slab,:,None,None]*b[None,:,None]*w[None,None,:]",
    [765,769],
    "                assert np.all(np.isfinite(A)) and np.max(abs(A[:,:,:,:18]))<100. and A[:,:,:,18].min()>1.e-12 and A[:,:,:,18].max()<1.e10\n                a=np.empty(13);fn(A,len(w),int(slab==0),a)\n                results.append([slab,side,j,l,a.tolist()])\n                if a[11]:print('MISSING',results[-1],flush=True)\n            print('PATCH',side,j,round(time.monotonic()-st,2),np.array([v[4] for v in results[-len(arc):]])[:,9:].sum(axis=0).tolist(),flush=True)\n            Path('coupled-progress.json').write_text(json.dumps(results))\n    h=np.array([x[4] for x in results])",
    [776,779],
    "    print('FINISHED_COUPLED',len(h),hashlib.sha256(Path('coupled-report.json').read_bytes()).hexdigest(),flush=True)\nif __name__=='__main__':main()\n"
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
