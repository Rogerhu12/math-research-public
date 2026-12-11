"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r1998/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,464],
    "    k=jax.nn.softplus(460*(r[3:]-2.973))*.19/460\n    q=.45*first*jax.nn.softplus(760*(j.linalg.norm(z[0])-1.654))/760\n    w=.10*jax.nn.softplus(160*(.02-own))/160\n    det=j.linalg.norm(j.cross(z[2],z[1]))/j.sqrt(g0[0]*g0[2]-g0[1]**2)\n    a=.4*jax.nn.softplus(120*(.51-j.array([1+r[0],1+r[2],det])))/120",
    [468,520],
    "            if a==0:m0=m\n            relation=m0-m-.665\n            if a==len(tfit)-1:R.append(np.array([.52*relation]))\n            if a==0:\n                base=F[:,:3]\n                E0=1+base[:,0];G0=1+base[:,2]\n                scale=np.stack([E0,np.sqrt(E0*G0),G0],axis=-1)\n                if normal:Q0=np.empty((len(F),3,N))\n            else:\n                v=(F[:,:3]-base)/scale",
    [528,534],
    "            dc=np.concatenate([.26*(match[k]/m)*(self.I[k%2][0,0]-self.I[k%2][0,self.nq-1]) for k in range(3)])\n            if a==0:d0=dc\n            gr=np.zeros(N);Acur=np.zeros((N,N))\n            if a==len(tfit)-1:\n                # Only first and last interpolation values enter the true end difference.\n                gc=np.r_[d0,-dc]\n                ids=np.r_[0:N,basep-N:basep]\n                grad[ids]+=(.52*relation)*gc\n                J[np.ix_(ids,ids)]+=np.outer(gc,gc)",
    [536,550],
    "                    GA=(A0[:,:3]*(mult[ids]/scale[ids])[:,:,None]).reshape(-1,N)\n                    u=Q0[ids,0]/E0[ids,None];w=Q0[ids,2]/G0[ids,None]\n                    dl=np.stack([u,.5*(u+w),w],axis=1)\n                    GB=(-(Q0[ids]/scale[ids,:,None]+v[ids,:,None]*dl)*mult[ids,:,None]).reshape(-1,N)",
    [552,578],
    "    a,s,paid=[[16521345239,\"a22bd21cdec63693ff156bff9d17cb174595c234b829d726a3553260798e05d3\",78],[16520151236,\"54b20b2b8ef6976bdba833d0edaa5eeee773d3d940fc98f6e2a68854f105ca61\",78]][prior]\n    archive=get_file(a,s)\n    with np.load(io.BytesIO(archive.read('coupled-state.npz')),allow_pickle=False) as data:\n        assert data['paid']==paid and len(data['ts'])==9 and int(data['npar'])==npar\n        ins=data['ts'];vec=data['controls'];w=vec[:-npar].reshape(len(ins),-1);d0,m0,k0,*_=data['config']\n        p=vec[-npar:]\n    def lift(W):\n        vals=BarycentricInterpolator(ins,W*denominator(ins,p)[0][:,None],axis=0)(ts)/denominator(ts,p)[0][:,None]\n        return np.r_[vals.ravel(),p]\n    if (d0,m0,k0)==(D,len(L)-1,K):\n        return lift(w)",
    [585,599],
    "    return lift(out)\ndef integral_diag(J,N,area,x,y,ref):\n    # Full sphere, using central inversion. The disk uses its regular polar frame.\n    count=len(x)\n    P,H,V,R,S,T=np.moveaxis(J,2,0)\n    e=dot(H,H);f=dot(H,V);g=dot(V,V)\n    k=-.5*(dot(N,R)*g-2*dot(N,S)*f+dot(N,T)*e)/(area*area)\n    base=togram(J)\n    dr=np.hypot((base[...,0]-ref[...,0])/ref[...,0],(base[...,2]-ref[...,2])/ref[...,2])\n    def quad(n,L):\n        v=np.polynomial.chebyshev.chebvander(-np.cos(np.linspace(0,np.pi,n)),n-1)\n        j=np.arange(n,dtype=float)\n        m=L/(1-np.where(j%2,0.,j)**2);m[1::2]=0.\n        return np.linalg.solve(v.T,m)\n    weights=4*np.pi*np.r_[quad(count,X),quad(len(y),geom.R)*geom.R*y]\n    vals=area[:,:,None]*np.stack([np.ones_like(k),k,dot(P,N)/3,dr],axis=2)\n    return (weights@vals.mean(axis=1)).tolist()",
    [600,619],
    "        p=dict(t=float(t),AV=integral_diag(J,N,area,x,y,ref),gram=metric_max(J,ref),area=float(area.min()),reachSupport=float(np.min(dot(wg*P,N)-.333*dot(wg*N,N))),",
    [620,663],
    "        (17,14,10,37,28,45,9,88,.000055,0.,0,6),\n        (22,16,10,46,29,48,9,84,.000070,0.,0,6),\n        (20,19,9,43,28,54,9,78,.000064,0.,1,1),\n        (24,17,10,50,29,51,10,76,.000080,0.,0,6)][part]\n    ts=.5*(1-np.cos(np.linspace(0,np.pi,nt)))\n    L=position_space(D,M,K)\n    z=seed(L,D,K,ts)",
    [670,716]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
