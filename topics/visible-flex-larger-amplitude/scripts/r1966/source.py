"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r1962/source.py"
if base.name=="material.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,501],
    "            wt=.64 if a in (0,len(tfit)-1) else timepen\n            R.append(np.array([wt*(m-target)]))",
    [502,513],
    "            dc=np.concatenate([.5*wt*(match[k]/m)*(self.I[k%2][0,0]-self.I[k%2][0,self.nq-1]) for k in range(3)])\n            gr=wt*(m-target)*dc;Acur=np.outer(dc,dc)",
    [515,551],
    "    a,s,paid=[16516982302,\"4e70904f057d9b12af4001efb6e7353a60c2277fa7197984f1b381d7bc2cae5e\",36]\n    archive=get_file(a,s)\n    with np.load(io.BytesIO(archive.read('coupled-state.npz')),allow_pickle=False) as data:\n        assert data['paid']==paid and len(data['ts'])==7",
    [555,596],
    "def check_time(z,L,D,K,ts,nx,ny,nq):\n    from scipy.interpolate import BarycentricInterpolator\n    from scipy.fft import dct\n    x,y,q=grids(nx,ny,nq,True)\n    B=BarycentricInterpolator(ts,z.reshape(len(ts),-1),axis=0)\n    d=2*(len(ts)-1)\n    rows=[]\n    for t in .5*(1-np.cos(np.linspace(0,np.pi,d+1))):\n        J,g=fulljet(x,y,q,L,B(t),t,D,K)\n        gram=togram(J)\n        if t==0:\n            ref=gram;scale=gram.copy()\n            scale[...,1]=np.sqrt(ref[...,0]*ref[...,2])\n        rows.append((gram-ref)/scale)\n    coef=dct(np.array(rows),type=1,axis=0)/d\n    coef[[0,-1]]*=.5\n    M=16*d\n    a=np.arange(d+1)\n    bound=np.sum(abs(coef)*a[:,None,None,None]**2,axis=0)*(.5*(.5*np.pi/M)**2)\n    tt=np.linspace(0,np.pi,M+1)\n    peak=np.zeros_like(bound)\n    peakinfo=(-1,None)\n    for theta in tt:\n        p=np.abs(np.tensordot(np.cos(theta*a),coef,axes=1))\n        peak=np.maximum(peak,p)\n        if p.max()>peakinfo[0]:\n            i,j,h=np.unravel_index(np.argmax(p),p.shape)\n            peakinfo=(float(p.max()),[float((1.-np.cos(theta))*.5),'shoulder' if i<nx else 'cap',float(x[i] if i<nx else y[i-nx]),float(q[j]),int(h)])\n    info=dict(peak=peakinfo,rows=peak.max(axis=(0,1)).tolist(),time_upper=(peak+bound).max(axis=(0,1)).tolist(),near_seam=(peak+bound)[nx-1:nx+1].max(axis=(0,1)).tolist(),pole=(peak+bound)[nx:].max(axis=(0,1)).tolist())\n    print('TIME_BOUND',json.dumps(info),flush=True)\n    return info\ndef main():\n    global epsGram,timepen\n    part=int(os.environ['SECTION'])\n    D,M,K,nx,ny,nq,nt,limit,epsGram,timepen=[\n        (17,14,6,37,19,45,7,96,.00019,0.),\n        (21,18,7,43,22,49,7,78,.00022,0.),\n        (23,16,7,47,21,45,7,70,.00026,.003),\n        (19,21,8,41,23,59,7,64,.00022,.00005)][part]",
    [603,606],
    "    init=dict(D=D,M=M,K=K,nx=nx,ny=ny,nq=nq,nt=nt,limit=limit,scale=epsGram,timepen=timepen)",
    [607,619],
    "    history=[];damping=1e-6;st=time.monotonic()",
    [620,625],
    "        if it:\n            del HH,H\n            y,H,g=go(z,True)",
    [626,642],
    "    del model,H,HH\n    final=validation(z,L,D,K,ts,119,62,288,8*nt-7)\n    bound=check_time(z,L,D,K,ts,119,62,288)\n    report=dict(initial=initial,final=final,timebound=bound,differential=checks,init=init,history=history)",
    [645,649]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
