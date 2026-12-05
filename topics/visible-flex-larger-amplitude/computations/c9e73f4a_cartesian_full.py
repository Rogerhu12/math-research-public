"""Replay the paid two-ended world, continue its physical correction unchanged, and insert knots in Cartesian space at a fixed meridian metric."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from c9e73f4a_true_volterra import Scalar
from c9e73f4a_frozen_port import fixed_world
from c9e73f4a_cartesian_weld import Diagonal,MatrixBlend,fit_diagonal,fit_matrix
from c9e73f4a_cartesian_patch import Cartesian,fit
from c9e73f4a_ring_audit import audit_world
def emit(stage,**d):print(json.dumps(dict(stage=stage,**d),allow_nan=False),flush=True)
def assemble(m,b,matrix,inherited):
    obj=MatrixBlend.__new__(MatrixBlend);obj.S=b.S;obj.radial=15;obj.modes=4;obj.knots=np.r_[[.001*b.S]*3,np.linspace(.001*b.S,.995*b.S,15),[.995*b.S]*3]
    obj.spl=BSpline(obj.knots,np.eye(len(obj.knots)-4)[:,3:-3],3);obj.dsdu=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2));obj.inherited=inherited
    def audit(nq,sub,**kwargs):
        return audit_world(m,[],417,nq,sub,coeff=matrix,weights=obj.weights,**kwargs)
    arc=m.s;stations=np.unique(np.r_[arc,.5*(arc[1:]+arc[:-1])])
    def gather(nq):
        q=np.arange(nq)*2*np.pi/nq;ptr=[0];a=np.empty((6,len(stations),nq,3))
        def collect(s,*jets):
            i=ptr[0]
            if i>=len(stations) or abs(s-stations[i])>3e-13:raise ValueError('physical radial observation mismatch')
            for j,h in enumerate(jets):a[j,i]=h
            ptr[0]+=1
        audit(nq,3,collector=collect)
        if ptr[0]!=len(stations):raise ValueError('incomplete observation')
        factor=(417+nq-1)//nq
        if factor>1:
            count=[0];err=np.zeros(6);scale=np.ones(6)
            def compare(s,*jets):
                i=count[0]
                if i>=len(stations) or abs(s-stations[i])>3e-13:raise ValueError('cross-audit radial observation mismatch')
                for k,field in enumerate(jets):
                    f=field[::factor];err[k]=max(err[k],float(np.max(abs(f-a[k,i]))));scale[k]=max(scale[k],float(np.max(abs(f))))
                count[0]+=1
            audit(nq*factor,3,collector=compare)
            emit('fixed_six_jet_crosscheck',source_angles=417,coarse=nq,dense=nq*factor,stations=count[0],max_abs_error=err.tolist(),relative_to_peak=(err/scale).tolist())
            if count[0]!=len(stations) or not np.all(np.isfinite(err)) or np.max(err/scale)>1e-6:raise ValueError('two observation grids disagree on actual six jets')
        return q,a
    return audit,gather,stations
def prove_transfer(prev,c,new,fresh):
    q=c.reshape(3,prev.sp.c.shape[1],prev.modes+1);cc=np.zeros((3,new.sp.c.shape[1],new.modes+1))
    for j in range(3):
        a=BSpline(prev.sp.t,prev.sp.c@q[j],3)
        for x in fresh:
            if np.all(prev.edges!=x):a=a.insert_knot(x)
        if not np.array_equal(a.t,new.sp.t):raise ArithmeticError('Cartesian spaces do not nest')
        cc[j,:,:prev.modes+1]=a.c[3:-3]
    z=cc.ravel();err=0.
    for x in np.r_[np.linspace(0,new.edges[-1],21),new.edges]:
        f0=prev.correction(c,x,new.q[::13]);f1=new.correction(z,x,new.q[::13])
        err=max(err,max(float(abs(u-v).max()) for u,v in zip(f0,f1)))
    if err>1e-9:raise ValueError('nonzero six-jet transfer failed')
    return z,err
def main():
    p=argparse.ArgumentParser()
    for name in ('source','shape','mixed','parent','output'):p.add_argument(name,type=Path)
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True);out=a.output
    with np.load(a.parent,allow_pickle=False) as f:ar={k:f[k] for k in f}
    h=hashlib.sha256(a.parent.read_bytes()).hexdigest()
    if h!='8f79b90b77fc33ce35650dd72d63c644f5053a0bea13d060268823b5e7f6d62d':raise ValueError('unexpected physical parent')
    b,ident=fixed_world(a.source,a.shape,a.mixed,ar,False,out/'fixed-reference.npz')
    if ident!='bc278705fe1d62b3b13d2f436557d3b15364333e7795ab9dcca184f09d1d6314':raise ValueError('complete frozen metric identity differs')
    m=Scalar.__new__(Scalar);m.s=ar['radial_grid'];m.r=b.radial(m.s);m.rpp=b.radial(m.s,2);m.body=b;m.W=[];m.ix=[];m.ks=ar['frequency'];m.C=ar['source_field']
    if m.C.shape!=(3,389,97):raise ValueError('wrong physical parent shape')
    emit('physical_source',source=h,metric=ident,source_angles=417)
    def save(name,**kw):
        tmp=out/(name+'.tmp.npz');np.savez_compressed(tmp,**kw);tmp.replace(out/(name+'.npz'))
    # These first two finite predictors deliberately reproduce the pre-existing accepted physical warm correction.
    d=Diagonal(m,100,3);dg=Diagonal(m,163,2);dd=np.zeros(d.n)
    for _ in range(2):dd,dh=fit_diagonal(d,dg,dd,5,lambda z,i,j:save('diagonal-latest',coefficients=z,attempt=i+1))
    l0,k0,d0,w0=dg.world(dd);emit('diagonal',gram=float(abs(l0).max()),curvature_times_radial_diameter=float(k0.max()*d0.max()),radial_diameter=float(d0.max()),weight_and_halfspace=w0.tolist(),dimensions=len(dd));save('diagonal',coefficients=dd);del d,dg
    p0=MatrixBlend(m,100,3,15,4);g0=MatrixBlend(m,145,2,15,4);p0.inherited=dd;g0.inherited=dd;ww=np.zeros(p0.n);ww[:3]=dd[:3]
    ww=fit_matrix(p0,g0,ww,2,lambda z,i,j:save('matrix-latest',matrix=z,inherited=dd,guard=j,attempt=i+1));emit('matrix',guard=g0.diag(ww).tolist(),dimensions=len(ww));save('matrix',matrix=ww,inherited=dd);del p0,g0
    audit,gather,ss=assemble(m,b,ww,dd);arc=m.s;edges=arc[np.unique(np.round(np.linspace(0,len(arc)-1,28)).astype(int))];budget=b.mark/.2006
    prev=None;z=None
    for level,nq,modes in [(0,192,8),(1,320,12)]:
        angles,A=gather(nq);fresh=[]
        if level:
            fresh=np.array([arc[np.argmin(abs(arc-x))] for x in .5*(edges[1:]+edges[:-1])]);edges=np.unique(np.r_[edges,fresh])
        full=Cartesian(ss,angles,b.radial(ss),A,edges,modes)
        if not level:z=np.zeros(full.n);err=0.
        else:z,err=prove_transfer(prev,z,full,fresh)
        down=Cartesian(ss[::2],angles[::2],b.radial(ss[::2]),A[:,::2,::2],edges,modes);seed_cursor=0;attempts=0;accepted=0
        def state(name):save(name,correction=z,edges=edges,modes=modes,matrix=ww,inherited_diagonal=dd,metric_identity=ident,parent=h,accepted=accepted,attempts=attempts,seed_cursor=seed_cursor)
        emit('space',level=level,unknowns=full.n,radial_observations=len(ss),source_angles=417,guard_angles=nq,transfer_six_jet_error=err,initial_guard=full.diag(z).tolist())
        if level==0:
            requests=[(down,2,0,'coarse'),(full,2,7,'coarse'),(full,2,8,'coarse'),(full,2,9,'coarse')]
        else:
            requests=[(full,1,57,'probe')]+[(full,2,j,'bending') for j in (5,8,10,14,17,23,29,31,36,39,43,51)]
        for train,steps,seed,kind in requests:
            c0=seed_cursor;before=attempts
            def checkpoint(zz,i,stats):
                nonlocal z,seed_cursor,attempts,accepted
                z=zz;seed_cursor=c0+i+1;attempts=before+i+1;accepted+=1;state(f'level{level}-latest')
                emit('accepted',level=level,accepted=accepted,attempt=attempts,effective_seed=c0+seed,iteration=i+1,guard=stats.tolist())
            z=fit(train,full,z,budget,steps,c0+seed,checkpoint,kind)
            # Legacy seeds depend on the last accepted attempt in this request. Count every actual solve separately.
            attempts=before+steps
        state(f'level{level}-field')
        for tag,qnum,sub in [('first',487,3),('second',843,5)]:
            geometry=audit(qnum,sub,cart=lambda s,q:full.correction(z,s,q),mesh=out/f'level{level}-world.npz' if tag=='second' else None)
            emit('fixed_physical',level=level,density=tag,source_angles_fixed=417,accepted=accepted,**geometry)
        # Keep the actual previous spline, coefficients and endpoint definition. The large training arrays are dispensable.
        prev=Cartesian(np.array([ss[0]]),np.array([0.]),np.array([m.r[0]]),np.zeros((6,1,1,3)),edges,modes)
        del full,down,A,train,requests
if __name__=='__main__':main()
