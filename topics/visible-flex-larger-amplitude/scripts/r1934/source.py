"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r1922/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,299],
    "    return jax.nn.softplus(200*j.array([.5*(tr+delta)-2.921,.5*(-tr+delta)-2.921]))/200",
    [300,317],
    "class Fine:\n    def __init__(self,x,q):\n        nx=len(x);n=len(q);xx=2*x/X-1\n        fine=-np.cos(np.linspace(0,np.pi,3*(nx-1)+1))\n        angle=np.linspace(0,np.pi,3*n+1)\n        im=np.linalg.inv(np.polynomial.chebyshev.chebvander(xx,nx-1))\n        self.A=np.polynomial.chebyshev.chebvander(fine,nx-1)@im\n        self.B=np.stack([Chebyshev.basis(i).deriv()(fine)*2/X for i in range(nx)],axis=1)@im\n        m=np.arange(n);l=m+1;Q=angle[:,None];q=q[:,None]\n        E=np.linalg.inv(np.cos(m*q));O=np.linalg.inv(np.sin(l*q))\n        self.ec=np.cos(m*Q)@E;self.oc=np.sin(l*Q)@O\n        self.ed=(-m*np.sin(m*Q))@E;self.od=(l*np.cos(l*Q))@O\n        self.nx=nx;self.n=n;self.size=len(fine)*len(angle)\n        self.which=[(self.A,self.ec,self.oc),(self.A,self.oc,self.ec),\n                    (self.B,self.ec,self.oc),(self.A,self.ed,self.od),(self.A,self.od,self.ed)]\n    def fields(self,H,V):\n        out=np.empty((self.size,15))\n        for i,(A,E,O) in enumerate(self.which):\n            b=(V if i in (1,4) else H).reshape(self.nx,self.n,3)\n            for k in range(3):\n                out[:,3*i+k]=(A@b[:,:,k]@(O if k==1 else E).T).ravel()\n        return out\n    def row(self,bar,H,V):\n        # Adjoint contraction on active fine-grid positions. The interpolation of\n        # the differentiated column is identical to differentiating the interpolant.\n        J=np.zeros((len(bar),2,H.shape[-1]))\n        active=np.flatnonzero(np.max(abs(bar),axis=(1,2))>1e-14)\n        for k0 in range(0,len(active),128):\n            ids=active[k0:k0+128]\n            ix,iq=np.divmod(ids,self.ec.shape[0])\n            G=bar[ids]\n            z=np.zeros((len(ids),2,H.shape[-1]))\n            for kind,src,which in [(0,H,(0,2,3)),(1,V,(1,4))]:\n                pack=np.zeros((len(ids),2,self.nx*self.n,3))\n                for i in which:\n                    A,E,O=self.which[i]\n                    ev=(A[ix,:,None]*E[iq,None,:]).reshape(len(ids),-1)\n                    od=(A[ix,:,None]*O[iq,None,:]).reshape(len(ids),-1)\n                    for k in range(3):\n                        pack[:,:,:,k]+=G[:,:,3*i+k,None]*(od if k==1 else ev)[:,None,:]\n                z+=(pack.reshape(2*len(ids),-1)@src.reshape(-1,H.shape[-1])).reshape(z.shape)\n            J[ids]=z\n        return J",
    [316,331],
    "        self.fine=Fine(self.x,self.q)",
    [332,371],
    "        rr=np.asarray(phys(lhs,G))\n        weight=np.sqrt(1+(rr/.00035)**2)\n        if normal:J=J*(2*weight-1/weight)[:,:,None]\n        term(rr*weight,J,self.scale[0],sl)",
    [372,376],
    "        R2=self.fine.fields(H,R)\n        cost=np.asarray(kp(R2,np.zeros((len(R2),1))))\n        if normal:\n            ka=np.asarray(kpD(R2,np.zeros((len(R2),1))))\n            dH=np.asarray(hJac(fields,G))@self.Z\n            dR=np.asarray(waistD(fields,G))@self.Z+v[:,None,None]*dC\n            J=self.fine.row(ka,dH,dR)\n            del dH,dR\n        term(cost,J,.18/np.sqrt(len(R2)),sl)\n        del J\n        J=None",
    [392,503],
    "    reg=[.012,.01,.006,.004][index]\n    radii=[float(np.linalg.norm(item[0][0,0])) for item in geometry(np.array([0.]),np.array([0.]))]\n    mark=(1-phase)*radii[0]+phase*radii[1]\n    cfg,fit,limit=(((19,18,17,9,1),(44,63,25,1),25) if index!=3 else ((27,24,21,11,1),(53,81,31,1),30))",
    [507,511],
    "    which,sha,paid=[[16511053441,\"8f90aaeaf9c083508860077490af7a183ccd1d34501a03e14082ec6925b32be8\",21],[16511490810,\"6070f956eeff174fe5b2798dec84245ad93bf855ca6184aa47745624871484fc\",21],[16510138946,\"33161343e51231b2d14e049df7496ea3f5c8a125036cfe693e782f99de57c628\",21],[16511795575,\"6e08b5fc3e7d3f1096f714c7a3be5aaf4da069b455e1748df13c443126d9949b\",25]][index]",
    [512,528],
    "    pin0=integrated(z,cfg,117,304,[phase])[0]\n    print('PRIOR_PHYSICAL_BARRIER',json.dumps(pin0),flush=True)",
    [530,535],
    "    damping=.0000003;history=[]",
    [536,582],
    "    grid=(141,384) if index!=3 else (161,448)",
    [583,593]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
