"""Differentiate the full closed P1 and CR spectra under physical vertex motions."""
import json,sys,time,hashlib
from pathlib import Path
import numpy as np
from r939_read_both_reflection_parities_and_the_unmarked_closed_spectral_intervals_from_the_new_spindle_family_without_resampling_its_surface import build
from r939_bracket_closed_surface_eigenvalues_by_conforming_and_edge_mean_functions_on_one_entire_projected_triangle_mesh import band

BETA=1/np.pi**2+1/48

def geometry(X,F):
    P=X[F];T=P[:,1:]-P[:,:1];I=T@T.transpose(0,2,1);inv=np.linalg.inv(I)
    area=np.sqrt(np.linalg.det(I))*.5
    mesh_edges=np.sort(np.stack((F[:,[1,2]],F[:,[2,0]],F[:,[0,1]]),axis=1),axis=2)
    E,indices=np.unique(mesh_edges.reshape(-1,2),return_inverse=True,axis=0)
    d=X[E[:,1]]-X[E[:,0]];length2=np.einsum('ij,ij->i',d,d);i=int(length2.argmax())
    return T,inv,area,E,indices.reshape(-1,3),float(length2[i]),i

def element_data(F,edge_index,V,cr):
    local=V[edge_index if cr else F]
    grad=(local[:,1:]-local[:,:1])*(-2 if cr else 1)
    mass=(local*local).sum(axis=1)/3 if cr else ((local*local).sum(axis=1)+local.sum(axis=1)**2)/12
    return grad,mass

def ray(X,F,V,cr,geo=None):
    T,inv,area,edges,idx,h2,active=geometry(X,F) if geo is None else geo
    grad,mass=element_data(F,idx,V,cr)
    w=np.einsum('nij,nj->ni',inv,grad);e=np.einsum('ni,ni->n',grad,w)
    m=mass@area;raw=(e@area)/m
    if m<=0:raise ValueError("Invalid eigenfunction mass")
    Q=area[:,None,None]/m*(.5*(e-raw*mass)[:,None,None]*inv-w[:,:,None]*w[:,None,:])
    D=2*Q@T
    force=np.zeros_like(X)
    np.add.at(force,F[:,1],D[:,0]);np.add.at(force,F[:,2],D[:,1]);np.add.at(force,F[:,0],-D.sum(axis=1))
    if not cr:return float(raw),force
    den=1+BETA*h2*raw
    v=edges[active];acc=2*BETA*raw**2*(X[v[1]]-X[v[0]])
    force[v[0]]+=acc;force[v[1]]-=acc
    return float(raw/den),force/den**2

def fixed_value(X,F,V,cr):
    T,I,A,edges,idx,h2,_=geometry(X,F)
    g,m=element_data(F,idx,V,cr)
    value=np.sum(A*np.einsum('ni,nij,nj->n',g,I,g))/(m@A)
    return value/(1+BETA*h2*value) if cr else value

def variations(X,F,current,initial,number,fd):
    geom=geometry(X,F)
    ordered=np.column_stack((current['lower'][1:]/initial['upper'][1:],initial['lower'][1:]/current['upper'][1:]))
    ids=np.argsort(-ordered.ravel())[:number];rows=[];errors=[]
    # This spatial field respects the reflected mesh. Conjugate equal longest edges therefore give equal slopes.
    wave=np.column_stack((X[:,0]*np.cos(X[:,1]),np.sin(1.37*X[:,0]),X[:,2]*(.34+.12*X[:,0])))
    for flat in ids:
        mode,side=np.unravel_index(flat,ordered.shape);mode+=1;cr=int(side)==0
        V=current['cr_vectors' if cr else 'p1_vectors'][:,mode]
        value,load=ray(X,F,V,cr,geom)
        ratio=ordered[mode-1,side]
        if abs(value-current['lower' if cr else 'upper'][mode])>2e-8:raise ArithmeticError("Frozen Rayleigh value differs from eigensystem")
        factor=1/initial['upper'][mode] if cr else -ratio/value
        if len(rows)==0:
            e1=fixed_value(X+fd*wave,F,V,cr);e0=fixed_value(X-fd*wave,F,V,cr)
            errors.append(float(abs((e1-e0)/(2*fd)-(load*wave).sum())/max(1.,abs((load*wave).sum()))))
        rows.append((int(mode),int(side),float(ratio),factor*load))
    return rows,errors

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);start=time.perf_counter();records=[]
    def emit(kind,**kw):
        v=dict(kind=kind,seconds=time.perf_counter()-start,**kw);records.append(v)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_CLOSED_LOAD',kind,json.dumps(v,allow_nan=False),flush=True)
    ck=cfg['closed_load']
    for j in ck['times']:
        with np.load(src/f'joined-hard-{j}.npz') as h:hard={k:h[k] for k in h.files}
        for k in (0,1):
            with np.load(src/f'joined-physical-{j}-{k}.npz') as q:D={key:q[key] for key in q.files}
            W=D['W'];N=np.cross(W[1],W[2]);N/=np.linalg.norm(N,axis=1)[:,None]
            with np.load(src/f'shared-actual-{j}-{k}.npz') as old:
                sign=1 if np.median(np.einsum('ni,ni->n',N,old['N']))>0 else -1
            D['N']=sign*N
            X,n,F,mesh=build(D,hard,192,29,ck['thinning'])
            with np.load(src/f'closed-spectrum-0-{k}.npz') as initial:
                R=band(X,F,1.,1.,1.,ck['modes']);rows,fd=variations(X,F,R,initial,ck['rows'],ck['fd'])
            if max(fd)>1e-5:raise ArithmeticError(('Frozen physical Rayleigh force finite difference',j,k,fd))
            mode,side,peak,force=rows[0]
            np.savez_compressed(out/f'closed-physical-loads-{j}-{k}.npz',X=X,N=n,F=F,**R,loads=np.asarray([r[3] for r in rows]),
                                order=np.array([[r[0],r[1]] for r in rows]),ratios=np.array([r[2] for r in rows]))
            emit('new_shape',time_index=j,layout=k,mode=mode,side=side,peak=peak,order=[list(r[:3]) for r in rows],
                 finite_difference=fd,mesh=mesh,net_translation=float(np.linalg.norm(force.sum(axis=0))),
                 net_rotation=float(np.linalg.norm(np.cross(X,force).sum(axis=0))),new_physical_evaluations=0)
    emit('complete',new_closed_pencils=4*len(ck['times']),old_pencils_solved=0,new_physical_evaluations=0)
if __name__=='__main__':main()
