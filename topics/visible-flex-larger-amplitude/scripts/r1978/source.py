"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r1938/coupled.py"
if base.name=="coupled.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,18],
    "b=.004;d=.0000029430145053315812",
    [19,151],
    "from scipy.interpolate import BarycentricInterpolator",
    [152,165],
    "class Actual:\n    def __init__(self):\n        z=get_file(16517151383,'edab86d22980b5a903b1f6930933881c67b07801a3db8b3f1e3ac862da5e70ff')\n        with np.load(io.BytesIO(z.read('whole-radial-cartesian-cap.npz')),allow_pickle=False) as a:\n            assert a['rimSix'].shape==(25,6,257,3)\n            assert np.max(abs(a['rimSix'][:,0]-a['position'][:,-1]))<1.e-9\n            assert np.max(abs(a['q']-2*np.pi*np.arange(257)/257))<1.e-12\n            w=(-1.)**np.arange(25);w[[0,-1]]*=.5\n            self.rim=BarycentricInterpolator(a['time'],a['rimSix'],axis=0,wi=w)\n        self.freq=np.fft.fftfreq(257,1/257)\n    def __call__(self,q,t,gauge):\n        f=np.fft.fft(self.rim(t),axis=1)/257\n        return np.einsum('qk,rkd->rqd',np.exp(1j*q[:,None]*self.freq),f).real\n    def diagnostics(self,t):\n        J=self.rim(t)\n        a=.5*(J-J[:,(-np.arange(257))%257]*np.array([1,-1,1])[None,None,:]*np.array([1,1,-1,1,-1,1])[:,None,None])\n        return dict(mirror=list(np.max(abs(a),axis=(1,2))))\ndef recover(part):\n    global cap\n    cap=Actual()\n    aid,sha,paid=[[16513047516,\"3fda4a799da4f71b5a79af47f80d92e0d21d7d03c174fe668f33d00ed1ee9fc5\",36],[16512503192,\"49b757e7e1cab0233740e9858c22f1ac966e5e150279a5ca5b52c5f2c42d2294\",36],[16513082511,\"23e99f56633930aa0c7f4197942c6e7a3a2305148c467d663e6e884cf62c303a\",36],[16512972773,\"5e47a0db2d5db27722449c429d3140df9e2bfd7ca7515502ca807894e3ebccc1\",45]][part]\n    z=get_file(aid,sha)\n    with np.load(io.BytesIO(z.read('coupled-state.npz')),allow_pickle=False) as old:\n        assert old['paid']==paid and abs(old['phase']-[.5,.125,1/24,.5][part])<1e-14\n        return old['controls'],tuple(old['config'])",
    [176,245],
    "def lift(w,cfg,L):\n    old=charts(*cfg[:2]);z=np.zeros(divisions(L)[-1].stop)\n    for k,(a,B) in enumerate(zip(divisions(old),divisions(L))):\n        ia=a.start;ib=B.start\n        for m in range(k%2,len(old)):\n            A=old[m];C=L[m]\n            coeff=np.zeros(C.shape[0])\n            coeff[:A.shape[0]]=A@w[ia:ia+A.shape[1]]\n            r=np.linalg.lstsq(C,coeff,rcond=1e-12)[0]\n            assert np.max(abs(C@r-coeff))<5e-10\n            z[ib:ib+C.shape[1]]=r\n            ia+=A.shape[1];ib+=C.shape[1]\n    return z",
    [265,299],
    "        y=np.r_[r.ravel(),weight*(t-self.mark)]",
    [300,312],
    "        chord=np.concatenate([.5*weight*(a[k]/t)*(self.I[k%2][0,0]-self.I[k%2][0,len(self.q)-1]) for k in range(3)])",
    [313,331],
    "    tan=V/length(V)[...,None];T0=tan[0];N0=N[0];D0=np.cross(N0,T0)\n    k=-dot(U[:,:,5],N)/dot(V,V)\n    a0=dot(H[0],T0);h=dot(H[0],D0)\n    m=(-dot(S[0],N0)/length(V[0])-a0*k[0])/h\n    ans={}\n    for name,v,sgn in [('k',k[0],1),('m',m,-1),('D',D0,1),('T',T0,-1)]:\n        ans[name]=float(np.max(abs(v-sgn*np.roll(v,nq//2,axis=0))))\n    oth=float(np.linalg.norm(P[0,nq//4]-P[0,3*nq//4])/2)\n    ng=r.reshape(nx,nq,5)\n    interior=np.max(abs(ng[:,:,:3]),axis=(1,2))\n    groups=[float(np.max(interior[(x>=a)&(x<=b)])) for a,b in [(0,.35),(.35,1.5),(1.5,2.8),(2.8,3.2)]]\n    print('RIM_ENTER',json.dumps(dict(other=oth,radial=groups,return_test=ans,kmin=float(k[0].min()),kmax=float(k[0].max()))),flush=True)\n    result=dict(peaks=rowmaxima(r,x,q),halfChord=float(np.linalg.norm(P[0,0]-P[0,nq//2])/2),\n            minArea=float(np.min(J)),other=oth,radial=groups,return_test=ans,waist=inversion,rim=match,translation=shift.tolist(),",
    [333,338],
    "    global scale,weight\n    part=int(os.environ[\"SECTION\"])\n    phase=[.5,.125,1/24,.5][part]\n    D,M,nx,nq,limit,weight=[(27,22,57,72,62,0.),(27,22,57,72,53,0.),(28,23,59,75,51,.0015),(34,29,71,91,63,.4)][part]\n    scale=.00054",
    [343,347],
    "    z=lift(old,cfg,L)",
    [348,358],
    "    init=dict(phase=phase,mark=mark,weight=weight,D=D,M=M,nx=nx,nq=nq,limit=limit,scale=scale)",
    [359,389]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
