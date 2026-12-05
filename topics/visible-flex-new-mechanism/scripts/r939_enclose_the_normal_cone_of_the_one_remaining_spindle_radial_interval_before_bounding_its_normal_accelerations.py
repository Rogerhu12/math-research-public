"""Use the common normal cone of each complete box before testing its remaining second derivatives."""
from itertools import groupby
from pathlib import Path
import json,sys
import numpy as np
from flint import ctx
import r939_rebuild_only_the_remaining_radial_fourier_controls_at_higher_precision_before_testing_their_full_curvature_hulls as high

h=high.hull
c=high.c


def run_batch(J,mid,axes,B,ncontrols):
    A=h.dyad(axes);K=len(A)
    assert abs(A).max()<32 and np.all(np.linalg.det(A)!=0.)
    def repeated(a):return np.tile(np.concatenate((a,a),axis=0),(ncontrols,)+(1,)*(a.ndim-1))
    def whole(v):
        return(v[0].reshape(ncontrols,2,K,3).min(axis=(0,1)),
               v[1].reshape(ncontrols,2,K,3).max(axis=(0,1)))
    p,u,ss,su,uu=J
    # Whole-box cones are used only for N. Curvature uses the correlated control quantities.
    pa,ua=whole(p),whole(u)
    mP=np.stack(mid[:2],axis=2)
    n0=np.cross(mid[0],mid[1])
    n=np.trunc(n0/np.linalg.norm(n0,axis=1)[:,None]*(1<<19))/(1<<19)
    assert np.all((n*n).sum(axis=1)<=1)
    normal=c.cross(pa,ua)
    length=c.norm2(normal)
    assert np.all(length[0]>0)
    # For |n|<=1, |N-n|²<=2-2<n,N>.
    gain=c.dot(h.fixed(n),normal)[0]
    if np.any(gain<=0):raise ValueError('normal not in open hemisphere')
    lower=c.down(gain/c.up(np.sqrt(length[1])))
    eta=c.up(np.sqrt(np.maximum(0,c.up(2.-2.*lower))))
    # The direct sine bound can be much sharper for a nearly parallel cross product.
    nlen=c.down(np.sqrt(c.norm2(h.fixed(n))[0]))
    perpendicular=c.up(np.sqrt(c.norm2(c.cross(h.fixed(n),normal))[1]))
    denominator=c.down(nlen*c.down(np.sqrt(length[0])))
    ratio=c.up(perpendicular/denominator)
    eta=np.minimum(eta,c.up(c.up(1.-nlen)+c.up(c.up(np.sqrt(2.))*ratio)))
    T=mP@A;C=h.dyad(T,4096);nc=repeated(n);linear=[];scalar=[];size=[]
    for i,j in ((0,0),(0,1),(1,1)):
        x,y=A[:,0,i],A[:,1,i];z,w=A[:,0,j],A[:,1,j]
        aa,ab,bb=x*z,x*w+y*z,y*w
        b1=h.tot(h.scaled(p,repeated(x)),h.scaled(u,repeated(y)))
        b2=h.tot(h.scaled(p,repeated(z)),h.scaled(u,repeated(w)))
        c1,c2=h.fixed(repeated(C[:,:,i])),h.fixed(repeated(C[:,:,j]))
        linear.append(c.mul(h.fixed(B),c.sub(c.add(c.dot(c1,b2),c.dot(c2,b1)),c.dot(c1,c2))))
        acc=mid[2]*aa[:,None]+mid[3]*ab[:,None]+mid[4]*bb[:,None]
        con=h.dyad((np.linalg.pinv(mP)@acc[:,:,None])[:,:,0],2048)
        H=h.tot(h.scaled(ss,repeated(aa)),h.scaled(su,repeated(ab)),h.scaled(uu,repeated(bb)),
                h.scaled(p,-repeated(con[:,0])),h.scaled(u,-repeated(con[:,1])))
        scalar.append(c.dot(h.fixed(nc),H))
        size.append(c.up(np.sqrt(c.norm2(H)[1])))
    loss=c.up(repeated(eta)*c.up(np.maximum(size[0],size[2])+size[1]))
    good=np.ones(len(loss),dtype=bool);least=np.full(len(loss),np.inf)
    for fn in (c.add,c.sub):
        aa,bb,dd=[fn(l,d) for l,d in zip(linear,scalar)]
        aa=c.sub(aa,h.fixed(loss));dd=c.sub(dd,h.fixed(loss))
        det=c.sub(c.mul(aa,dd),c.square(bb))
        good&=(aa[0]>0)&(dd[0]>0)&(det[0]>0)
        least=np.minimum(least,np.minimum(aa[0],np.minimum(dd[0],det[0])))
    return good.reshape(ncontrols,2,K).all(axis=(0,1)),eta,least.reshape(ncontrols,2,K).min(axis=(0,1))


