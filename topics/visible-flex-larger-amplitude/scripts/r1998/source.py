"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r1966/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,464],
    "    k=jax.nn.softplus(360*(r[3:]-2.962))*.17/360",
    [465,471],
    "def denominator(ts,p):\n    from scipy.special import comb\n    t=np.atleast_1d(ts)[:,None]\n    n=len(p)\n    b=np.r_[1.,np.exp(3*np.tanh(p))]\n    j=np.arange(n+1)\n    C=comb(n,j)*t**j*(1-t)**(n-j)*b[None,:]\n    d=C.sum(axis=1)\n    return d,C[:,1:]/d[:,None]*(3*(1-np.tanh(p)**2))[None,:],b\ndef interpolation(ts,z):\n    from scipy.interpolate import BarycentricInterpolator\n    p=z[-npar:];d,h,b=denominator(ts,p)\n    R=BarycentricInterpolator(ts,z[:-npar].reshape(len(ts),-1)*d[:,None],axis=0)\n    return lambda t: R(t)/denominator(t,p)[0][0]",
    [471,489],
    "        p=z[-npar:];mat=z[:-npar].reshape(count,N)\n        ds,hs,_=denominator(self.ts,p);dy,hy,_=denominator(tfit,p)\n        weights*=ds[None,:]/dy[:,None]\n        basep=count*N\n        assert len(p)<count and np.max(abs(weights.sum(axis=1)-1))<5.e-12\n        for a,(t,ww) in enumerate(zip(tfit,weights)):\n            local=ww@mat\n            if normal:\n                deriv=mat.T@(ww[:,None]*(hs-hy[a]))",
    [492,536],
    "            grad[basep:]+=deriv.T@gr\n            prod=deriv.T@Acur\n            J[basep:,basep:]+=prod@deriv\n            J[basep:,:N]+=deriv.T@cross",
    [536,539],
    "                J[basep:,b]+=c0*prod",
    [539,546],
    "            J[:basep,basep:]=J[basep:,:basep].T",
    [546,552],
    "    a,s,paid=[[16516824886,\"59351378ea80ba87e859a5a1716bcf3e3df5af3baec748d8a851cfb6c09e0d1a\",96],[16518726831,\"152e70e4c42341c85308d9d125eb06709f58cd872f0bea9296860640bd51b6fe\",70]][prior]",
    [553,577],
    "    B=interpolation(ts,z)",
    [578,601],
    "    B=interpolation(ts,z)\n    d=2*(len(ts)-1)\n    rows=[]\n    he=.5*(1-np.cos(np.linspace(0,np.pi,d+1)))\n    den,_,positive=denominator(he,z[-npar:])\n    div=dct(den**2,type=1)/d\n    div[[0,-1]]*=.5\n    for ind,t in enumerate(he):",
    [605,610],
    "        rows.append(((gram-ref)/scale)*den[ind]**2)",
    [611,620],
    "        p=np.abs(np.tensordot(np.cos(theta*a),coef,axes=1))/denominator(.5*(1.-np.cos(theta)),z[-npar:])[0][0]**2",
    [621,625],
    "    bound=(bound+peak*(.5*(.5*np.pi/M)**2*np.sum(a*a*abs(div))))/np.min(positive)**2\n    info=dict(denominator=positive.tolist(),peak=peakinfo,rows=peak.max(axis=(0,1)).tolist(),time_upper=(peak+bound).max(axis=(0,1)).tolist(),near_seam=(peak+bound)[nx-1:nx+1].max(axis=(0,1)).tolist(),pole=(peak+bound)[nx:].max(axis=(0,1)).tolist())",
    [626,629],
    "    global epsGram,timepen,npar,prior\n    part=int(os.environ['SECTION'])\n    D,M,K,nx,ny,nq,nt,limit,epsGram,timepen,prior,npar=[\n        (17,14,6,37,19,45,9,78,.000094,0.,0,6),\n        (17,14,6,37,19,45,9,78,.000094,0.,0,1),\n        (23,16,7,47,21,45,9,64,.00013,0.,1,6),\n        (23,16,7,47,21,45,11,64,.00013,0.,1,8)][part]\n    ts=.5*(1-np.cos(np.linspace(0,np.pi,nt)))\n    L=position_space(D,M,K)\n    z=np.r_[seed(L,D,K,ts),np.zeros(npar)]\n    init=dict(npar=npar,prior=prior,D=D,M=M,K=K,nx=nx,ny=ny,nq=nq,nt=nt,limit=limit,scale=epsGram,timepen=timepen)",
    [640,652],
    "    history=[];damping=3e-7;st=time.monotonic()\n    def save():\n        np.savez_compressed('coupled-state.npz',controls=z,config=[D,M,K,nx,ny,nq],npar=npar,ts=ts,paid=len(history),damping=damping)",
    [655,685]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
