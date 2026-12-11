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
a=src.split("\n")
edit=[
    [0,231],
    "    r=j.sqrt((h/E-H)**2+(b-F*h/E)**2/J+1.e-9)",
    [232,417],
    "    k=jax.nn.softplus(6200*(r[3:]-2.988))*.19/6200\n    q=.45*first*jax.nn.softplus(13000*(j.linalg.norm(z[0])-1.6528))/13000",
    [419,439],
    "def spectral(u,v,g,eps):\n    # Each input Gram has already been centered and scaled by the seed form.\n    f=g[1]/j.sqrt(g[0]*g[2])\n    E=1+v[0];F=f+v[1];G=1+v[2]\n    c=F/E;h=G-F*c\n    d,w,z=u-v\n    b=j.stack([d/E,j.sqrt(2.)*(w-c*d)/j.sqrt(E*h),(z-2*c*w+c*c*d)/h])\n    return b*j.sqrt(1+(b@b)/eps**2)\nrmetric=jax.jit(jax.vmap(spectral,in_axes=(0,0,0,None)))\nrderiv=jax.jit(jax.vmap(jax.jacfwd(spectral,argnums=(0,1)),in_axes=(0,0,0,None)))\ndef physical(A,ref):\n    E,F,G=np.moveaxis(ref,-1,0)\n    D=E*G-F*F\n    u,w,v=np.moveaxis(A-ref,-1,0)\n    t=.5*(u*G-2*w*F+v*E)/D\n    return abs(t)+np.sqrt(np.maximum(0,t*t-(u*v-w*w)/D))",
    [439,479],
    "                if normal:Q0=np.empty((len(F),3,N))\n            else:\n                val=np.asarray(rmetric(F[:,:3],base,self.goal,epsGram))\n                R.append((val*cf).ravel())\n                if normal:\n                    AU,AV=map(np.asarray,rderiv(F[:,:3],base,self.goal,epsGram))",
    [487,513],
    "                    GA=(AU[ids]@A0[:,:3]).reshape(-1,N)\n                    GB=(AV[ids]@Q0[ids]).reshape(-1,N)\n                    rhs=(val[ids]*cf).ravel()",
    [518,543],
    "    a,s,paid=[[16522564566,\"e572ac868fe406e6b76b36a62458e3f48b496d7c6a77046eefe04f2f3783e916\",118]][prior]\n    archive=get_file(a,s)\n    with np.load(io.BytesIO(archive.read('coupled-state.npz')),allow_pickle=False) as data:\n        assert data['paid']==paid and len(data['ts'])==13 and int(data['npar'])==6\n        ins=data['ts'];vec=data['controls'];w=vec[:-6].reshape(len(ins),-1);d0,m0,k0,*_=data['config']\n        b=denominator([0.,1.],vec[-6:])[2]\n    for j0 in range(len(b),npar+1):\n        t=np.arange(1,j0)/j0\n        b=np.r_[b[0],t*b[:-1]+(1-t)*b[1:],b[-1]]\n    assert np.max(abs(np.log(b)))<2.99\n    p=np.arctanh(np.log(b[1:])/3)",
    [549,554],
    "    for f,(a,b) in enumerate(zip(sep(old),sep(L))):\n        ia=a.start;ib=b.start\n        for m in modes(old,f):",
    [557,603],
    "        p=dict(t=float(t),AV=integral_diag(J,N,area,x,y,ref),gram=metric_max(J,ref),spec=float(physical(togram(J),ref).max()),area=float(area.min()),reachSupport=float(np.min(dot(wg*P,N)-.333*dot(wg*N,N))),",
    [604,632],
    "    peakinfo=(-1,None);best=(-1,None);capmax=0.\n    for theta in tt:\n        v=np.tensordot(np.cos(theta*a),coef,axes=1)/denominator(.5*(1.-np.cos(theta)),z[-npar:])[0][0]**2\n        p=np.abs(v)\n        m=physical(ref+v*scale,ref)\n        capmax=max(capmax,float(m[nx:].max()))\n        if m.max()>best[0]:\n            i,j=np.unravel_index(np.argmax(m),m.shape)\n            best=(float(m.max()),[float((1.-np.cos(theta))*.5),'shoulder' if i<nx else 'cap',float(x[i] if i<nx else y[i-nx]),float(q[j])])",
    [635,640],
    "    info=dict(spectral=best,capmax=capmax,denominator=positive.tolist(),peak=peakinfo,rows=peak.max(axis=(0,1)).tolist(),time_upper=(peak+bound).max(axis=(0,1)).tolist(),near_seam=(peak+bound)[nx-1:nx+1].max(axis=(0,1)).tolist(),pole=(peak+bound)[nx:].max(axis=(0,1)).tolist())",
    [641,647],
    "        (21,19,10,47,29,31,13,185,.000004,0.,0,10),\n        (25,21,12,53,32,33,13,126,.000005,0.,0,9),\n        (23,20,11,49,31,31,16,131,.000004,0.,0,12),\n        (23,25,10,49,29,37,13,125,.000006,0.,0,11)][part]",
    [651,662],
    "    for eps in (1e-8,1.e-9,1.e-10):",
    [663,686],
    "                damping=max(2e-14,damping*(.32 if ratio>.81 else 2 if ratio<.14 else 1.))",
    [687,700]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
