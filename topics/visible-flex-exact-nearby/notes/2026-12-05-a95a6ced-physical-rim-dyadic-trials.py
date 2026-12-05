"""Produce exact dyadic trial data and bound its distance to the entire R400 rim."""
import argparse,ctypes,hashlib,json,math
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import numpy as np
from scipy.fft import irfft,rfft
from scipy.interpolate import CubicSpline

def load(name,suffix):
    p=Path(__file__).with_name('2026-12-05-a95a6ced-'+suffix)
    s=spec_from_file_location(name,p);m=module_from_spec(s);s.loader.exec_module(m);return m

def run(rim_path,cost_json,library,choices,output):
    rim=np.load(rim_path)
    state=np.ascontiguousarray(rim['state'],np.complex128);F=np.ascontiguousarray(rim['F']);FE=rim['FE']
    costs=json.loads(Path(cost_json).read_text())
    M=len(state[0])-1;N=costs['N'];n=1<<19
    if (M,costs['M'],costs['J'],N)!=(8184,8184,12288,131072):raise ValueError('different frozen grid')
    raw=np.arange(n)*math.pi/n
    z=np.zeros_like(F,dtype=complex);z[1:]=F[1:]/(2j*np.arange(1,len(F)))
    theta=F[0]*raw+irfft(z,n,norm='forward')
    u,v=irfft(state,n,norm='forward')
    if np.max(v)>=-.1 or np.min(np.diff(theta))<=0:raise ValueError('invalid trial generator')
    def interpolate(values):
        return CubicSpline(np.r_[theta,math.pi],np.r_[values,values[0]],bc_type='periodic')(raw)
    bs=-2*rfft(interpolate(u/v),norm='forward').imag
    cc=rfft(interpolate(-1/v),norm='forward').real
    cc[1:]*=2
    aud=load('strong_slab','negative-jet-slab-check.py')
    comp=load('rim_target','negative-rim-48-comparison.py')
    W=aud.W;up=aud.up;f=.65
    wu,wv=W(state[0],3),W(state[1],3);fj=W(F,3)+FE
    lib=ctypes.CDLL(str(Path(library).resolve()));get=lib.astro_rim
    pd=ctypes.POINTER(ctypes.c_double);get.argtypes=[pd,pd,ctypes.c_int,ctypes.c_int,pd];get.restype=ctypes.c_int
    ptr=lambda a:a.ctypes.data_as(pd);data=np.zeros(9)
    if get(ptr(state),ptr(F),M,N,ptr(data)):raise ValueError('raw rim failed')
    mesh=up(math.pi/(2*N));g=up(1/(1-(math.pi*M/N)**2/2))
    rounderr=up(2e-11*(1+sum(wu[:2])+sum(wv[:2])+sum(fj[:2])))
    u0=up(g*(data[0]+rounderr));ur=up(g*(data[2]+rounderr));vr=up(g*(data[3]+rounderr))
    vmin=(data[4]-rounderr-mesh*vr)*(1-2e-12)
    if vmin<.1:raise ArithmeticError('finite denominator')
    Br=up(ur/vmin+u0*vr/vmin**2)
    Brr=up(wu[2]/vmin+(2*ur*vr+u0*wv[2])/vmin**2+2*u0*vr**2/vmin**3)
    B=up(data[5]+rounderr+mesh*Br)
    e=up(costs['dB']);e1=up(costs['dBdtheta']);v0=up(costs['error'][3])
    scale=2**52
    trials={}
    for m in choices:
        bint=np.rint(scale*bs[1:m+1]).astype(np.int64)
        b=bint.astype(float)/scale
        report=comp.compare(state,F,FE,library,N,wu,wv,fj,vmin,Br,Brr,B,e,e1,v0,b,8)
        trials[str(m)]={'mixedNumerators':bint.tolist(),'outwardReport':report}
        print(json.dumps(dict(modes=m,report=report),default=float),flush=True)
    obj=dict(denominator=scale,rawRimSHA256=hashlib.sha256(Path(rim_path).read_bytes()).hexdigest(),
            costsSHA256=hashlib.sha256(Path(cost_json).read_bytes()).hexdigest(),trials=trials,
            negativeCircularTrialNumerators=np.rint(scale*cc[:max(choices)+1]).astype(np.int64).tolist())
    Path(output).write_text(json.dumps(obj,default=float,separators=(',',':'))+'\n')
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('rim');a.add_argument('cost_json');a.add_argument('library')
    a.add_argument('output');a.add_argument('modes',type=int,nargs='+');v=a.parse_args()
    run(v.rim,v.cost_json,v.library,v.modes,v.output)
