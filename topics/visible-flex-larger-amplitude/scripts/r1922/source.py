"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r1910/material.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,290],
    "def dh(y,g):return cartesian(y,g)[1]\ndef actual_barrier(z,g):\n    a,b,c,d,e=z.reshape(5,3)\n    U=j.cross(b,a)\n    J=j.dot(U,U)\n    u=U/j.sqrt(J)\n    k=j.dot(u,c);m=j.dot(u,d);n=j.dot(u,e)\n    tr=(k*j.dot(b,b)+n*j.dot(a,a)-2*m*j.dot(a,b))/J\n    delta=j.sqrt(j.maximum(tr*tr-4*(k*n-m*m)/J,1e-20))\n    return jax.nn.softplus(200*j.array([.5*(tr+delta)-2.944,.5*(-tr+delta)-2.944]))/200\nhfun,hJac=pairs(dh)\nkp,kpD=pairs(actual_barrier)\ndef angle_ops(q):\n    n=len(q);m=np.arange(n);l=m+1\n    Q=q[:,None]\n    EC=-m*np.sin(m*Q)@np.linalg.inv(np.cos(m*Q))\n    OC=l*np.cos(l*Q)@np.linalg.inv(np.sin(l*Q))\n    return EC,OC\ndef dq(a,W,odd):\n    nc,n=W[0].shape\n    shape=a.shape\n    v=a.reshape(-1,n,3,int(a.size//(3*len(a))))\n    z=np.empty_like(v)\n    for k in range(3):\n        z[:,:,k,:]=W[int(odd!=(k==1))]@v[:,:,k,:]\n    return z.reshape(shape)",
    [289,303],
    "        self.Dx=np.stack([Chebyshev.basis(i).deriv()(signs)*2/X for i in range(nx)],axis=1)@np.linalg.inv(M)\n        self.Dq=angle_ops(self.q)",
    [303,343],
    "        # The principal radii are constrained on the reconstruction, including the\n        # derivatives of the accumulated closure correction.\n        H=np.asarray(hfun(fields,G))\n        R=np.asarray(waist(fields,G))+v[:,None]*C\n        R2=np.column_stack([H,R,integrate_sum(self.Dx,H),dq(H,self.Dq,False),dq(R,self.Dq,True)])\n        cost=np.asarray(kp(R2,G))\n        if normal:\n            ka=np.asarray(kpD(R2,G))\n            active=np.max(np.abs(ka),axis=(1,2))>1e-14\n            J=np.zeros((len(cost),2,self.nf))\n            if np.any(active):\n                dH=np.asarray(hJac(fields,G))@self.Z\n                dR=np.asarray(waistD(fields,G))@self.Z+v[:,None,None]*dC\n                z=ka[active]\n                J[active]=z[:,:,:3]@dH[active]+z[:,:,3:6]@dR[active]\n                J[active]+=z[:,:,6:9]@integrate_sum(self.Dx,dH)[active]\n                J[active]+=z[:,:,9:12]@dq(dH,self.Dq,False)[active]\n                J[active]+=z[:,:,12:15]@dq(dR,self.Dq,True)[active]\n                del dH,dR\n        term(cost,J,.064*self.scale[0],sl)",
    [343,436],
    "        peaks=[]\n        for Dfield in [errors[:,:,1],errors[:,:,2],kap]:\n            i,j0=np.unravel_index(np.argmax(abs(Dfield)),Dfield.shape)\n            peaks.append([float(xx[i]),float(q[j0]),float(Dfield[i,j0])])\n        output['mixedAngularCurvaturePeaks']=peaks",
    [436,449],
    "    reg=[.03,.018,.01,.004][index]\n    radii=[float(np.linalg.norm(item[0][0,0])) for item in geometry(np.array([0.]),np.array([0.]))]\n    mark=(1-phase)*radii[0]+phase*radii[1]\n    cfg,fit,limit=(((19,18,17,9,1),(40,60,24,1),21) if index!=3 else ((27,24,21,11,1),(52,76,30,1),25))",
    [453,457],
    "    which,sha,paid=[[16510901521,\"e9894492a6e7f35d38f63b13595d533e5b7a3e135e53c73ac9eea80d2ee34975\",30],[16510702387,\"ed1f42a50a51c713567760c3958cb077c74472f4f8a632ed193c6fa8c9d5a413\",30],[16509821835,\"c72269e81b4998e85c4a74c652c32f033a75c1f540824034460a875e70a4a5df\",30],[16509747001,\"74ba46d446d4cdc6661387fbbc7c3ac049001b90a4336b67d85e176187e721ec\",28]][index]",
    [458,474],
    "    pin0=integrated(z,cfg,103,288,[phase])[0]\n    print('PRIOR_FORCED_CHORD',json.dumps(pin0),flush=True)",
    [476,481],
    "    damping=.000001;history=[]",
    [482,528],
    "    grid=(121,352) if index!=3 else (137,416)\n    cart=integrated(z,cfg,*grid,np.array([0.,phase,1.]))\n    for label,field in [('physicalMixed',1),('physicalAngle',2)]:\n        print('RECONSTRUCTED_PEAK',label,cart[1]['gram'][field])",
    [530,537]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
