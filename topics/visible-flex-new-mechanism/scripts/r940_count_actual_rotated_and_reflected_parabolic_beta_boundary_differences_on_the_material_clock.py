"""Compare the actual parabolic frame and single-position second jet in material arclength."""
import sys,json,hashlib
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.special import betainc
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def clock(d):
    t=np.linspace(0,2*np.pi,262145)
    q=np.clip((np.arcsin(np.abs(np.cos(t)))-.205)/.04,0,1)
    S=q**4*(35-84*q+70*q*q-20*q**3)
    rho=.315+d*(1+(betainc(55,5,np.sin(t)**2)-1)*S)
    u=cumulative_simpson(rho,x=t,initial=0.)
    return CubicSpline(t,u),float(u[-1])
def sample(b,off,arc,P,n):
    s=arc(2*np.pi*(np.arange(len(b))+off)/len(b))
    return CubicSpline(np.r_[s,s[0]+P],np.r_[b,b[:1]],bc_type='periodic')((np.arange(n)*P/n-s[0])%P+s[0])
def phys(rim):
    X,U,V,H,M,L=rim
    dot=lambda a,b:(a*b).sum(axis=1)
    E,F,G=dot(U,U),dot(U,V),dot(V,V)
    N=np.cross(U,V);N/=np.linalg.norm(N,axis=1)[:,None]
    k=-dot(H,N)/E
    m=(-dot(M,N)-k*F)/np.sqrt(E*G-F**2)
    normal=(-dot(L,N)+2*F*dot(M,N)/E+k*F**2/E)/(G-F*F/E)
    return k+1j*m,dict(min_k=float(k.min()),max_abs_gauss=float(abs(k*normal-m*m).max()))
def winding(z):
    a=np.roll(z,-1);v=a-z
    t=np.clip(-(v*z.conj()).real/np.maximum(1e-300,abs(v)**2),0,1)
    phase=np.angle(a*z.conj())
    return round(float(phase.sum()/(2*np.pi))),float(abs(z+t*v).min()),float(abs(z).max()),float(abs(phase).max())
def test(b,tag,arrays):
    n=len(b);i=np.arange(n);meta={}
    for refl,label in [(False,'rot'),(True,'ref')]:
        rows=[]
        for j in range(int(not refl),n):
            z=b-b[(j-i)%n].conj() if refl else b-np.roll(b,-j)
            rows.append((j,*winding(z),float(b[j//2].imag) if refl and j%2==0 else 0.))
        q=np.asarray(rows);arrays[tag+'_'+label+'_'+str(n)]=q
        valid=q[(q[:,2]>1e-7)&(q[:,4]<1.5)]
        top=lambda t:t[np.argmax(t[:,2])].tolist() if len(t) else None
        rec=dict(samples=len(q),resolved=len(valid),counts=dict(Counter(map(str,valid[:,1].astype(int)))),
                 best=top(valid),wrong=top(valid[valid[:,1]>-2]))
        if refl:
            v=valid[(valid[:,1]==-2)&(valid[:,0]%2==0)]
            if len(v):
                angles=(2*np.pi*v[:,0]/n+np.pi*(v[:,5]<0))%(2*np.pi)
                t=np.sort(angles);dmax=float(np.max(np.diff(np.r_[t,t[0]+2*np.pi])))
                rec.update(pole_signs=len(v),semicircle_margin=float(dmax-np.pi),largest_minimum_dot=float(-np.cos(dmax/2)))
        else:rec.update(half=q[n//2-1].tolist(),quarter=q[n//4-1].tolist())
        meta[label]=rec
    return meta


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg['input']);assert sha(p)==cfg['sha256']
    f=np.load(p,allow_pickle=False);A=f['terminal_state'];R=f['rim_sample']
    print("WINDING_SHAPES",A.shape,R.shape,f['nodes'][-1],flush=True)
    assert A.shape==(8192,11) and R.shape==(6,16384,3)
    assert abs(float(f['nodes'][-1])-(.42+1/8192))<1e-10
    raw=A[:,0]+1j*A[:,1]
    jet,extra=phys(R);assert extra['min_k']>0
    arc,P=clock(float(f['waist_constants'][3]))
    arrays={};result=dict(parent=sha(p),period=P,jet=extra,checks=[])
    for n in cfg['samples']:
        v=sample(raw,0,arc,P,n);w=sample(jet,float(f['offset']),arc,P,n)
        q=dict(n=n,gap=float(abs(v-w).max()),curvature_half=float(abs(v-np.roll(v,n//2)).max()))
        for label,b in [('frame',v),('position',w)]:
            q[label]=test(b,label,arrays);arrays[label+'_'+str(n)]=b
        print('ACTUAL_BETA_WINDINGS',json.dumps(q),flush=True);result['checks'].append(q)
    g=out/'actual-beta-rotation-reflection-data.npz';np.savez_compressed(g,**arrays)
    result.update(member=g.name,member_sha256=sha(g),bytes=g.stat().st_size,scope='Two material-arclength polygon diagnostics; no extrapolated zero clearance for the exact contour.')
    (out/'beta-actual-index-diagnostics.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print('ACTUAL_BETA_INDEX_FINAL',json.dumps(result,allow_nan=False),flush=True)
if __name__=='__main__':main()
