"""Conforming six-tetrahedra extraction along independently bracketed true skin edges."""
import itertools
from pathlib import Path
import subprocess
import numpy as np
from torsion_helix_skin_mesh_hodge import Triangles


def call(helper,mode,sites,query,data,work):
    path=Path(work)/('cartesian_'+mode+'.txt')
    with path.open('w') as f:
        f.write(str(len(data))+'\n');np.savetxt(f,data,fmt='%.17g')
    out=Path(work)/('cartesian_'+mode+'_out.txt')
    run=subprocess.run([str(Path(helper).resolve()),mode,str(sites),str(path),str(out)],
                       text=True,capture_output=True)
    if run.returncode:raise RuntimeError(run.stderr[-2400:])
    vals=np.loadtxt(out,ndmin=2)
    path.unlink();out.unlink()
    if len(vals)!=len(data) or not np.isfinite(vals).all():raise ArithmeticError('Invalid Cartesian query return')
    return vals,run.stderr.strip()


def quality(p,t):
    d=p[t];e=np.roll(d,-1,axis=-2)-d
    return 2*np.sqrt(3)*np.linalg.norm(np.cross(e[...,0,:],e[...,1,:]),axis=-1)/np.sum(e*e,axis=(-1,-2))


def extract(helper,native,c,q2,t,D,den,offset,work):
    sites=Path(work)/'cartesian_weighted_sites.dat'
    with sites.open('w') as f:
        f.write(f'{len(c)} {t:.17g}\n');np.savetxt(f,np.column_stack((c,q2)),fmt='%.17g')
    h=D/den;r=np.sqrt(q2.max())
    low=c.min(axis=0)-r-2*h;high=c.max(axis=0)+r+2*h
    low-=h*np.asarray(offset)
    shape=tuple((np.ceil((high-low)/h).astype(int)+1).tolist())
    xyz=low+h*np.stack(np.meshgrid(*[np.arange(s) for s in shape],indexing='ij'),axis=-1).reshape(-1,3)
    field,note=call(helper,'field',sites,None,xyz,work);fval=field[:,0]
    sign=(fval<0).reshape(shape)
    if min(abs(fval))<1.e-15 or any(np.any(np.take(sign,[0,-1],axis=k)) for k in range(3)):
        raise ArithmeticError('The Cartesian box or grid offset touches the level ambiguously')
    positive=np.zeros(np.array(shape)-1,dtype=int)
    for off in itertools.product((0,1),repeat=3):
        sl=tuple(slice(i,i+s-1) for i,s in zip(off,shape))
        positive+=sign[sl]
    active=np.argwhere((positive>0)&(positive<8))
    index=np.array([shape[1]*shape[2],shape[2],1]);sbase=active@index
    edge_ids={};tris=[];quads=[];td=[];qd=[];neg=fval<0
    def mark(i,j):
        edge=(min(i,j),max(i,j))
        if edge not in edge_ids:edge_ids[edge]=len(edge_ids)
        return edge_ids[edge]
    for perm in itertools.permutations(range(3)):
        a,b,d=index[list(perm)]
        axes=np.array([0,a,a+b,a+b+d])
        for vv in sbase[:,None]+axes:
            inside=vv[neg[vv]];outside=vv[~neg[vv]]
            if len(inside)==0 or len(outside)==0:continue
            orient=xyz[outside].mean(axis=0)-xyz[inside].mean(axis=0)
            if len(inside)==2:
                i,j=inside;k,l=outside
                quads.append([mark(i,k),mark(i,l),mark(j,l),mark(j,k)]);qd.append(orient)
            else:
                one,three=(inside,outside) if len(inside)==1 else (outside,inside)
                tris.append([mark(one[0],v) for v in three]);td.append(orient)
    ed=np.array(list(edge_ids),int)
    roots,hint=call(helper,'edges',sites,None,np.hstack((xyz[ed[:,0]],xyz[ed[:,1]])),work)
    p=roots[:,:3];f=np.asarray(tris,int);direction=np.asarray(td)
    if quads:
        quads=np.asarray(quads);qa=quads[:,[[0,1,2],[0,2,3]]];qb=quads[:,[[0,1,3],[1,2,3]]]
        qa=np.where((quality(p,qa).min(axis=1)>=quality(p,qb).min(axis=1))[:,None,None],qa,qb)
        f=np.vstack((f,qa.reshape(-1,3)));direction=np.vstack((direction,np.repeat(qd,2,axis=0)))
    scale=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])
    good=np.einsum('ni,ni->n',scale,direction)>0
    f[~good]=f[~good][:,[0,2,1]]
    projected,n,sup,_=native.run('project',c,q2,t,points=p)
    # The true shared-edge bisection output is the geometry. The independent
    # quadric projector provides normals, support and an offset check.
    gap=native.last_gradient_norm/(2*(1.-t))
    error=np.linalg.norm(projected-p,axis=1).max()
    m=Triangles(p,f,n)
    normaldot=np.einsum('ni,ni->n',m.normal,n[m.f].mean(axis=1))
    stat=dict(grid_shape=shape,grid_denominator=den,grid_offset=list(offset),cartesian_spacing=h,
              native_field_query=note,native_root_query=hint,minimum_abs_corner_field=min(abs(fval)),
              active_cubes=len(active),actual_zero_edges=len(ed),native_projection_difference=error,
              maximum_bracket_level_residual=np.max(abs(roots[:,3])),normaldot_quantiles=np.quantile(
                  normaldot,[0,.0001,.001,.01,.5,1]),negative_or_tangent_faces=int(np.sum(normaldot<=0)),
              intrinsic_mesh=m.stats())
    if m.euler!=0 or error>5.e-9 or not np.array_equal(m.f,f):
        raise ArithmeticError('The true edge-root surface fails genus, physical offset or orientation checks')
    return p,n,sup,f,gap,stat
