"""Close the prescribed terminal solid angle with smooth physical hard-rim distance envelopes.

The surfaces used for the domain and for the boundary are different
embeddings of the same material ring. The distance jets here are always
taken on the original smooth reference material. Physical world positions
are recovered only after checking the fitted scalar's actual invariant.
"""
from pathlib import Path
import sys,json
import numpy as np
from scipy.optimize import brentq
from scipy.special import logsumexp
import focus
from focus import h,surf,RHO,B

def positive(q):
    d=q[:,0];width=.028
    x=np.clip((d+width)/(2*width),0,1);v=2*width*(x**3-.5*x**4)
    return h.compose(q,np.where(d>=width,d,np.where(d<=-width,0,v)),x*x*(3-2*x),3*x*(1-x)/width)
def envelope(j,nodes,psi_h,L,beta,rounding,raising):
    sign=1 if raising else -1;result=[]
    for ids in np.array_split(np.arange(len(j)),90):
        X=j[ids,0];T=j[ids,1:3];H=j[ids,3:6];D=X[:,None,:]-nodes[None,:,:]
        dist=np.sqrt(np.sum(D*D,axis=2)+rounding**2)
        g=np.einsum('nid,njd->nji',T,D)/dist[:,:,None]
        h0=np.einsum('nid,njd->nji',H,D)
        h0[:,:,0]+=1;h0[:,:,2]+=1
        hij=(h0-g[:,:,[0,0,1]]*g[:,:,[0,1,1]])/dist[:,:,None]
        key=sign*psi_h[None,:]+L*(dist-rounding)
        logits=-key/beta;nn=logsumexp(logits,axis=1)
        weights=np.exp(logits-nn[:,None]);grad=L*g
        avg=np.einsum('nj,nji->ni',weights,grad)
        var=np.einsum('nj,nji->ni',weights,grad[:,:,[0,0,1]]*grad[:,:,[0,1,1]])-avg[:,[0,0,1]]*avg[:,[0,1,1]]
        second=L*np.einsum('nj,nji->ni',weights,hij)-var/beta
        result.append(sign*np.column_stack((-beta*nn-.085,avg,second)))
    return np.concatenate(result)
def actual_rho(psi):
    rr=h.mul(psi,psi);rr[:,0]+=RHO**2
    return h.root(rr)
def area_data(psi,da,offset):
    p=psi[:,0];dp=psi[:,1:3]
    r2=RHO**2+p*p;w=np.sqrt(np.maximum(RHO**2+p*p*(1-np.sum(dp*dp,axis=1)),0))
    return offset+float(np.sum(da*w/r2**1.5))
def prices(J,K,sg):
    r=actual_rho(J);f=h.mul(r,r)/2;gap,info=focus.exact_price(f,K,sg)
    more=focus.gauss_gap(f,K,sg);grad=np.sqrt(np.sum(J[:,1:3]**2,axis=1))
    return dict(info,true_gauss_difference=float(max(more)),minimum_psi=float(min(J[:,0])),maximum_gradient=float(max(grad)))
def rays(ref):
    a=np.load('reference/d180-phase0-whole-upper.npz');ii=int(np.argmin(abs(a['y']-.30)))
    n=512;orig=a['jets'][ii];hard=ref.hard.j
    assert len(orig)%n==0 and len(hard)%n==0
    x=orig[::len(orig)//n,0];Y=hard[::len(hard)//n,0]
    return x,np.sqrt(np.sum(Y**2,axis=1)-RHO**2)
def main(t):
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(t);j,xi,r0,_=h.reference_fields(ref,None,'reference')
    b=h.Boundary(ref.raw[0],ref.hard.j);area,meta=h.weights(xi,b);r=np.load('retained-world.npz')['radial_two_jet']
    sq=h.mul(r,r);sq[:,0]-=RHO**2;J=h.root(sq)
    old=abs(focus.solid_angle(ref.raw[0],surf.cap.PERIOD));target=abs(focus.solid_angle(ref.hard.j,surf.cap.PERIOD))
    origin=old-np.sum(area*np.sqrt(1-np.sum(r0[:,1:3]**2,axis=1))/r0[:,0]**2)
    x,ph=rays(ref);init=area_data(J,area,origin)
    z=ref.table[:,12:15];K=z[:,0]*z[:,2]-z[:,1]**2;sg=np.sign(z[:,0]+z[:,2])
    rows=[];allbest=None
    # All variants use the same unmodified two-jet on the whole hard collar.
    for L,beta,rounding in ((.965,.065,.045),(.995,.035,.035),(.86,.12,.075),(.72,.21,.12)):
        up=envelope(j,x,ph,L,beta,rounding,True)
        low=envelope(j,x,ph,L,beta,rounding,False)
        floor=h.const(np.full(len(J),.60));low+=positive(floor-low)
        X=J+positive(up-J);Y=J-positive(J-low)
        for label,znew in [('increasing',X),('decreasing',Y),('centered',(X+Y)/2)]:
            dz=znew-J;grid=np.linspace(0,1,17);curve=np.array([area_data(J+g*dz,area,origin)-target for g in grid])
            roots=[]
            for k in range(len(grid)-1):
                if curve[k]*curve[k+1]<0:
                    roots.append(brentq(lambda x:area_data(J+x*dz,area,origin)-target,grid[k],grid[k+1],xtol=4.e-14))
            if not roots:roots=[grid[np.argmin(abs(curve))]]
            for a in roots:
                field=J+a*dz;met=prices(field,K,sg);A=area_data(field,area,origin)
                edge=np.max(abs(field[:len(ref.s)]-J[:len(ref.s)]),axis=0)
                met.update(L=L,beta=beta,rounding=rounding,mode=label,step=float(a),area=A,boundary=target,arc_curve=curve.tolist(),
                   hard_jet_difference=edge.tolist(),closed=bool(abs(A-target)<1.e-9))
                rows.append(met)
                print('SMOOTH_RIM_ENVELOPE',json.dumps({k:v for k,v in met.items() if k not in ('arc_curve','hard_jet_difference')}),flush=True)
                tag=(0 if met['closed'] else 1,0 if met['closed'] else abs(A-target),met['virtual_curvature'],met['true_gauss_difference'])
                if allbest is None or tag<allbest[0]:allbest=tag,met,field
    winner=allbest[1];J=allbest[2]
    report=dict(phase=t,initial_area=init,target=target,reference_solid_angle=old,selected=winner,trials=rows)
    (out/'envelope-area.json').write_text(json.dumps(report,indent=2))
    if winner['step']==0:
        print('NO_ACCEPTED_RADIAL_CHANGE',flush=True);return
    r=actual_rho(J);np.savez_compressed(out/'solid-angle-corrected-scalar.npz',r=r,psi=J,x=x,ph=ph,labels=ref.labels)
    for hard in (False,True):
        tag='envelope-'+str(t)+'-'+str(int(hard))
        data=h.harmonic(ref,j,xi,r0,r,b,area,.115,hard,tag,phase=t)
        f=np.load(out/('harmonic-world-'+tag+'.npz'))['six'];n=len(ref.s);i=len(ref.y)*n
        axes=f[i-n:i:n//4,0];data.update(receiver=axes.tolist(),width=float(np.ptp(axes[:,1])),
            diameters=[float(np.linalg.norm(axes[k]-axes[k+2])) for k in (0,1)])
        report['physical-'+str(hard)]=data;print('SOLID_ANGLE_PHYSICAL_FIELD',json.dumps(data),flush=True)
        (out/'envelope-area.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main(float(sys.argv[1]))
