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
    "\ndef loadbody():\n    a,s,_=[16525856326,\"1aa57e33078bff564783240c0984ae06400d641ffe00ebb2ace451dcd38a1cc3\",2688]\n    z=get_file(a,s).read(\"coupled-state.npz\")\n    assert hashlib.sha256(z).hexdigest()==\"b15a16bfebabcf4e832f907b206fd016a4f6b299226161e4e41b3543c21befba\"\n    with np.load(io.BytesIO(z),allow_pickle=False) as f:\n        return tuple(np.ascontiguousarray(f[k]) for k in [\"x\",\"y\",\"U\",\"V\",\"wt\",\"seam\"])",
    [496,618],
    "constexpr double rho=.3312;double K=3.0252;double peak;",
    [619,730],
    "    if(depth>=18 || s.tries>3500){\n        for(int i:{0,Q.len[0]-1})for(int j:{0,Q.len[1]-1})for(int k:{0,Q.len[2]-1}){\n            const double*p=Q[i*Q.stride[0]+j*Q.stride[1]+k];\n            V a=pos(p,1),b=pos(p,2),n=cross(a,b);\n            double d=sq(n);n=n*(1/sqrt(d));\n            double A=dot(n,pos(p,3)),B=dot(n,pos(p,4)),C=dot(n,pos(p,5));\n            double H=.5*(A*sq(b)-2*B*dot(a,b)+C*sq(a))/d;\n            peak=max(peak,abs(H)+sqrt(max(0.,H*H-(A*C-B*B)/d)));\n        }\n        s.miss++;return;\n    }",
    [731,737],
    "extern \"C\" void apply(double *data,int r,double *out,double bound){\n    K=bound;peak=0;",
    [738,743],
    "    copy_n(s.m,13,out);out[13]=peak;",
    [744,748],
    "\ndef radius(A,lev=0):\n    R=np.linalg.norm(A[:,:,:3],axis=-1).max()\n    if R<1.65275-4.e-7 or lev==14:return (R,lev,1)\n    vertical=np.linalg.norm(A[0,:,:3]-A[-1,:,:3],axis=-1).max()\n    radial=np.linalg.norm(A[:,0,:3]-A[:,-1,:3],axis=-1).max()\n    axis=int(vertical<radial)\n    Q=A.swapaxes(axis,0).copy()\n    L=np.empty_like(Q);R=np.empty_like(Q)\n    for j in range(len(Q)):\n        L[j]=Q[0];R[-j-1]=Q[-1]\n        if len(Q)==1:break\n        a,b=Q[:-1,:,18:],Q[1:,:,18:]\n        new=(a*Q[:-1]+b*Q[1:])/(a+b)\n        new[:,:,18:]=(a+b)/2;Q=new\n    x=radius(L,lev+1);y=radius(R,lev+1)\n    return (max(x[0],y[0]),max(x[1],y[1]),x[2]+y[2])",
    [747,754],
    "    fn.argtypes=[pt,ctypes.c_int,pt,ctypes.c_double];fn.restype=None\n    x,y,U,V,wt,seam=loadbody()\n    radii=[]",
    [757,770],
    "                value=radius(A[0])\n                radii.append([side,j,l,*value])\n                if side and 113<=j<=115 and l==2:\n                    for bound in [3.0252,3.036,3.12]:\n                        a=np.empty(14);fn(A,len(w),a,bound)\n                        results.append([side,j,l,bound,a.tolist()])\n                        print('LOCAL',results[-1],flush=True)\n                        if a[11]==0:break\n    print(\"INITIAL\",max(radii,key=lambda x:x[3]),max(x[4] for x in radii),sum(x[5] for x in radii),flush=True)\n    path=Path(\"coupled-report.json\")\n    path.write_text(json.dumps(dict(bounds=results,radii=radii)))\n    print('FINISHED_COUPLED',len(radii),hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)\nif __name__=='__main__':main()\n"
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
