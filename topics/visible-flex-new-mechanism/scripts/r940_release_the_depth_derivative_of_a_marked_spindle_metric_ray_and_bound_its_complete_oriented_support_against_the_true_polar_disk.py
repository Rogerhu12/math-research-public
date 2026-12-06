"""Use the signed normal depth as an independent physical strain coordinate."""
import numpy as np
import r940_tilt_a_physical_spindle_graph_by_the_measured_metric_ray_and_retain_the_exact_differential_of_both_reflected_chord_ends as parent


class Strain(parent.TiltedGraph):
    def __init__(self,*args,odd=False,**kwargs):
        super().__init__(*args,**kwargs)
        self.odd=bool(odd)

    def lipschitz_along_outward(self,c):
        if self.odd:
            # The minimum of S(t)-(2-t)S'(t) on [0,1] is -4+8/(3 sqrt(3)).
            return 2.5*np.max(abs(c))
        return super().lipschitz_along_outward(c)

    def read_basis(self,X):
        b,g,H=super().read_basis(X)
        if not self.odd:return b,g,H
        w=(X-self.center)@self.e
        d=b[:,:,None]*self.e+w[:,None,None]*g
        h=(w[:,None,None,None]*H+
           g[:,:,:,None]*self.e[None,None,None,:]+self.e[None,None,:,None]*g[:,:,None,:])
        return w[:,None]*b,d,h

    def apply(self,W,co):
        if not self.odd:return super().apply(W,co)
        out=W.copy()
        ids=np.flatnonzero(self.active(W[0]))
        for start in range(0,len(ids),128):
            sel=ids[start:start+128]
            v,g,h=self.read_basis(W[0,sel])
            g=np.einsum('nmi,m->ni',g,co)
            h=np.einsum('nmab,m->nab',h,co)
            out[0,sel]+=(v@co)[:,None]*self.e
            for i in (1,2):
                out[i,sel]+=np.einsum('ni,ni->n',g,W[i,sel])[:,None]*self.e
            for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
                a=np.einsum('ni,ni->n',g,W[k,sel])+np.einsum('ni,nij,nj->n',W[i,sel],h,W[j,sel])
                out[k,sel]+=a[:,None]*self.e
        return out


def clearance(F,cover,maximum=.003):
    """Lower the separation of the full physical cap and the entire oriented box."""
    bounds=np.array([F.depth,F.width,F.height])
    R=np.linalg.norm(bounds)
    ids=cover.tree.query_ball_point(F.center,R+maximum+cover.remainder+max(cover.envelope)+3e-8)
    if not len(ids):return maximum
    raw=(cover.vertices[np.asarray(ids)]-F.center)@F.rotation.T
    best=np.maximum(np.max(raw.min(axis=1)-bounds,axis=1),np.max(-bounds-raw.max(axis=1),axis=1))
    for a in cover.bary:
        p=np.einsum('v,nvi->ni',a,raw)
        d=p-np.clip(p,-bounds,bounds)
        d/=np.sqrt(np.sum(d*d,axis=1)+1e-20)[:,None]
        sep=np.einsum('nvi,ni->nv',raw,d).min(axis=1)-(abs(d)@bounds)
        best=np.maximum(best,sep)
    return min(maximum,float(best.min())-cover.remainder-2e-8)


def finite_chords(F,c,edges,radius):
    """Evaluate the true finite normalized normal and both reflected endpoints."""
    if not edges:return []
    X=np.stack([v[2] for v in edges]);N=np.stack([v[3][0] for v in edges])
    mask=np.stack([v[4] for v in edges]);sg=np.array([v[0] for v in edges])
    p,g,_=F.read_basis(X[:,0]);q,_,_=F.read_basis(X[:,1])
    G=np.einsum('nmi,m->ni',g,c)
    pos=1+G@F.e
    if np.min(pos)<=0:raise ArithmeticError('A trial crossed a physical line')
    normal=N-G*((N@F.e)/pos)[:,None];normal/=np.linalg.norm(normal,axis=1)[:,None]
    PP=(X[:,0]+(p@c)[:,None]*F.e)*mask[:,0]
    QQ=(X[:,1]+(q@c)[:,None]*F.e)*mask[:,1]
    D=QQ-PP
    mom=sg*np.einsum('ni,ni->n',normal*mask[:,0],D)
    dd=np.sum(D*D,axis=1)
    far=(2*radius*mom-dd)/(radius+np.linalg.norm(D-sg[:,None]*radius*normal*mask[:,0],axis=1))
    inv=np.divide(2*mom,dd,out=np.zeros_like(mom),where=dd>1e-18)
    return list(zip(far.tolist(),inv.tolist()))