def run(cfg,out):
    ctx.prec=144
    with np.load('last/pending-pure-core-5.npz') as z:
        data=z['boxes'];level=int(z['level']);na=int(z['n'])
    with np.load('last/precise-remaining-controls.npz') as z:
        keys=z['keys'];f=[z[f'field_{i}'] for i in range(3)];err=[z[f'error_{i}'] for i in range(3)]
        assert int(z['Q'])==high.Q
    with np.load('atlas/time-radial-fourier-enclosures.npz') as z:ix=z['radial_indices'];s=z['source_radial']
    table=high.endpoint_table(na,f[0].shape[-3]);B=cfg['curvature_threshold'];pending=[];passed=0
    report=dict(input=len(data),original_radial_intervals=[[int(i),float(s[i]),float(s[i+1])] for i in keys],
                threshold=B,largest_normal_variation=0.,numerical_midpoint_curvature=0.,smallest_test_margin=1e5)
    order=np.lexsort(tuple(data[:,j] for j in [4,3,2,1,0]))
    for (ep,ti,i,ri),group in groupby(data[order],key=lambda q:tuple(q[:4])):
        k=np.searchsorted(keys,ix[i]);ids=np.array([q[4] for q in group],int)
        val=[high.ref.subpieces(high.ref.subpieces(q[ep,:,k],ti,level+1,0),ri,level,1) for q in f]
        er=[v+3*(level+1)+(5-j)*level+j for j,v in enumerate(err)]
        q=[h.elevate(v,5) for v in val];pc=[high.sub.point_coeff(v)*(high.a.Q/high.Q) for v in val]
        for first in range(0,len(ids),36):
            use=ids[first:first+36];seq=[(1,0),(0,1),(2,0),(1,1),(0,2)]
            mid=[high.sub.at(pc[j],use,na,p) for j,p in seq]
            ev,axes=high.sub.principal(mid)
            peak=float(abs(ev).max());report['numerical_midpoint_curvature']=max(peak,report['numerical_midpoint_curvature'])
            J=[high.corner(q[j],er[j],p,table,na,use) for j,p in seq]
            ok,eta,margin=run_batch(J,mid,axes,B,24)
            passed+=int(ok.sum());pending.extend((ep,ti,i,ri,a) for a in use[~ok])
            report['largest_normal_variation']=max(report['largest_normal_variation'],float(eta.max()))
            m=int(np.argmin(margin))
            if margin[m]<report['smallest_test_margin']:
                report['smallest_test_margin']=float(margin[m])
                report['worst_cell']=[int(ep),int(ti),int(i),int(ri),int(use[m]),float(eta[m]),float(abs(ev[m]).max())]
                report['worst_derivative_box_widths']=[np.max((z[1]-z[0]).reshape(24,2,len(use),3)[:,:,m],axis=(0,1)).tolist() for z in J]
    rem=np.asarray(pending,dtype=np.int32).reshape(-1,5)
    np.savez_compressed(out/'pending-pure-core-5.npz',boxes=rem,level=level,n=na)
    report.update(proved=passed,unresolved=len(rem))
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('SPINDLE_GLOBAL_NORMAL_CONE',json.dumps(report),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
