"""Enclose the dyadic rim's material mixed row and add the R400 field error."""
import ctypes,hashlib,json,math,os,sys
from pathlib import Path
import numpy as np
from importlib.util import spec_from_file_location,module_from_spec
def load_module(name,suffix):
    p=Path(__file__).with_name('2026-12-05-a95a6ced-'+suffix)
    s=spec_from_file_location(name,p);m=module_from_spec(s);s.loader.exec_module(m);return m
aud=load_module('slabs','negative-jet-slab-check.py')
cmp=load_module('comparison','negative-jet-compose.py')
packed=load_module('cross_fft','negative-jet-paired-roundoff.py')
def run(inp,lib,rim,parts):
    M,J,N,d,h,rt,re,fe,rho,F,raw=aud.read(inp)
    fj=aud.W(F,3)+fe;H=aud.mat(re,.65,fj)[:3];rows=[];header=None
    digest=hashlib.sha256(Path(inp).read_bytes()).hexdigest()
    files=sorted((np.load(file) for file in parts),key=lambda a:int(a['rows'][0,0]))
    previous=None;boundaries=[]
    for a in files:
        block=a['rows'].copy();header=a['header']
        if str(a['inputSHA'])!=digest:raise ValueError('different scalar input')
        if previous is None:
            expected=np.stack([np.zeros_like(rho),-rho]).astype(complex)
            if not np.array_equal(a['entry'],expected):raise ValueError('wrong initial waist')
        else:
            difference=np.abs(a['entry']-previous)
            cost=np.array([aud.mat(aud.W(z,3),.65,fj)[:3] for z in difference])
            rows[-1][-1,22:28]=aud.up(rows[-1][-1,22:28]+cost.ravel())
            boundaries.append(float(np.max(cost)))
        rows.append(block);previous=a['exit']
    rows=np.vstack(rows)
    fjfinite=aud.W(F,3)
    rows=np.stack([packed.augment(row,raw[int(row[0])],fjfinite,fe,M,N) for row in rows])
    errs,maxs=cmp.compose(rows,header,H)
    weighted_info=None
    if os.getenv('ASTRO_WEIGHTED')=='1':
        weighted=load_module('exact_weight','negative-jet-weighted.py')
        we,wm,weighted_info=weighted.compose(rows,header,H,files,F,lib)
        weighted_info['unweighted']=errs.tolist();weighted_info['weighted']=we.tolist()
        errs=np.minimum(errs,we);maxs=np.minimum(maxs,wm)
    Eu0,Eu1,Eu2,Ev0,Ev1=errs
    d=np.load(rim);state=np.ascontiguousarray(d['state'],np.complex128)
    if not np.array_equal(state,previous):raise ValueError('wrong final rim shard')
    if not np.all(d['F']==F) or not np.all(d['FE']==fe):raise ValueError('different physical clock')
    R=ctypes.CDLL(str(Path(lib).resolve())).astro_rim;pd=ctypes.POINTER(ctypes.c_double)
    R.restype=ctypes.c_int;R.argtypes=[pd,pd,ctypes.c_int,ctypes.c_int,pd];out=np.zeros(9)
    ptr=lambda a:a.ctypes.data_as(pd)
    if R(ptr(state),ptr(np.ascontiguousarray(F)),M,N,ptr(out)):raise ArithmeticError('rim evaluation failed')
    wu,wv=aud.W(state[0],3),aud.W(state[1],3)
    ep=up=aud.up;mesh=ep(math.pi/(2*N));g=ep(1/(1-(math.pi*M/N)**2/2))
    rounderr=up(2e-11*(1+sum(wu[:2])+sum(wv[:2])+sum(fj[:2])))
    u0=ep(g*(out[0]+rounderr));v0=ep(g*(out[1]+rounderr))
    ur=ep(g*(out[2]+rounderr));vr=ep(g*(out[3]+rounderr))
    vmin=out[4]-rounderr-mesh*vr;vmin*=1-2e-12
    if vmin<=Ev0 or vmin<.1:raise ArithmeticError('rim denominator')
    f=.65;fm=f-fe[0];vlow=vmin-Ev0
    Br=ep(ur/vmin+u0*vr/vmin**2)
    Brr=ep(wu[2]/vmin+(2*ur*vr+u0*wv[2])/vmin**2+2*u0*vr**2/vmin**3)
    B=ep(out[5]+rounderr+mesh*Br)
    btTol=ep(rounderr+Br*fe[0]/(f*fm)+mesh*(Brr/fm+Br*fj[1]/fm**2))
    beta0=ep(Eu0/vlow+u0*Ev0/(vlow*vmin))
    beta1=ep(Eu1/vlow+(ur/f)*Ev0/(vlow*vmin)+Eu0*(vr/f+Ev1)/vlow**2
             +u0*Ev1/vlow**2+u0*(vr/f)*(2*v0+Ev0)*Ev0/(vlow**2*vmin**2))
    # Integral across one raw half-period in a left Riemann sum. Finite-clock
    # sum omits a factor pi, restored here. x ranges over a whole period pi.
    dg=ep(Br*(fj[0]+fe[0])+B*fj[1])
    dsum=ep(math.pi*(2*mesh)*dg+2*mesh*B*fj[0]+math.pi*fe[0]*B+rounderr)
    aa=1.323
    result=dict(M=M,J=J,N=N,shardJumpMaxima=boundaries,initial=H.tolist(),error=errs.tolist(),maxima=maxs.tolist(),
         dB=beta0,dBdtheta=beta1,approxMixed=B,approxDerivative=[out[6]-btTol,out[7]+btTol],
         trueQprime=ep(aa*(B+beta0)),trueQsecondLower=-ep(aa*(out[7]+btTol+beta1)),
         trueQsecondUpper=ep(aa*(-out[6]+btTol+beta1)),
         trueQosc=ep(aa*(math.pi*out[8]+2*dsum+math.pi/2*beta0)))
    if weighted_info is not None:result['physicalWeight']=weighted_info
    if 'ASTRO_RIM48' in os.environ:
        comp48=load_module('exact_48','negative-rim-48-comparison.py')
        result['complete48Difference']=comp48.compare(state,F,fe,os.environ['ASTRO_RIM48'],N,
                wu,wv,fj,vmin,Br,Brr,B,beta0,beta1,Ev0)
    print(json.dumps(result,default=float))
if __name__=='__main__':run(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4:])
