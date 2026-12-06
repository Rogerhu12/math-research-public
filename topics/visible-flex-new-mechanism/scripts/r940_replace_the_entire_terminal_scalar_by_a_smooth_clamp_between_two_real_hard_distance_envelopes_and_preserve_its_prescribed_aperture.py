"""Use a wide exact hard clamp to achieve the terminal spherical aperture while changing the entire middle field."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import brentq
import aperture as ap
from aperture import focus,h,surf,RHO

def smooth_positive(q,width,centered=False):
    d=q[:,0];start=-width/2 if centered else 0.
    a=np.clip((d-start)/width,0,1)
    value=width*(a**3-.5*a**4)
    value=np.where(d>=start+width,d-start-width/2,value)
    return h.compose(q,value,a*a*(3-2*a),6*a*(1-a)/width)

def soft_clip(low,high,B,width,full):
    x=B-low;y=B-high
    if full:return low+smooth_positive(x,width,True)-smooth_positive(y,width,True)
    def pos(q):
        t=q[:,0];a=np.clip(t/width+.5,0,1);val=np.where(t>=width/2,t,width*(a**3-.5*a**4))
        return np.column_stack((val,(a*a*(3-2*a))[:,None]*q[:,1:3]))
    return low[:,:3]+pos(x)-pos(y)

def psi_of(r):
    f=h.mul(r,r);f[:,0]-=RHO**2;return h.root(f)
def objective(psi,areas,offset):
    value=psi[:,0];v2=np.sum(psi[:,1:3]**2,axis=1);r2=RHO**2+value**2
    return offset+float(areas@(np.sqrt(np.maximum(0.,RHO**2+value**2*(1-v2)))/r2**1.5))
def main():
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(.95);j,xi,r0,_=h.reference_fields(ref,None,'reference')
    b=h.Boundary(ref.raw[0],ref.hard.j);area,m=h.weights(xi,b)
    r=np.load('retained-world.npz')['radial_two_jet'];incoming=psi_of(r)
    target=abs(focus.solid_angle(ref.hard.j,surf.cap.PERIOD));initial=abs(focus.solid_angle(ref.raw[0],surf.cap.PERIOD))
    offset=initial-float(area@(np.sqrt(1-np.sum(r0[:,1:3]**2,axis=1))/r0[:,0]**2))
    orig=psi_of(r0);v=j[:,:,1];jx,jz=j[:,:,0],j[:,:,2]
    horiz=h.mul(jx,jx)+h.mul(jz,jz);horiz[:,0]+=.7**2;horiz=h.root(horiz)
    backgrounds={'reference':orig,'vertical':.94*v,'rounded':.70*v+.45*horiz,'mixed':.65*orig+.32*v}
    n,ph=ap.rays(ref);bb=ref.table[:,12:15];K=bb[:,0]*bb[:,2]-bb[:,1]**2;sg=np.sign(bb[:,0]+bb[:,2])
    summaries=[];best=None
    for L,beta,rounding,widths in ((.995,.035,.035,(.21,.53,.89)),(.975,.075,.12,(.28,.64))):
        upper_base=ap.envelope(j,n,ph,L,beta,rounding,True)
        lower_base=ap.envelope(j,n,ph,L,beta,rounding,False)
        floor=h.const(np.full(len(v),.60));lower_base+=smooth_positive(floor-lower_base,.22)
        for width in widths:
            upper=incoming+smooth_positive(upper_base-incoming,width)
            lower=incoming-smooth_positive(incoming-lower_base,width)
            cross_width=.75*width+.25
            for name,B in backgrounds.items():
                def shifted(x):
                    j=B.copy();j[:,0]+=x;return j
                def mismatch(x):
                    z=soft_clip(lower,upper,shifted(x),cross_width,False)
                    return objective(z,area,offset)-target
                lo=min(lower[:,0]-B[:,0])-cross_width;hi=max(upper[:,0]-B[:,0])+cross_width
                grid=np.linspace(lo,hi,19);values=np.array([mismatch(x) for x in grid]);roots=[]
                for i in range(len(grid)-1):
                    if values[i]*values[i+1]<0:roots.append(brentq(mismatch,grid[i],grid[i+1],xtol=2.e-13))
                if not roots:roots=[grid[int(np.argmin(abs(values)))]]
                for c in roots:
                    M=soft_clip(lower,upper,shifted(c),cross_width,True);A=objective(M,area,offset)
                    price=ap.prices(M,K,sg);q=(0 if abs(A-target)<1.e-8 else 1,0 if abs(A-target)<1.e-8 else abs(A-target),
                        price['virtual_curvature'],price['true_gauss_difference'])
                    price.update(name=name,L=L,beta=beta,rounding=rounding,side_width=width,clamp_width=cross_width,
                        constant=float(c),area=A,hard=target,root=q[0]==0,min_interval=float(min(upper[:,0]-lower[:,0])),
                        hard_two_jet_error=np.max(abs(M[:len(ref.s)]-incoming[:len(ref.s)]),axis=0).tolist())
                    summaries.append(price);print('WIDE_AREA_CLAMP',json.dumps(price),flush=True)
                    if best is None or q<best[0]:best=q,price,M.copy()
    win=best[1];psi=best[2];r=ap.actual_rho(psi)
    doc=dict(selected=win,all_candidates=summaries)
    np.savez_compressed(out/'minimum-virtual-curvature-solid-angle-scalar.npz',r=r,psi=psi,labels=ref.labels)
    (out/'complete-clamp.json').write_text(json.dumps(doc,indent=2))
    for hard in (False,True):
        name='wide-0p95-'+str(int(hard));info=h.harmonic(ref,j,xi,r0,r,b,area,.115,hard,name,phase=.95)
        a=np.load(out/('harmonic-world-'+name+'.npz'));F=a['six'];err=a['gram_error'];curv=a['curvature'];n=len(ref.s);i=n*len(ref.y)
        axes=F[i-n:i:n//4,0]
        info.update(axes=axes.tolist(),width=float(np.ptp(axes[:,1])),diameters=[float(np.linalg.norm(axes[k]-axes[k+2])) for k in (0,1)],
            worst_gram_point=ref.table[np.argmax(err),:3].tolist(),worst_curvature_point=ref.table[np.argmax(curv),:3].tolist())
        doc['real-'+str(hard)]=info;print('WIDE_CLAMP_REAL_WORLD',json.dumps(info),flush=True)
        (out/'complete-clamp.json').write_text(json.dumps(doc,indent=2))
if __name__=='__main__':main()
