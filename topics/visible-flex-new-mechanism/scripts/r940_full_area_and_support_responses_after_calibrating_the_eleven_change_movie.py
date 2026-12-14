"""Numerical full-area and support scan for the calibrated quartic family.
Quadrature includes the limiting meridian derivative at the true pole.
"""
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as physical
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import (
  np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,memory,
  normop,err,whiten,basis,symmetric,pack,actual,whole,restore,
  dot,cross,contact,focal,limits,factor)
from itertools import chain

def loadfield(path):
    with np.load(path,allow_pickle=False) as p:
        return dict(knots=p["knots"].tolist(),angular=int(p["angular"])),p['y']


import ctypes,subprocess
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid

from scipy.integrate import newton_cotes

def integrate(setup,grid,plan,base,repairs,az,n,steps):
    D=Domain(setup,setup.sites,az,n)
    W=D.N
    sites=np.asarray(setup.sites)
    rweights=newton_cotes(n,equal=1)[0]/n
    weights=np.zeros(102*n+1)
    for j,d in enumerate(np.diff(sites)):weights[n*j:n*j+n+1]+=d*rweights
    weights*=W.L
    angular=np.ones(az+1);angular[1::2]=4.;angular[2:-1:2]=2.
    angular*=np.pi/2/az/3*W.C
    A=8.*weights[:-1,None]*angular[None,:]*(1.-W.v[:,None])
    targets=np.array([2.286702,2.286702,1.534398])
    alphas=[];areas=[];products=[];speeds=[]
    curv=np.zeros((102,240))
    landmarks=np.zeros((102,240))
    diam=0.
    cfg=[(.10,.80),(.24,.92),(.40,.92),(.24,.72),(.5,.98)]
    H=[]
    for a,b in cfg:
        u=(W.v-a)/(b-a)
        r=np.maximum(0.,4.*u*(1.-u))**3
        H.append(r[:,None]*np.sin(2*W.phi)[None,:]**4)
    for i,(k,t,Y,Z) in enumerate(whole(D,grid,plan,base,repairs,steps)):
        F,V,Q,B,C,G=Y
        # Each physical radial polynomial is quintic, including the actual
        # polar controls on the final span. Extrapolate the degree-four speed vector.
        tail=np.einsum('d,adf->af',np.array([1,-5,10,-10,5]),V[:,-5:])
        p=np.stack([np.column_stack([V[:,:,j],tail[:,j]]) for j in [0,-1]])
        z=np.zeros(3)
        for _ in range(3):
            e=np.exp(z)[:,None]
            L=np.zeros(3);M=np.zeros((3,3))
            for j,v in enumerate([p[0],p[1],Q[:,0]]):
                b=(v*e)**2;a=np.sqrt(b.sum(axis=0))
                w=angular if j==2 else weights
                L[j]=a@w;M[j]=b@(w/a)
            z+=np.linalg.solve(M,targets-L)
        assert np.max(abs(L-targets))<1.e-10
        alphas.append(z)
        F,V,Q,B,C,G=Y*np.exp(z)[None,:,None,None]
        M,N,T=dot(V,V),dot(V,Q),dot(Q,Q);det=M*T-N*N
        g=np.sqrt(det)
        normal=cross(Q,V)/g
        u,v,w=[-dot(normal,U) for U in (B,C,G)]
        tr=(u*T+w*M-2*v*N)/det
        top=.5*abs(tr)+np.sqrt(np.maximum(0.,.25*tr**2-(u*w-v*v)/det))
        def block(L):
            a=np.maximum(L[:,:-1],L[:,1:])
            return a.reshape(102,n,240,az//240).max(axis=(1,3))
        curv=np.maximum(curv,block(top))
        r=np.sqrt(dot(F,F))
        if not i:
            landmarks=block(r)
            diam=2.*float(r.max())
        area=(A*g).sum()
        areas.append(area)
        products.append([np.sum(A*g*tr*dot(normal,F)*h) for h in H])
        speeds.append([np.sum(A*g*tr*normal[2]*h) for h in H])
        if not i%50:report('TRACE',step=i,area=float(area),peak=float(top.max()),seconds=time.monotonic()-start)
    assert i==71*steps
    a=np.array(areas);b=np.asarray(alphas)*1.e6
    d=np.array(products);e=np.array(speeds)
    bands=[]
    for j,(lo,hi) in enumerate(cfg):
        m=(sites[1:]>lo)&(sites[:-1]<hi)
        bands.append(dict(window=[lo,hi],dA=[float(d[:,j].min()),float(d[:,j].max())],
            dZ=[float(e[:,j].min()),float(e[:,j].max())],max_radius=float(landmarks[m].max()),
            min_curv_radius=float(1./curv[m].max())))
    report('AREA',az=az,degree=n,steps=steps,axes0=b[0].tolist(),peak=float(abs(b).max()),diam=diam,
           first=float(a[0]),minimum=float(a.min()),maximum=float(a.max()),lo_at=int(a.argmin()),hi_at=int(a.argmax()),
           spread=float(np.ptp(a)),bands=bands,seconds=time.monotonic()-start)
    return a,b,curv,landmarks,d,e
def walk():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af)
    plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    az,n,steps=map(int,sys.argv[6:9])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
    base=np.load('belt-quartic.npz',allow_pickle=False)['x']
    assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
   
    repairs=restore()
    report("DATA",scale=float(setup.scale),sites=len(setup.sites),az=az,rad=n,steps=steps,
           total=sum(map(len,repairs.values())),seconds=time.monotonic()-start)
    assert len(setup.sites)==103 and az%240==0
   
   



    out={}
    for a,b,k in [(480,6,2),(az,n,steps)]:
        vals=integrate(setup,grid,plan,base,repairs,a,b,k)
        for name,v in zip(('areas','axes','curv','radius','response','zresponse'),vals):
            out[name+str(a)]=v
    p=Path('whole-area.npz')
    np.savez(p,**out)
    report("HASH",sha=hashlib.sha256(p.read_bytes()).hexdigest(),seconds=time.monotonic()-start)
if __name__=='__main__':walk()
