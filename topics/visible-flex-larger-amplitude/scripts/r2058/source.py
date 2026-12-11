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
    [0,231],
    "    r=j.sqrt((h/E-H)**2+(b-F*h/E)**2/J+1.e-9)",
    [232,464],
    "    k=jax.nn.softplus(2100*(r[3:]-2.990))*.19/2100\n    q=.45*first*jax.nn.softplus(4600*(j.linalg.norm(z[0])-1.653))/4600\n    w=.10*jax.nn.softplus(520*(.02-own))/520",
    [467,486],
    "def spectral(u,v,g,eps):\n    # Each input Gram has already been centered and scaled by the seed form.\n    f=g[1]/j.sqrt(g[0]*g[2])\n    E=1+v[0];F=f+v[1];G=1+v[2]\n    c=F/E;h=G-F*c\n    d,w,z=u-v\n    b=j.stack([d/E,j.sqrt(2.)*(w-c*d)/j.sqrt(E*h),(z-2*c*w+c*c*d)/h])\n    return b*j.sqrt(1+(b@b)/eps**2)\nrmetric=jax.jit(jax.vmap(spectral,in_axes=(0,0,0,None)))\nrderiv=jax.jit(jax.vmap(jax.jacfwd(spectral,argnums=(0,1)),in_axes=(0,0,0,None)))\ndef physical(A,ref):\n    E,F,G=np.moveaxis(ref,-1,0)\n    D=E*G-F*F\n    u,w,v=np.moveaxis(A-ref,-1,0)\n    t=.5*(u*G-2*w*F+v*E)/D\n    return abs(t)+np.sqrt(np.maximum(0,t*t-(u*v-w*w)/D))",
    [486,526],
    "                if normal:Q0=np.empty((len(F),3,N))\n            else:\n                val=np.asarray(rmetric(F[:,:3],base,self.goal,epsGram))\n                R.append((val*cf).ravel())\n                if normal:\n                    AU,AV=map(np.asarray,rderiv(F[:,:3],base,self.goal,epsGram))",
    [534,560],
    "                    GA=(AU[ids]@A0[:,:3]).reshape(-1,N)\n                    GB=(AV[ids]@Q0[ids]).reshape(-1,N)\n                    rhs=(val[ids]*cf).ravel()",
    [565,590],
    "    a,s,paid=[[16522367202,\"d8797fe1576b7f2ce6295b57dc593e584dcfb170ce6a85eb4f746adcd15232b3\",88]][prior]",
    [591,651],
    "        p=dict(t=float(t),AV=integral_diag(J,N,area,x,y,ref),gram=metric_max(J,ref),spec=float(physical(togram(J),ref).max()),area=float(area.min()),reachSupport=float(np.min(dot(wg*P,N)-.333*dot(wg*N,N))),",
    [652,680],
    "    peakinfo=(-1,None);best=(-1,None);capmax=0.\n    for theta in tt:\n        v=np.tensordot(np.cos(theta*a),coef,axes=1)/denominator(.5*(1.-np.cos(theta)),z[-npar:])[0][0]**2\n        p=np.abs(v)\n        m=physical(ref+v*scale,ref)\n        capmax=max(capmax,float(m[nx:].max()))\n        if m.max()>best[0]:\n            i,j=np.unravel_index(np.argmax(m),m.shape)\n            best=(float(m.max()),[float((1.-np.cos(theta))*.5),'shoulder' if i<nx else 'cap',float(x[i] if i<nx else y[i-nx]),float(q[j])])",
    [683,688],
    "    info=dict(spectral=best,capmax=capmax,denominator=positive.tolist(),peak=peakinfo,rows=peak.max(axis=(0,1)).tolist(),time_upper=(peak+bound).max(axis=(0,1)).tolist(),near_seam=(peak+bound)[nx-1:nx+1].max(axis=(0,1)).tolist(),pole=(peak+bound)[nx:].max(axis=(0,1)).tolist())",
    [689,695],
    "        (18,15,10,40,28,46,9,144,.000030,0.,0,6),\n        (21,16,11,45,30,48,10,134,.000018,0.,0,6)][part]",
    [699,710],
    "    for eps in (1e-7,1e-8,1.e-9):",
    [711,714],
    "    if min(max(c[1:]) for c in checks)>5e-6:raise ArithmeticError('differential')",
    [715,748]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
